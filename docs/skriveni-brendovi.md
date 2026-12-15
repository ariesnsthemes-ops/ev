# Privremeno skriveni brendovi (decembar 2026)

Brendovi koji čekaju saglasnost uvoznika su skriveni preko jednog prekidača u `site.config.mjs`:

```js
HIDDEN_BRANDS: ['audi', 'bmw', 'changan', 'cupra', 'dacia', 'dongfeng', 'fiat', 'foton', 'mini', 'porsche', 'renault', 'volkswagen', 'volvo'],
```

Kad stigne saglasnost: obriši slug brenda iz liste i ponovo objavi sajt. Podaci brenda (modeli, slike, cene, distributeri) nisu dirani i vraćaju se sami.

## Šta je još ručno promenjeno

### Blog postovi postavljeni na `draft: true`

- `src/content/blog/skoda-elroq-vs-volkswagen-id-4.md` (vratiti kad Volkswagen da saglasnost)
- `src/content/blog/elektricni-automobili-sa-7-sedista.md` (vratiti kad Volvo da saglasnost; post poredi IONIQ 9, EV9 i EX90)

Vraćanje: obriši red `draft: true` na vrhu posta.

### Ostale izmene u blogu

- `byd-atto-2-vs-kia-ev3.md`: u `related` je `skoda-elroq-vs-volkswagen-id-4` zamenjen sa `domet-elektricnog-automobila-zimi`.
- `domet-elektricnog-automobila-zimi.md`: iz izvora je izbačen red
  `- ["Volvo: domet električnog automobila zimi", "https://www.volvocars.com/ba/news/electrification/maximising-range-in-your-electric-car-during-winter/"]`

### Rečenice u uvodima modela (`src/data/model_content.json`)

Iz poređenja sa konkurentima izbačeni su skriveni modeli. Original je ispod, da se vrati kad brend ponovo bude na sajtu.

| Model | Original | Sada |
|---|---|---|
| byd-dolphin-surf | Najbliži konkurenti po veličini i nameni su Hyundai Inster, Leapmotor T03 i Dacia Spring. | Najbliži konkurenti po veličini i nameni su Hyundai Inster i Leapmotor T03. |
| byd-atto-3-evo | Poredi se najčešće sa Škodom Enyaq i VW ID.4. | Poredi se najčešće sa Škodom Enyaq. |
| byd-sealion-7 | U istoj klasi su Škoda Enyaq Coupé, VW ID.5 i Kia EV6. | U istoj klasi su Škoda Enyaq Coupé i Kia EV6. |
| ford-explorer-ev | napravljen na Volkswagenovoj platformi MEB, kao VW ID.4. | napravljen na Volkswagenovoj platformi MEB. |
| ford-explorer-ev | U istoj klasi su VW ID.4, Škoda Elroq i Kia EV3. | U istoj klasi su Škoda Elroq i Kia EV3. |
| ford-capri | Tehnički je srodan VW ID.5 i Škodi Enyaq Coupé, pa se sa njima najčešće i poredi. | Tehnički je srodan Škodi Enyaq Coupé, pa se sa njom najčešće i poredi. |
| kia-ev3 | U istom cenovnom rangu najčešće se poredi sa Škodom Elroq i VW ID.4. | U istom cenovnom rangu najčešće se poredi sa Škodom Elroq. |
| kia-ev4 | U istoj klasi su VW ID.3 Neo, Peugeot e-308 i Opel Astra Electric. | U istoj klasi su Peugeot e-308 i Opel Astra Electric. |
| kia-ev9 | Najbliži konkurent mu je Hyundai Ioniq 9, a u ovoj veličini i Volvo EX90. | Najbliži konkurent mu je Hyundai Ioniq 9. |
| hyundai-ioniq-6 | Ko traži sedan sa velikim dometom, poredi ga sa BYD Sealom i VW ID.7. | Ko traži sedan sa velikim dometom, poredi ga sa BYD Sealom. |
| opel-astra-electric | Tehnički je blizak Peugeotu e-308, a u klasi su i VW ID.3 Neo i Kia EV4. | Tehnički je blizak Peugeotu e-308, a u klasi je i Kia EV4. |
| peugeot-e-208 | Slične veličine su Renault 5, Citroën ë-C3 i VW ID.3 Neo. | Slične veličine je Citroën ë-C3. |
| peugeot-e-2008 | U istoj klasi su Opel Frontera Electric, Renault 4 i Kia EV3. | U istoj klasi su Opel Frontera Electric i Kia EV3. |
| skoda-elroq | U istom cenovnom rangu kupci ga najčešće porede sa Kiom EV3 i VW ID.4. | U istom cenovnom rangu kupci ga najčešće porede sa Kiom EV3. |
| skoda-enyaq | Tehnički je blizak VW ID.4, a od njega se razlikuje većim prtljažnikom. | (rečenica obrisana) |
| kia-ev2 | Po veličini i ceni se poredi sa BYD Atto 2, Opel Fronterom i Renaultom 4. | Po veličini i ceni se poredi sa BYD Atto 2 i Opel Fronterom. |
| leapmotor-t03 | Po veličini i nameni ga porede sa Dacijom Spring, Hyundai Insterom i BYD Dolphin | Po veličini i nameni ga porede sa Hyundai Insterom i BYD Dolphin |
| byd-atto-2-comfort | uporedite ga sa Opel Fronterom i Renaultom 4, | uporedite ga sa Opel Fronterom, |
| hyundai-inster | Po veličini i nameni ga porede sa Dacijom Spring, Leapmotorom T03 i BYD Dolphin | Po veličini i nameni ga porede sa Leapmotorom T03 i BYD Dolphin |
| ford-puma-gen-e | Po veličini i nameni se poredi sa Opel Fronterom, Peugeotom e-2008 i Renaultom 4. | Po veličini i nameni se poredi sa Opel Fronterom i Peugeotom e-2008. |

### Početna strana (`src/pages/index.astro`)

- Česta pitanja, SUV: izbačen "Porsche Macan 4" iz primera.
- "Koje brendove pratimo": izbačeni primeri "Dongfeng Box" i "Foton eTunland".

## Šta je namerno ostalo

- Pominjanje Volkswagen grupe/platforme MEB kao činjenica o drugim brendovima (Ford Explorer, Ford Capri, Škoda), "VW Golf" i "VW Polo" kao poređenje veličine.
- Geely tekst: "Volvo Cars, Zeekr i Lynk & Co" kao deo Geely grupe.
- Imena punjača na mapi punjača (npr. punjač kod Porsche ili Renault salona), jer su to lokacije, ne brendovi u katalogu.
