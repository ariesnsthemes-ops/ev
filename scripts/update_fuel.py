#!/usr/bin/env python3
"""Fuel price check for the cost calculator (evomobil.rs).

Reads the maximum retail prices for BMB 95 and Evrodizel from the official source and writes src/data/gorivo.json:
  provereno = the day of the last successful check (shown on the site as "cene na dan ...")
  datum     = the day from which the current prices apply (start of the period in the Ministry's notice)
Run by .github/workflows/cene-goriva.yml every day at 7:00 and on Fridays at 15:10 and 16:10 (Belgrade).

Source: must.gov.rs (Ministarstvo unutrašnje i spoljne trgovine). Every Friday by 15:00 it publishes a notice
"Obaveštenje o najvišoj maloprodajnoj ceni derivata nafte evro dizel i evro premijum BMB 95" with the period
("od 15 časova 27. novembra 2026. godine do 15 časova 4. decembra 2026. godine") and the two prices.

Safety: the prices are written only if the notice's period covers the moment of the check. If the newest notice is
for an earlier period (not published yet, or the page could not be read), the run fails, nothing is written and
"provereno" stays as it was, so the site never shows an old price under a fresh date. GitHub then emails you.

Exit codes: 0 = done (updated or unchanged), 1 = could not read, out of date, or failed a check (nothing written).
Usage: python3 scripts/update_fuel.py                     find the newest notice on must.gov.rs and update
       python3 scripts/update_fuel.py --url <notice URL>  read a given notice
       python3 scripts/update_fuel.py --file notice.html  parse a saved copy of a notice (for testing)
       python3 scripts/update_fuel.py --manual 201 233    write BMB 95 and Evrodizel by hand (the run's buttons)
       add --now 2026-11-29T10:00 to test the period check against another moment (Belgrade time)
"""
import datetime as dt, html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'src', 'data', 'gorivo.json')
BASE = 'https://must.gov.rs'
LIST_URLS = [BASE + '/', BASE + '/lat/']     # the home page lists the newest notices (Cyrillic and Latin versions)
NOTICE_SLUG = 'obavestenje-o-najvisoj-maloprodajnoj-ceni'
SOURCE_NAME = 'must.gov.rs'
MIN_RSD, MAX_RSD = 150, 320     # anything outside is a parsing error, not a price
MAX_WEEKLY_JUMP = 20            # RSD/l; a larger change in one week is treated as suspicious
UA = 'Mozilla/5.0 (compatible; evomobil.rs fuel price check; office@evomobil.rs)'


def fail(msg, src=''):
    print('GREŠKA: ' + msg)
    summary(f'### Cene goriva: provera nije uspela\n\n{msg}\n\nCene na sajtu nisu menjane. Izvor: {src or BASE}\n\n'
            'Ako su nove cene objavljene, a skripta ih ne vidi, upišite ih ručno: Actions › Cene goriva › Run workflow '
            '(polja BMB 95 i Evrodizel).\n')
    sys.exit(1)


def summary(md):
    p = os.environ.get('GITHUB_STEP_SUMMARY')
    if p:
        with open(p, 'a', encoding='utf-8') as f:
            f.write(md + '\n')


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'sr,en;q=0.5'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', 'replace')


CYR = dict(zip('абвгдђежзијклљмнњопрстћуфхцчџш',
               ['a', 'b', 'v', 'g', 'd', 'đ', 'e', 'ž', 'z', 'i', 'j', 'k', 'l', 'lj', 'm', 'n', 'nj', 'o', 'p', 'r',
                's', 't', 'ć', 'u', 'f', 'h', 'c', 'č', 'dž', 'š']))


def to_text(page):
    """Plain, lower-case, Latin text (the site is in Cyrillic, the notice mixes in Latin words)."""
    page = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', page)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', page)).lower()
    t = ''.join(CYR.get(c, c) for c in t)
    return re.sub(r'[\s\xa0]+', ' ', t)


def newest_notice_url():
    found = {}
    errors = []
    for u in LIST_URLS:
        try:
            page = fetch(u)
        except Exception as e:
            errors.append(f'{u}: {e}')
            continue
        for href, num in re.findall(r'href=["\']([^"\']*?/vest/(\d+)/[^"\']*' + NOTICE_SLUG + r'[^"\']*)["\']', page, re.I):
            found[int(num)] = href if href.startswith('http') else BASE + '/' + href.lstrip('/')
    if not found:
        why = ('; '.join(errors)) if errors else 'na početnoj strani nema linka ka obaveštenju o cenama goriva'
        fail(f'Obaveštenje Ministarstva nije pronađeno ({why}).')
    return found[max(found)]


MONTHS = {'januar': 1, 'februar': 2, 'mart': 3, 'april': 4, 'maj': 5, 'jun': 6, 'jul': 7,
          'avgust': 8, 'septembar': 9, 'oktobar': 10, 'novembar': 11, 'decembar': 12}
DATE = r'(\d{1,2})\.\s*(?:([a-zčćšđž]+)|(\d{1,2})\.?)\s*(\d{4})'
HOUR = r'(?:15\s*(?:časova|čas|h|:00)?\s*,?\s*)?'


def month_num(word, num):
    if num:
        return int(num)
    for name, n in MONTHS.items():      # genitive forms: novembra, decembra, marta, maja, juna, jula ...
        if word.startswith(name[:-2] if name.endswith('ar') else name[:3]):
            return n
    return None


def period(text):
    m = re.search(r'od\s+' + HOUR + DATE + r'.{0,25}?do\s+' + HOUR + DATE, text)
    if not m:
        return None
    d1, w1, n1, y1, d2, w2, n2, y2 = m.groups()
    try:
        start = dt.datetime(int(y1), month_num(w1, n1), int(d1), 15)
        end = dt.datetime(int(y2), month_num(w2, n2), int(d2), 15)
    except (TypeError, ValueError):
        return None
    return start, end


def price(text, name_rx, label, src):
    m = re.search(name_rx + r'[^0-9]{0,80}?(\d{3})(?:[.,](\d{1,2}))?\s*(?:din|rsd)', text)
    if not m:
        fail(f'U obaveštenju nije pronađena cena za {label}. Moguće je da je Ministarstvo promenilo tekst.', src)
    p = float(m.group(1) + '.' + (m.group(2) or '0'))
    if not MIN_RSD <= p <= MAX_RSD:
        fail(f'{label}: pročitana cena {p} RSD/l nije u očekivanom opsegu ({MIN_RSD}–{MAX_RSD}).', src)
    return int(p) if p == int(p) else p


def belgrade_now():
    if '--now' in sys.argv:
        return dt.datetime.fromisoformat(sys.argv[sys.argv.index('--now') + 1])
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo('Europe/Belgrade')).replace(tzinfo=None)
    except Exception:
        return dt.datetime.utcnow() + dt.timedelta(hours=1)


def last_friday_15(now):
    d = now.date() - dt.timedelta(days=(now.weekday() - 4) % 7)
    if now.weekday() == 4 and now.hour < 15:
        d -= dt.timedelta(days=7)
    return d


def write(data):
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    now = belgrade_now()
    today = now.date().isoformat()
    old = json.load(open(DATA, encoding='utf-8'))

    if '--manual' in sys.argv:
        i = sys.argv.index('--manual')
        try:
            benzin, dizel = (float(x.replace(',', '.')) for x in sys.argv[i + 1:i + 3])
        except Exception:
            fail('Ručni unos: upišite obe cene, npr. 201 i 233.')
        benzin, dizel = (int(x) if x == int(x) else x for x in (benzin, dizel))
        for label, p in (('BMB 95', benzin), ('Evrodizel', dizel)):
            if not MIN_RSD <= p <= MAX_RSD:
                fail(f'Ručni unos: {label} {p} RSD/l nije u očekivanom opsegu ({MIN_RSD}–{MAX_RSD}).')
        start, src = last_friday_15(now), 'ručni unos'
    else:
        if '--file' in sys.argv:
            src = sys.argv[sys.argv.index('--file') + 1]
            page = open(src, encoding='utf-8').read()
        else:
            src = sys.argv[sys.argv.index('--url') + 1] if '--url' in sys.argv else newest_notice_url()
            try:
                page = fetch(src)
            except Exception as e:
                fail(f'Obaveštenje nije dostupno ({e}).', src)
        text = to_text(page)
        per = period(text)
        if not per:
            fail('U obaveštenju nije pronađen period važenja cena (od ... do ...).', src)
        p_start, p_end = per
        if now < p_start and p_start - now <= dt.timedelta(days=2):
            # The Ministry often publishes Friday's notice in the morning, valid from 15:00. GitHub also runs
            # scheduled jobs hours late, so a morning check can land here. The current prices are still valid:
            # change nothing and leave it to the Friday runs after 15:00.
            try:
                nb = price(text, r'(?:evro\s*)?premijum\s*bmb\s*95', 'BMB 95', src)
                nd = price(text, r'evro\s*dizel', 'Evrodizel', src)
                upcoming = f'BMB 95 {nb} RSD/l, Evrodizel {nd} RSD/l'
            except SystemExit:
                upcoming = 'cene se nisu mogle pročitati'
            msg = (f'Nove cene su objavljene, ali važe tek od {p_start:%d.%m.%Y. %H:%M} ({upcoming}). '
                   f'Do tada važe trenutne (BMB 95 {old["benzin"]}, Evrodizel {old["dizel"]} RSD/l); '
                   'upisaće ih provera posle 15:00. Ništa nije promenjeno.')
            print(msg)
            summary('### Cene goriva: nove cene najavljene\n\n' + msg + f'\n\nIzvor: {src}\n')
            return
        if not p_start <= now < p_end:
            fail(f'Najnovije obaveštenje važi od {p_start:%d.%m.%Y. %H:%M} do {p_end:%d.%m.%Y. %H:%M}, a provera je '
                 f'{now:%d.%m.%Y. %H:%M}. Nove cene još nisu objavljene ili ih skripta ne vidi.', src)
        benzin = price(text, r'(?:evro\s*)?premijum\s*bmb\s*95', 'BMB 95', src)
        dizel = price(text, r'evro\s*dizel', 'Evrodizel', src)
        if dizel == benzin:
            fail(f'BMB 95 i Evrodizel imaju istu cenu ({benzin} RSD/l), što ukazuje na grešku pri čitanju.', src)
        for name, new, prev in (('BMB 95', benzin, old['benzin']), ('Evrodizel', dizel, old['dizel'])):
            if abs(new - prev) > MAX_WEEKLY_JUMP:
                fail(f'{name}: nova cena {new} RSD/l razlikuje se od prethodne ({prev}) za više od {MAX_WEEKLY_JUMP} RSD. '
                     'Ako je promena stvarna, upišite je ručno (Run workflow).', src)
        start = p_start.date()

    print(f'Pročitano: BMB 95 {benzin} RSD/l, Evrodizel {dizel} RSD/l, važe od {start} (prethodno {old["benzin"]} / {old["dizel"]})')
    if benzin == old['benzin'] and dizel == old['dizel']:
        old['provereno'] = today
        write(old)
        summary(f'### Cene goriva: bez promene\n\nBMB 95 {benzin} RSD/l, Evrodizel {dizel} RSD/l (važe od {old["datum"]}, provereno {today}).\n\nIzvor: {src}\n')
        print(f'Bez promene, provereno {today}.')
        return
    prev_b, prev_d = old['benzin'], old['dizel']
    old.update({'datum': start.isoformat(), 'provereno': today, 'benzin': benzin, 'dizel': dizel,
                'izvor_preuzimanja': src if src.startswith('http') else BASE})
    write(old)
    summary(f'### Cene goriva: ažurirano\n\n| Gorivo | Bilo | Sada |\n|---|---|---|\n'
            f'| BMB 95 | {prev_b} RSD/l | **{benzin} RSD/l** |\n| Evrodizel | {prev_d} RSD/l | **{dizel} RSD/l** |\n\n'
            f'Važe od {old["datum"]}. Izvor: {src}\n')
    print(f'Upisano u src/data/gorivo.json (važe od {old["datum"]}).')


if __name__ == '__main__':
    main()
