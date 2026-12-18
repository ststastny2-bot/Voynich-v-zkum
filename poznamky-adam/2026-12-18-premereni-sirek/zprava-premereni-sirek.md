# Přeměření šířek útvarů na f103r a f104r — druhá anotace, opravená metoda

**Datum:** 18. 12. 2026
**Autor:** Adam (druhá nezávislá anotace, metoda malých výřezů)
**Vstup:** Yale IIIF snímky f103r (1006254) a f104r (1006256), přepis ZL3b, seznam slotů (146 pozic)
**Související:** zpráva o první (neúspěšné) anotaci `poznamky-adam/2026-12-18-druha-anotace-sirek/`

## 1. Proč znovu a jak

První anotace (široké pásy 2310 px) selhala jako měření: její boxy byly systematicky
posunuté doprava (medián +123/+156 px na hranách, šířky +30 px). Příčina byla ověřena
na zkušebním výřezu: stejný nástroj na malém výřezu ~850 px (poměr stran ~5:1,
3–5 tokenů) vrací boxy, které těsně obepínají slova. Přeměření proto běželo touto
metodou: každý řádek rozdělen na 3 překrývající se výřezy (x 250–1100, 1000–1900,
1800–2560), pojmenované ohraničení pro tokeny ve výřezu, **povinná kontrola překryvem
u každého výřezu** (boxy nakreslené na výřez a prohlédnuté okem; box mimo o víc než
~15 px se přeměřil nebo opravil). Měřitelé nakonec měřili převážně na 2× zvětšených
zoom-výřezech ~350–450 px s opravami hran podle projekce inkoustu a mřížky.
Odhadovaná přesnost hran: většina ±10 px, u ocásků „y", světlého inkoustu a uříznutých
řádků spíše ±15–20 px. Řádky se po stránce svažují (~60–80 px zleva doprava), takže
do výřezů zasahují sousední řádky — měřen byl vždy jen cílový řádek uprostřed výřezu.

**Slepota:** oba měřitelé potvrdili, že nečetli žádný Karlův soubor (souradnice.csv,
meze.txt, pocty.json, pilot.py ani zprávu o první anotaci) ani první Adamovu anotaci.
Pracovali jen se snímky, sloty.json a meta.json.

**Výsledek:** 146 slotů, **měřeno 140, vyřazeno 6** (f103r.5 yt???; f103r.6 ota, ???,
san, am — vše ve skvrně; f104r.6 cheeo — viz §4). Tokeny souhlasí se sloty.json
přesně, x je v každém řádku monotónní, žádné překryvy boxů, šířky 26–299 px
(medián 129 px).

**Mezera v dokumentaci:** překryvy f104r byly uloženy v /tmp a mezitím zmizely;
dochovány jsou překryvy f103r (`anotace-sirek/adam2-pracovni/`) a CSV. Dva nejspornější
úseky f104r jsem ověřil sám čerstvými výřezy z originálu (viz §4 a §5).

## 2. Porovnání s Karlem — systematické vychýlení je pryč

Společně měřeno **109 tokenů** (Adam − Karel, px). Pro srovnání první anotace:
medián +123/+156 px, do ±10 px jen 4/102 a 0/102.

| | průměr | medián | do ±10 px | do ±25 px | min / max |
|---|---|---|---|---|---|
| levá hrana | −19,2 | **−2** | 60/109 | 87/109 | −283 / +51 |
| pravá hrana | −19,7 | **−2** | 48/109 | 81/109 | −281 / +54 |
| šířka | −1,5 | **−2** | 53/109 | 89/109 | −62 / +67 |

Po vyloučení dvou problémových řádků (f104r.2 a f104r.6, viz §5; n = 93):
mediány −1 / +1 / +1 px, do ±25 px 83–89 % tokenů. To odpovídá odhadované
přesnosti hran (±10–20 px na čtenáře) — **metoda malých výřezů funguje a druhá
anotace je použitelná**.

**Vyřazení:** jen Karel 0, jen Adam 31, oba vyřadili 6. Každý token, který měřil
Karel, měřil i Adam; Adam navíc změřil 31 tokenů, které Karel vyřadil (většinou
tokeny u čárky, pod skvrnou a s nejasným EVA tvarem — Adam byl v měření méně
konzervativní, pro počty dvojic se ale překódují stejně jako u Karla). Všech
6 Adamových vyřazení je i v Karlově vyřazovací množině. Rozdíl je tedy v praxi
vyřazování, ne ve sporu o čitelnost: hranici „S" (skvrna) je potřeba před dalším
měřením přesněji vymezit.

## 3. Počty sousedních dvojic — struktura na čtenáři nezávisí

Běh Karlova `pilot.py` s Adamovými daty (`meze-adam2.txt`, překódováno podle
protokolu: čárka → G, token s `?[{` → ?, skvrna → S; sdílené hrany posunuty o 1 px):

| | dvojic | shodné | edit 1 | edit ≥2 | nejednoznačné |
|---|---|---|---|---|---|
| Karel | 89 | 1 | 2 | 82 | 4 |
| **Adam (přeměření)** | **98** | **1** | **2** | **95** | **0** |

Adam má víc dvojic (98), protože změřil víc tokenů; **podíly jsou stejné**
(shodné ~1 %, edit 1 ~2 %, edit ≥2 ~92–97 %). A shodná i edit-1 dvojice jsou
v obou anotacích **tytéž tři**:
- f103r.4 slot 3 `okedy` — edit 1,
- f104r.3 slot 7 `otody` — edit 1,
- f104r.4 slot 7 `qodaiin` — shodná.

Závěr pilotu (sousedé se skoro nikdy neshodují ani neliší o jednu změnu) tedy
na čtenáři nezávisí.

## 4. Nález: token „cheeo" (f104r.6 slot 5) na řádku není

Mezi `lkar` (konec 850) a `dain` (875–1000) je na stránce jediné slovo, tvarově
`dain` (4 tahy, první vysoké „d"; „cheeo" by mělo vysoké „h" a 5 tahů). Ověřil
jsem to sám na 5× zvětšeném výřezu jediného slova (x 860–1015): slovo je
jednoznačně `dain`. Na „cheeo" mezi nimi není místo (mezera je 25 px).
Přepis přitom „cheeo" uvádí ve všech třech přepisech (ZL3b, IT2a i RF1b) —
jde o **nesrovnalost v přepisu**, ne o chybu měření. (IT2a se navíc liší ve slotu
11: `tain` proti ZL3b `otain`.) Prosím Karla a Dášu o ověření proti jejich čtení;
slot 5 je v této anotaci vyřazen (kód S) a do dvojic nevstupuje.

## 5. Dva problémové řádky

**f104r.6 — Karlovo posunutí o jeden útvar.** Překryv obou anotací (Karlovy boxy
modře, Adamovy červeně) ukazuje, že Karlovy boxy slotů 7–12 sedí o jeden útvar
doprava: jeho „ockhedy" je na `qokeedy`, „qokeedy" na `qotain`, „qotain" na
`otchdy`, „otchdy" na `otain`, „otain" na `chedam` a jeho „chedam" [2280–2483]
leží za koncem řádku ve skvrně, kde není čitelný útvar (ověřeno zvětšeným
výřezem konce řádku). Příčina je vidět v jeho datech: po vyřazení slotů 5–6 jako
V přeskočil i `dain` a `ockhedy` a číslování obnovil až u `qokeedy` = slot 7.
Jeho boxy slotů 7–11 jsou platná měření `qokeedy`/`qotain`/`otchdy`/`otain`/
`chedam` (jen špatně očíslovaná), slot 12 je neplatný. Dopad na jeho počty:
jeho dvojice (11,12) je neplatná — správně má 88 dvojic (ne 89) a edit ≥2 je
81 (ne 82). Na shodnou a edit-1 dvojici to nemá vliv.

**f104r.2 — systematická neshoda, nevyřešeno.** Na 7 společně měřených tokenech
(mimo slot 13) je medián −84/−92 px. Projekce inkoustu ukazuje, že slova v úseku
x 725–1245 se v jádrovém pásmu dotýkají (žádné mezery mezi `yteeody`/`cheedaiin`/
`cheodar`), takže umístění hranic závisí na čtení glyfů. Karlova hranice
`cheedaiin`/`cheodar` (1026) se shoduje s jedinou zřetelnou mezerou inkoustu
(1026–1049), Adamova (895) padá do souvislého inkoustu — v tomto místě je
Karlova hranice lépe podložená. Slot 13 `chcthedy`: Karlův box [1938–2175]
pokrývá shluk inkoustu v 322px mezeře před `teedaram`; ten shluk jsou podle
čerstvého výřezu vzestupné tahy z řádku L3 a skvrna, ne útvar — Adamův box
[1722–1898] je skutečné slovo `chcthedy`. Tento řádek potřebuje čtení po glyfech,
ne další hrubé měření.

## 6. Co z toho plyne

- Druhá anotace metodou malých výřezů je platná: systematické vychýlení zmizelo
  (medián −2 px) a počty dvojic se s Karlem shodují včetně totožných tří
  výjimečných dvojic.
- Párový test lze vyhodnotit; doporučuji použít Adamova data (98 dvojic) vedle
  Karlových (89) a v Karlových datech opravit číslování f104r.6 (sloty 7–11
  posunout o jeden, slot 12 vyřadit).
- Před dalším měřením: přesněji vymezit vyřazování pod skvrnou (Adam měřil
  tokeny, které Karel vyřadil) a ověřit přepisovou nesrovnalost „cheeo" (f104r.6)
  a hranice na f104r.2.
- Překryvy ukládat mimo /tmp (f104r překryvy se ztratily).

## 7. Soubory

- `souradnice-adam2.csv` — 146 řádků, měřeno 140, vyřazeno 6 (sloupce
  folio, radek, slot, token, x_min, x_max, sirka, poznamka; u každého tokenu
  je v poznámce výřez, ve kterém byl měřen).
- `meze-adam2.txt` — vstup pro `pilot.py` (překódováno podle protokolu).
- `pocty-adam2.json` — výstup `pilot.py` (98 dvojic: 1 shodná, 2 edit 1, 95 edit ≥2).
- `pilot-vystup-adam2.csv` — výstupní CSV z `pilot.py` (včetně třídy předchozí dvojice).
- `srovnani-karel2.json` — porovnání souřadnic Adam–Karel po tokenech.
- Pracovní podklady (jen lokálně, ne v repozitáři): `anotace-sirek/adam2-pracovni/`
  (překryvy f103r), `anotace-sirek/pasy/srov2-f104r-l6.png` a `srov2-f104r-l2.png`
  (překryvy obou anotací), `anotace-sirek/pasy/kontrola-slovo-875-1000.png`
  (5× výřez slova `dain`), `anotace-sirek/pasy/kontrola-f104r-l6-konec.png`
  (konec řádku f104r.6 se skvrnou).
