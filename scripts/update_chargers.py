"""Refresh the charger map data (src/data/chargers-*.json, src/data/chargers-osm.geojson).

Sources:
  - Open Charge Map (api.openchargemap.io), Serbia (RS) and Kosovo and Metohija (XK).
    Needs a free API key in the OCM_API_KEY environment variable (GitHub secret OCM_API_KEY).
    Without a key the Open Charge Map files are left as they are and only OpenStreetMap is refreshed.
  - OpenStreetMap through the Overpass API, every amenity=charging_station in RS and XK,
    saved in the same GeoJSON shape as an overpass-turbo export (what src/lib/chargers.ts reads).

A source is written only when it answered and the result looks sane: if a source returns
less than half the locations it had before, it is treated as a broken answer and the old file is kept.
The run fails (GitHub emails "Run failed: Punjači") only when no source could be refreshed.
Hand-added chargers in src/data/chargers-extra.json are never touched.
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'src' / 'data'
OCM_FILES = {'RS': DATA / 'chargers-ocm.json', 'XK': DATA / 'chargers-ocm-kosovo.json'}
OSM_FILE = DATA / 'chargers-osm.geojson'
UA = 'evomobil.rs charger map (office@evomobil.rs)'

# the fields src/lib/chargers.ts uses, plus a few that help when checking an entry by hand
OCM_KEEP = ['IsRecentlyVerified', 'DateLastVerified', 'ID', 'UUID', 'DataProviderID', 'OperatorID', 'UsageTypeID',
            'UsageCost', 'AddressInfo', 'Connections', 'NumberOfPoints', 'GeneralComments', 'StatusTypeID',
            'DateLastStatusUpdate', 'DataQualityLevel', 'DateCreated', 'SubmissionStatusTypeID']
ADDR_KEEP = ['ID', 'Title', 'AddressLine1', 'AddressLine2', 'Town', 'StateOrProvince', 'Postcode', 'CountryID',
             'Latitude', 'Longitude', 'DistanceUnit']
CONN_KEEP = ['ID', 'ConnectionTypeID', 'StatusTypeID', 'LevelID', 'Amps', 'Voltage', 'PowerKW', 'CurrentTypeID', 'Quantity']

OVERPASS = ['https://overpass-api.de/api/interpreter',
            'https://overpass.kumi.systems/api/interpreter',
            'https://overpass.private.coffee/api/interpreter']
OVERPASS_QUERY = '''[out:json][timeout:120];
(area["ISO3166-1"="RS"][admin_level=2]; area["ISO3166-1"="XK"][admin_level=2];)->.a;
nwr["amenity"="charging_station"](area.a);
out center tags;'''

report = []


def get(url, data=None, tries=3):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': UA, 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except Exception as e:  # network error, timeout, bad JSON: try again a bit later
            last = e
            time.sleep(10 * (k + 1))
    raise RuntimeError(f'{url.split("?")[0]}: {last}')


def old_count(path):
    try:
        d = json.loads(path.read_text(encoding='utf-8'))
        return len(d['features'] if isinstance(d, dict) else d)
    except Exception:
        return 0


def sane(name, new, old):
    if old and new < old * 0.5:
        report.append(f'- {name}: dobijeno samo {new} lokacija (do sada {old}), izgleda kao greška izvora, fajl nije menjan.')
        return False
    return True


def slim(x):
    o = {k: x[k] for k in OCM_KEEP if k in x and x[k] is not None}
    o['AddressInfo'] = {k: x['AddressInfo'][k] for k in ADDR_KEEP if x['AddressInfo'].get(k) is not None}
    o['Connections'] = [{k: c[k] for k in CONN_KEEP if c.get(k) is not None} for c in x.get('Connections') or []]
    return o


def update_ocm(key):
    done = 0
    for cc, path in OCM_FILES.items():
        q = urllib.parse.urlencode({'output': 'json', 'countrycode': cc, 'maxresults': 5000,
                                    'compact': 'true', 'verbose': 'false', 'key': key})
        try:
            rows = get('https://api.openchargemap.io/v3/poi/?' + q)
        except RuntimeError as e:
            report.append(f'- Open Charge Map {cc}: izvor nije odgovorio ({e}), fajl nije menjan.')
            continue
        rows = [slim(x) for x in rows if x.get('AddressInfo', {}).get('Latitude') is not None]
        if not sane(f'Open Charge Map {cc}', len(rows), old_count(path)):
            continue
        rows.sort(key=lambda x: -x['ID'])
        text = json.dumps(rows, separators=(',', ':'))
        changed = path.read_text(encoding='utf-8') != text if path.exists() else True
        if changed:
            path.write_text(text, encoding='utf-8')
        report.append(f'- Open Charge Map {cc}: {len(rows)} lokacija' + ('' if changed else ' (bez promena)'))
        done += 1
    return done


def update_osm():
    body = urllib.parse.urlencode({'data': OVERPASS_QUERY}).encode()
    data, errors = None, []
    for url in OVERPASS:
        try:
            data = get(url, body, tries=2)
            break
        except RuntimeError as e:
            errors.append(str(e))
    if data is None:
        report.append('- OpenStreetMap: nijedan Overpass server nije odgovorio, fajl nije menjan. ' + '; '.join(errors))
        return 0
    feats = []
    for el in data.get('elements', []):
        tags = el.get('tags') or {}
        if el['type'] == 'node':
            lon, la = el.get('lon'), el.get('lat')
        else:
            c = el.get('center') or {}
            lon, la = c.get('lon'), c.get('lat')
        if lon is None or la is None:
            continue
        fid = f"{el['type']}/{el['id']}"
        props = {'@id': fid, **tags}
        if el['type'] != 'node':
            props['@geometry'] = 'center'
        feats.append({'type': 'Feature', 'id': fid, 'properties': props,
                      'geometry': {'type': 'Point', 'coordinates': [lon, la]}})
    if not sane('OpenStreetMap', len(feats), old_count(OSM_FILE)):
        return 0
    feats.sort(key=lambda f: f['id'])
    old_feats = []
    try:
        old_feats = json.loads(OSM_FILE.read_text(encoding='utf-8')).get('features', [])
    except Exception:
        pass
    if sorted(old_feats, key=lambda f: f.get('id', '')) == feats:
        report.append(f'- OpenStreetMap: {len(feats)} lokacija (bez promena)')
        return 1
    out = {'type': 'FeatureCollection', 'generator': 'overpass (scripts/update_chargers.py)',
           'copyright': 'The data included in this document is from www.openstreetmap.org. The data is made available under ODbL.',
           'timestamp': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'features': feats}
    OSM_FILE.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    report.append(f'- OpenStreetMap: {len(feats)} lokacija')
    return 1


def summary(text):
    p = os.environ.get('GITHUB_STEP_SUMMARY')
    if p:
        with open(p, 'a', encoding='utf-8') as f:
            f.write(text + '\n')


def main():
    key = os.environ.get('OCM_API_KEY', '').strip()
    done = 0
    if key:
        done += update_ocm(key)
    else:
        report.append('- Open Charge Map: nema API ključa (GitHub secret OCM_API_KEY), preskočeno; stari podaci ostaju.')
    done += update_osm()
    msg = '### Punjači\n\n' + '\n'.join(report)
    print(msg)
    summary(msg)
    if done == 0:
        sys.exit('Nijedan izvor nije osvežen.')


if __name__ == '__main__':
    main()
