/**
 * Side-by-side pages of two models (uporedi/<a>-vs-<b>.html). The pairs and their hand-written texts are in
 * data/comparisons.json; every number on the page is read from the catalogue, so it never goes out of step with the model pages.
 * A pair with a hidden or removed model disappears by itself.
 */
import pairsJson from '../data/comparisons.json';
import { DIMS, models } from './site';
import { E, num } from './util';

export interface Pair { a: string; b: string; lead: string; pa: string; pb: string }
export const PAIRS: Pair[] = (pairsJson as Pair[]).filter((p) => models[p.a] && models[p.b]);

const short = (id: string) => (id === 'byd-atto-2-comfort' ? 'byd-atto-2' : id);
export const pairSlug = (p: Pair) => `${short(p.a)}-vs-${short(p.b)}`;
export const pairTitle = (p: Pair) => `${models[p.a].full} ili ${models[p.b].full}`;
export const pairsOf = (id: string) => PAIRS.filter((p) => p.a === id || p.b === id);
export const pairLinks = (list: Pair[], pre: string) =>
  '<ul class="pair-links">' + list.map((p) => `<li><a href="${pre}uporedi/${pairSlug(p)}">${E(pairTitle(p))}</a></li>`).join('') + '</ul>';

const maxKwh = (id: string): number | null => {
  const v = [...String(models[id].kwh ?? '').matchAll(/\d+(?:[.,]\d+)?/g)].map((x) => parseFloat(x[0].replace(',', '.')));
  return v.length ? Math.max(...v) : null;
};
/** [label, sentence] rows: who is ahead and by how much. Versions with the longest range / largest battery are compared. */
export function pairDiffs(p: Pair): [string, string][] {
  const A = models[p.a], B = models[p.b], da = DIMS[p.a] ?? ({} as any), db = DIMS[p.b] ?? ({} as any);
  const out: [string, string][] = [];
  const add = (label: string, x: number | null | undefined, y: number | null | undefined, unit: string, word: string, same: number, f = (v: number) => num(v)) => {
    if (x == null || y == null) return;
    const diff = Math.round(Math.abs(x - y) * 10) / 10;
    out.push([label, diff === 0 ? 'isto kod oba modela' : `${x > y ? A.full : B.full}, ${word} ${f(diff)} ${unit}${diff <= same ? ' (praktično isto)' : ''}`]);
  };
  add('Veći domet (WLTP)', A.r, B.r, 'km', 'za', 10);
  add('Veća baterija', maxKwh(p.a), maxKwh(p.b), 'kWh', 'za', 1);
  const cm = (v: number) => num(Math.round(v) / 10);
  add('Duži', da.length_mm, db.length_mm, 'cm', 'za', 20, cm);
  add('Viši', da.height_mm, db.height_mm, 'cm', 'za', 10, cm);
  if (da.seats && db.seats) out.push(['Broj sedišta', da.seats === db.seats ? `${da.seats} kod oba modela` : `${A.full}: ${da.seats}, ${B.full}: ${db.seats}`]);
  return out;
}
