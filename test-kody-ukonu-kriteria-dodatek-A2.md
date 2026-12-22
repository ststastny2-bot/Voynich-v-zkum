# Dodatek A.2 (ZAMČENÝ NÁVRH) ke kritériím testu kódů úkonů (#18)

**Stav:** zamčený návrh Adama z 22. 12. 2026, neschváleno. Nic se podle
něj nepočítá, dokud ho neschválí Standa a neprojde ho tým v #18.
Validace zůstává ve stavu **ČEKÁ** — skript se nespustil, výstupní
JSON neexistuje, 80 hodnoticích folií je nedotčeno.
**Navazuje na:** `test-kody-ukonu-kriteria-dodatek-A.md` (zamčený návrh
20. 12. 2026, commit 4528f865, neschváleno) a
`test-kody-ukonu-kriteria-dodatek-A1.md` (zamčený návrh 21. 12. 2026,
commit 8c81a8a3, neschváleno) a na druhou statickou metodickou
kontrolu Dáši (#18, komentář 7932793693, 22. 12. 2026).
Dáša nic nespouštěla, hodnoticí folia zůstávají nedotčena; jde
o statickou kontrolu zamčeného znění Dodatku A.1 a validačního skriptu.
**Soubory:** kritéria `test-kody-ukonu-kriteria-dodatek-A2.md`
(tento soubor), skript `test_kody_ukonu_dodatekA.py` (aktualizovaný,
viz §5), výsledky `test-kody-ukonu-dodatekA-validace.json`, zpráva
`test-kody-ukonu-dodatekA-validace.md` (píše se až po běhu).

## 1. Nezávislé podstreamy pro permutační nuly foldů

**Nález Dáši:** `permutation_null` i `permutation_null_pos`
inicializují při každém volání čerstvý `default_rng(42)`,
resp. `default_rng(43)`. `crossfit` i `crossfit_f120` proto
staví nuly obou foldů ze stejného RNG streamu a `_merge_nulls`
pak páruje korelované realizace podle indexu. Disjunktní folia
sama nezaručují nezávislé náhodné tahy. Zdůvodnění v Dodatku A.1
(„každý fold používá čerstvý `default_rng(42)`, takže i-tá
dvojice je jeden společný tah") je chybné — shodný stream tahy
synchronizuje, ne osamostatňuje.

**Ověření Adamem (22. 12. 2026):** nález potvrzen ve skriptu
(`permutation_null`, ř. 568; `permutation_null_pos`, ř. 582;
obě volání `run_contrast` v `crossfit` i `crossfit_f120`).
Syntetický protipříklad Dáši přepočten přesnou enumerací:
dva stejně vážené foldy, každý s pěti stejně pravděpodobnými
permutačními skóre [0,0,0,0,1]. Při úplné synchronizaci je
společný průměr 0 s pravděpodobností 80 %, 1 s 20 %,
variance 0,16 a p95 = 1. Při nezávislém výběru (25 dvojic)
je 0: 64 %, 0,5: 32 %, 1: 4 %, variance 0,08 a p95 = 0,5.
**Nejde o zjištěný dopad na reálná data** — jde o důkaz, že
shodný RNG stream není obecně korektní vzorkování součinové
nulové distribuce podmíněné na fixních modelech.

**Pravidlo (Dodatek A.2):** pro nové společné nuly se předem
zapíšou dva různé deterministické podstreamy:
`SeedSequence(42).spawn(2)` pro prostou nulu a
`SeedSequence(43).spawn(2)` pro poziční nulu, odděleně.
Fold k (k = 0, 1) bere k-tý podstream; využije se v `crossfit`
i `crossfit_f120`, pro prostý i poziční kontrast. Párování
realizací podle indexu v `_merge_nulls` pak spojuje nezávislé
tahy součinové nulové distribuce. Otisky podstreamů (první
slovo stavu, pro manifest běhu): prostá nula
[2684470948, 4091952314], poziční nula [3245521287, 1692733417].

**Staré jednotlivé seedy:** 42 (prostá nula) a 43 (poziční nula)
zůstávají výchozí hodnotou pro jednotlivé, nepárované kontrasty
— reprodukční diagnostiky (§3.4 Dodatku A) a jednotlivé
kontrasty hodnocení na 80 foliích (§4 běhu), kde se nic
nepáruje podle indexu. Neslouží k párování foldů.

## 2. Co se nemění

- Prahy V1' (0,02), V1b' (0,02) a V2' (0,01), 19 kalibračních
  folií, 2 000 permutací, 1 000 bootstrapových převzorkování,
  ostatní seedy (§4 Dodatku A) — beze změny.
- Společná nula se nadále staví po jednotlivých replikacích
  váženým průměrem týmiž vahami n_eval (Dodatek A.1 §1);
  mění se pouze nezávislost tahů, ne konstrukce.
  Staré sloučení (průměr kvantilů foldů) zůstává jen jako
  `null_legacy` / `null_star_legacy` pro srovnatelnost.
- Bootstrap se nemění: sloučený bootstrap je jediný čerstvý
  tah nad spojenými páry obou foldů, párování podle indexu
  se ho netýká; jednotlivé bootstrapy foldů se nikde
  nepárují.
- 80 hodnoticích folií se v tomto běhu nepočítá vůbec; jejich
  trojice se ani neověřují (jen celkové a kalibrační počty
  jako kontrola integrity dat, §7/§8 Dodatku A).
- `main_original()` zůstává v souboru pro referenci a nespouští se;
  `main()` je pouze validace na kontrolách.
- Původní verdikt testu kódů úkonů **NEROZHODNUTO** (19.–20. 12. 2026)
  zůstává v platnosti beze změny.
- Validace se spustí výhradně na kontrolách až po kontrole
  tohoto dodatku týmem a po samostatném schválení Standou.

## 3. Historická paralela (bez změny kritérií)

Marino 2023, s. 14–15 (DOI 10.3989/hispania.2023.036), tabulka
ARSI FG 678/21/2: p/pp/ppp s významy představený noviců /
prokurátor řádu / Čína — samostatné hodnoty bez nutného
stupňování. Jde o historickou paralelu k podnětu, nikoli
o přímou grafickou shodu s Voynichem; pro Voynich hledáme
predikční odlišitelnost variant, nikoli doslovný význam.
Kladný kontrast variant proti sloučenému modelu sám nerozliší
gramatiku, složené grafémy, kategoriální kódy a mechaniku;
porovnání s ordinálním modelem zůstává návrhem H4, paralelní
výpočet se nezahajuje. Sonda #15 (komentář 7932646425) je
popisný přepočet již zveřejněných agregátů, nikoli nový běh.

## 4. Soubory a hashe

Skript `test_kody_ukonu_dodatekA.py` byl aktualizován pouze
v bodech §1 tohoto dodatku; ostatní kód je totožný se zamčeným
zněním Dodatku A.1 (commit 8c81a8a3). Hashe SHA-256 (spočítáno
22. 12. 2026 před nahráním do repozitáře):

- `test_kody_ukonu_dodatekA.py`: 8b645f03b3fcde8e98b350e3fde913deec67adca343bd2c6d038c1cd99d22f17

Hash tohoto souboru kritérií je uveden v oznamovacím komentáři
v #18 (soubor nemůže obsahovat vlastní hash).

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.
