// Blog helpers shared by blog.astro, blog/[slug].astro and the sitemap.
import { getCollection, type CollectionEntry } from 'astro:content';
import { readdirSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';

export type Post = CollectionEntry<'blog'>;
export const CATEGORIES = ['Poređenja', 'Punjenje', 'Kupovina', 'Saveti', 'Vesti'] as const;

/** Published posts, newest first (featured first among equals). */
export async function posts(): Promise<Post[]> {
  const all = await getCollection('blog', (p) => !p.data.draft);
  return all.sort((a, b) => b.data.published.getTime() - a.data.published.getTime() || Number(b.data.featured) - Number(a.data.featured));
}

const MONTHS = ['januar', 'februar', 'mart', 'april', 'maj', 'jun', 'jul', 'avgust', 'septembar', 'oktobar', 'novembar', 'decembar'];
export const dateSr = (d: Date) => `${d.getUTCDate()}. ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}.`;
export const iso = (d: Date) => d.toISOString().slice(0, 10);

/** Reading time at about 200 words a minute, at least 2 minutes. */
export const minutes = (body = '') => Math.max(2, Math.round(body.split(/\s+/).filter(Boolean).length / 200));
export const minTxt = (n: number) => `${n} min čitanja`;

/** Slugs and last-change dates of the published posts, read straight from the files (the sitemap is built synchronously). */
export function blogFiles(): { slug: string; date: string }[] {
  const dir = resolve('src/content/blog');
  let files: string[] = [];
  try { files = readdirSync(dir).filter((f) => f.endsWith('.md')); } catch { return []; }
  return files.flatMap((f) => {
    const fm = readFileSync(resolve(dir, f), 'utf8').split('---')[1] || '';
    if (/^draft:\s*true/m.test(fm)) return [];
    const date = (fm.match(/^updated:\s*(\S+)/m) || fm.match(/^published:\s*(\S+)/m) || [])[1] || '';
    return [{ slug: f.slice(0, -3), date: date.replace(/['"]/g, '') }];
  });
}

import { DIMS, brands, kwhTxt, models, rangeTxt } from './site';
import { E, mm } from './util';

/** Post image: its own photo, or the photos of the compared models side by side. */
export function postImage(d: Post['data'], pre: string, cls: string, size: 'big' | 'small'): string {
  if (d.image) return `<img class="${cls}" src="${pre}img/${d.image}" alt="${E(d.imageAlt)}" width="1280" height="800"${size === 'big' ? ' fetchpriority="high"' : ' loading="lazy" decoding="async"'}>`;
  const ms = (d.heroModels.length ? d.heroModels : d.compare).map((i) => models[i]).filter((m) => m && m.photo);
  return `<div class="${cls} b-duo n${ms.length}">` + ms.map((m) => {
    const big = `${pre}img/${m.photo}`, small = big.slice(0, -5) + '-640.webp';
    return `<img src="${size === 'big' ? big : small}" alt="${E(m.full)}" loading="${size === 'big' ? 'eager' : 'lazy'}" decoding="async">`;
  }).join('<span class="b-vs" aria-hidden="true">vs</span>') + '</div>';
}

/** Side-by-side table of 2-3 models from the catalogue data (same figures as the Uporedi page). */
export function compareTable(ids: string[], pre: string, allVersions = false): string {
  const ms = ids.filter((i) => models[i]);
  const row = (label: string, f: (i: string) => string | null | undefined) => `<tr><th scope="row">${label}</th>${ms.map((i) => { const v = f(i); return `<td>${v ? E(String(v)) : '–'}</td>`; }).join('')}</tr>`;
  const d = (i: string) => DIMS[i] ?? ({} as any);
  return `<div class="b-cmp"><div class="tbl"><table><thead><tr><th></th>${ms.map((i) => `<th scope="col"><a href="${pre}modeli/${i}">${E(models[i].full)}</a></th>`).join('')}</tr></thead><tbody>`
    + row('Karoserija', (i) => models[i].cls)
    + row('Domet (WLTP)', (i) => rangeTxt(models[i], allVersions))
    + row('Baterija', (i) => kwhTxt(models[i]))
    + row('Dužina', (i) => d(i).length_txt || mm(d(i).length_mm))
    + row('Širina', (i) => mm(d(i).width_mm))
    + row('Visina', (i) => d(i).height_txt || mm(d(i).height_mm))
    + row('Sedišta', (i) => d(i).seats)
    + `</tbody></table></div><div class="b-cmp-foot"><a class="b-btn" href="${pre}uporedi?modeli=${ms.join(',')}">Otvori u poređenju</a><span>Dodajte i treći model i prikažite samo razlike.</span></div></div>`;
}

/** Ids of every catalogue model of the given brands, in catalogue order. */
export const idsOfBrands = (slugs: string[]) => slugs.filter((s) => brands[s]).flatMap((s) => brands[s].models);
