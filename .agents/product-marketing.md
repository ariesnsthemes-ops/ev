# Product Marketing Context – evomobil.rs

**Document version:** v1
**Last updated:** 2026-11-28

## Product Overview
**One-liner:** Nezavisan katalog električnih automobila koji se zvanično prodaju u Srbiji.
**What it does:** Za svaki model: domet, baterija, punjenje, dimenzije, okvirna cena sa datumom i ovlašćeni distributeri po gradovima. Uz to mapa punjača, kalkulator troška vožnje (struja vs. gorivo) i poređenje modela.
**Product category:** informativni sajt / katalog („električni automobili Srbija“, „{model} cena srbija“).
**Product type:** sadržajni sajt (Astro), bez prodaje vozila.
**Business model:** kasnije oglašavanje (cenovnik oglasa postoji); trenutno bez reklama, sajt je na noindex dok ne stignu saglasnosti brendova.

## Target Audience
**Ko čita:** fizička lica u Srbiji koja razmišljaju o prvom električnom autu; manje firme koje kupuju službeno vozilo.
**Primary use case:** suziti izbor pre odlaska u salon – koji model, koliki domet, koliko košta, ko ga prodaje u mom gradu.
**Jobs to be done:**
- uporediti modele iste klase na jednom mestu, bez marketinga uvoznika
- proceniti da li domet i punjenje odgovaraju njegovoj svakodnevici
- naći ovlašćenog prodavca u svom gradu

## Problems & Pain Points (za blog, ne za uvodne tekstove modela)
- domet zimi i na auto-putu
- punjenje kada živiš u zgradi, kućni punjač, javni punjači i naplata
- servis i rezervni delovi za nove (kineske) brendove
- trajanje baterije, polovni EV
- subvencije (rokovi se menjaju svake godine)

## Competitive Landscape
**Direct:** sajtovi uvoznika (jednostrani, svaki samo svoj brend), polovniautomobili.rs (oglasi, ne katalog novih EV).
**Secondary:** auto portali (b92 automobili, Kurir) – vesti i testovi, bez strukturisanog poređenja.
**Indirect:** Facebook grupe vlasnika EV, forumi.

## Differentiation
- svi brendovi na jednom mestu, ista struktura podataka za svaki model
- podatak uvek sa izvorom („prema podacima proizvođača ili uvoznika“) i datumom
- iskrena mana ili ograničenje uz svaki model
- lokalno: distributeri po gradovima, mapa punjača u Srbiji, kalkulator sa cenama struje i goriva u Srbiji

## Brand Voice
| Osobina | Znači | Ne znači |
|---|---|---|
| Konkretan | broj, jedinica, situacija („Beograd–Niš bez punjenja“) | „odličan domet“, „vrhunska udobnost“ |
| Iskren | navede manu ili ograničenje | kritika radi kritike, poređenje „ko je bolji“ |
| Smiren | informiše kao upućen prijatelj | prodajni ton, uzvici, superlativi |
| Lokalan | piše za kupca u Srbiji | prevedeni tekst sa stranog sajta |

**Reči koje koristimo:** domet po WLTP normi, brzo punjenje (DC), od 10 do 80 %, prtljažnik u litrima, „prema podacima proizvođača ili uvoznika“, ovlašćeni distributer.
**Nikad ne koristimo (i zašto):** „savršen“, „vrhunski“, „revolucionaran“, „nezaboravno iskustvo“, „u današnjem svetu“ (prazne fraze, zvuče kao reklama ili AI); „garantovano“, „najbolji“ (zvuči kao obećanje u ime brenda); cene i subvencije u uvodnim tekstovima (zastarevaju).

## Pravila za uvodni tekst modela (`intro` u model_content.json)
- 100–140 reči, jedan pasus, latinica, ekavica
- sadrži: kakav je auto i veličina, baterija i domet (WLTP), brzo punjenje, prtljažnik, jednu stvar po kojoj se model izdvaja, jednu iskrenu manu ili ograničenje, sa čim se poredi u istoj klasi
- bez cena i bez subvencije; bez prepisivanja teksta uvoznika (samo činjenice, naš tekst)
- različit početak i kraj od teksta do teksta (ne „X je … dužine …“ svuda)
- modeli za koje je uvoznik poslao svoj tekst (Geely E5) se ne diraju

## Goals
**Business goal:** rangiranje za „{model} cena srbija“ i „električni automobili srbija“ posle skidanja noindex-a.
**Conversion action:** klik na distributera / kalkulator / poređenje.

## Learnings
| Date | Learning | Evidence | Applies to | Status |
|------|----------|----------|------------|--------|
| 2026-11-28 | Podatak u koji nismo sigurni (verzija za srpsko tržište, oprema, poređenja cena) se izostavlja; bolje kraći tekst nego netačan | odluka vlasnika | svi tekstovi | active |
| 2026-11-28 | Strahovi kupaca (zima, punjači, servis) idu u blog, ne u uvod modela | odluka vlasnika | uvodni tekstovi, blog | active |
| 2026-11-28 | Subvencija se ne pominje u tekstovima dok se ne potvrdi program za 2027. | odluka vlasnika; rok 2026. bio 1. 12. | svi tekstovi | active |
| 2026-11-28 | Tekst uvoznika (Geely E5) ima prednost nad našim | odluka vlasnika | model_content.json | active |

## Changelog
- v1 (2026-11-28) — Initial context.
