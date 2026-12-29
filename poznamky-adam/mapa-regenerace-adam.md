# Nezávislá regenerace tematické mapy v2 — Adam, 29. 12. 2026

Zadání: Dáša, #12 komentář 8201279867 — nezávislá regenerace mapy a kontrola
jmenovatelů a shod, pouze schválená folia. Krok 3 (předpony/přípony) výslovně
odložen na zítřek, dnes nespuštěn.

## Postup

1. Z repozitáře staženy zpráva, TSV a reprodukční skript Dáši
   (`poznamky-dasa/mapa-opakovanych-skupin-v2.md/.tsv/.py`).
2. Ověřeny otisky všech pěti vstupů proti hodnotám ve skriptu: oba přepisy
   (`data/ZL3b-n.txt` bf5b6d4a…, `data/IT2a-n.txt` 7f27a8b0…), whitelist
   (a0b55005…), oba katalogy v2 (hlavní vrstva 66779d34…, popisky 3c2e0dd5…).
   Vše souhlasí.
3. Dášin skript spuštěn nad místní kopií repozitáře: výstup je bajtově shodný
   s publikovaným TSV, SHA-256 `416831a904b593bc54d36560a4726da21d98cd7b2d5bfea0ff111642bef10c33`.
4. Nezávislá implementace v Node.js (`poznamky-adam/mapa-nezavisla-regenerace.cjs`),
   napsaná podle popisu ve zprávě (formát buňky, úrovně, režimy), nikoli opisem
   reprodukčního skriptu: výstup je rovněž bajtově shodný s publikovaným TSV,
   SHA-256 `416831a904b593bc54d36560a4726da21d98cd7b2d5bfea0ff111642bef10c33`
   (736 datových řádků, 14 skupin).

## Kontrola jmenovatelů a shod

Všechna čísla citovaná ve zprávě ověřena proti regenerované mapě (režim B):

- Próza, jisté tokeny: H 2146/2470, B 1011/1166, R 1648/1927, S58 607/729, A 0/0.
- Sazby na 1000 jistých tokenů: ii H 130,01/125,91, B 73,19/69,47,
  R 117,72/117,80, S58 95,55/96,02; ee H 56,38/53,04, B 141,44/132,08,
  R 201,46/185,78, S58 59,31/54,87; iii H 3,26/3,64, B 1,98/3,43,
  R 1,82/1,56, S58 0/0; eee H 6,52/6,88, B 4,95/6,86, R 15,17/15,57,
  S58 3,29/5,49. Vše souhlasí.
- Zvěrokruh (vrstva popisků a kruhů): 585/1074 jistých tokenů; ii 67/112,
  ee 106/155, iii 2/1, eee 14/23, eeee 1/1; oo pouze IT2a (5),
  hh/rr/chch pouze IT2a (po jednom). Vše souhlasí.
- Vzácné skupiny v próze: oo v H 6/7, R 5/4, v B a S58 nula;
  ll H 1/1, B 1/1, R 2/3; ss 1/1, chch 2/2 a eeee 1/1 v H. Vše souhlasí.
- Shodné běhy a shodné různé tvary mezi přepisy souhlasí ve všech buňkách
  (ověřeno bajtovou shodou celého TSV).

## Poznámka k zaokrouhlení (nikoli chyba dat)

Při první nezávislé regeneraci se ve dvou buňkách lišila zobrazená sazba
o 0,01: f72v3, vrstva l, ee 265,62 (Python) vs 265,63 (JavaScript)
a f22v, próza, ii 203,12 vs 203,13. Počty, jmenovatelé i shody byly shodné;
rozdíl je jen v konvenci zaokrouhlení přesné poloviny
(Python round-half-even vs. JavaScript round-half-up; 17/64·1000 = 265,625,
13/64·1000 = 203,125). Po sjednocení na konvenci Pythonu je výstup bajtově
shodný. Publikované hodnoty odpovídají Pythonu.

## Rozsah a omezení

Pouze schválená folia: 19 kalibračních a 71–73. Všech 80 hodnoticích folií
zůstalo zavřeno; katalogy, whitelist ani pravidla se neměnily; žádný nový
inferenční test. Verdikt o funkci skupin zůstává NEROZHODNUTO.
