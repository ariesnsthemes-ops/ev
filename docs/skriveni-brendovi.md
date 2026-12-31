# Privremeno skriveni brendovi (decembar 2026)

Brendovi koji čekaju saglasnost uvoznika su skriveni preko jednog prekidača u `site.config.mjs`:

```js
HIDDEN_BRANDS: ['bmw', 'changan', 'dacia', 'dongfeng', 'fiat', 'foton', 'mini', 'renault', 'volvo'],
```

**31.12.2026:** Volkswagen, Audi, Cupra i Porsche su dali saglasnost i vraćeni su na sajt (uz sajtove svih dilera, na zahtev uvoznika).

Kad stigne saglasnost: obriši slug brenda iz liste i ponovo objavi sajt. Podaci brenda (modeli, slike, cene, distributeri) nisu dirani i vraćaju se sami.

## Šta je još ručno promenjeno

### Blog postovi postavljeni na `draft: true`

- `src/content/blog/elektricni-automobili-sa-7-sedista.md` (vratiti kad Volvo da saglasnost; post poredi IONIQ 9, EV9 i EX90)

Vraćanje: obriši red `draft: true` na vrhu posta.

### Ostale izmene u blogu

- `domet-elektricnog-automobila-zimi.md`: iz izvora je izbačen red
  `- ["Volvo: domet električnog automobila zimi", "https://www.volvocars.com/ba/news/electrification/maximising-range-in-your-electric-car-during-winter/"]`

### Rečenice u uvodima modela (`src/data/model_content.json`)

Iz poređenja sa konkurentima izbačeni su skriveni modeli. Original je ispod, da se vrati kad brend ponovo bude na sajtu.

| Model | Original | Sada |
|---|---|---|
| byd-dolphin-surf | Najbliži konkurenti po veličini i nameni su Hyundai Inster, Leapmotor T03 i Dacia Spring. | Najbliži konkurenti po veličini i nameni su Hyundai Inster i Leapmotor T03. |
| kia-ev9 | Najbliži konkurent mu je Hyundai Ioniq 9, a u ovoj veličini i Volvo EX90. | Najbliži konkurent mu je Hyundai Ioniq 9. |
| peugeot-e-208 | Slične veličine su Renault 5, Citroën ë-C3 i VW ID.3 Neo. | Slične veličine su Citroën ë-C3 i VW ID.3 Neo. |
| peugeot-e-2008 | U istoj klasi su Opel Frontera Electric, Renault 4 i Kia EV3. | U istoj klasi su Opel Frontera Electric i Kia EV3. |
| kia-ev2 | Po veličini i ceni se poredi sa BYD Atto 2, Opel Fronterom i Renaultom 4. | Po veličini i ceni se poredi sa BYD Atto 2 i Opel Fronterom. |
| leapmotor-t03 | Po veličini i nameni ga porede sa Dacijom Spring, Hyundai Insterom i BYD Dolphin | Po veličini i nameni ga porede sa Hyundai Insterom i BYD Dolphin |
| byd-atto-2-comfort | uporedite ga sa Opel Fronterom i Renaultom 4, | uporedite ga sa Opel Fronterom, |
| hyundai-inster | Po veličini i nameni ga porede sa Dacijom Spring, Leapmotorom T03 i BYD Dolphin | Po veličini i nameni ga porede sa Leapmotorom T03 i BYD Dolphin |
| ford-puma-gen-e | Po veličini i nameni se poredi sa Opel Fronterom, Peugeotom e-2008 i Renaultom 4. | Po veličini i nameni se poredi sa Opel Fronterom i Peugeotom e-2008. |

### Početna strana (`src/pages/index.astro`)

- "Koje brendove pratimo": izbačeni primeri "Dongfeng Box" i "Foton eTunland".

## Šta je namerno ostalo

- Pominjanje Volkswagen grupe/platforme MEB kao činjenica o drugim brendovima (Ford Explorer, Ford Capri, Škoda), "VW Golf" i "VW Polo" kao poređenje veličine.
- Geely tekst: "Volvo Cars, Zeekr i Lynk & Co" kao deo Geely grupe.
- Imena punjača na mapi punjača (npr. punjač kod Porsche ili Renault salona), jer su to lokacije, ne brendovi u katalogu.
