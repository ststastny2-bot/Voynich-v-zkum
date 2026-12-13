# Lag-2 test — rodina koncovek y: nesou -ey/-hy víc než -dy?

**Datum:** 13. 12. 2026 · **Zadání:** Dáša, issue
[#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7)
(13. 12. 2026); zadání od Dáši platí jako schválené Stanislavem
(13. 12. 2026).
**Kritéria (předem):** `test-rodina-y-kriteria.md` ·
**Skript:** `test_rodina_y.py` · **Výsledky:** `rodina_y.json` ·
Seed 42.
**Související:** `test-lag2-koncovky.md` (verdikt NEROZHODNUTO),
`test-lag2-v2.md`.

## Verdikt: NEROZHODNUTO

Přímý rozdíl mezi koncovkami je ve velikosti v obou přepisech
kladný a přežije všechny předem stanovené kontroly robustnosti —
ale **v ZL3b těsně neprojde permutační p-hodnotou** (podmínka (b)
vyžaduje p_perm < 0,01 v obou přepisech):

| Kontrast | D ZL3b | p_perm ZL3b | D IT2a | p_perm IT2a |
|---|---|---|---|---|
| ey − dy | **+0,0049** | 0,0115 ✗ | **+0,0074** | 0,0020 ✓ |
| hy − dy | **+0,0044** | 0,0833 ✗ | **+0,0075** | 0,0067 ✓ |

Podmínky (a) D > 0,004, (c) nad maximem G1lr, (d) D_sharedM > 0,002,
(e) D_shoda > 0,002 a (f) D_top10removed > 0,002 platí pro oba
kontrasty v obou přepisech. Selhává jen podmínka (b) — a jen
v ZL3b. Prahy se zpětně nemění: verdikt je NEROZHODNUTO, ne
„rozdíl", i když je to těsné. U ey−dy je p v ZL3b 0,0115 proti
prahu 0,01 (po směrech 0,008 a 0,015 — jeden směr práh splní,
druhý ne); u hy−dy je p v ZL3b 0,0833, tedy jasně nad prahem.

## Otázka

V testu koncovek (12. 12. 2026) byla uvnitř y-rodiny ostrá
heterogenita, shodná ve znaménku v obou přepisech: -ey a -hy
nesly lag-2 reziduum, -dy ne, -ky/-ty dokonce záporně. Předchozí
test ale rozdíl **přímo netestoval** — jen rozdíl významnosti
(ey významná, dy ne), což není důkaz rozdílu. Tento test počítá
přímý kontrast D(A, B) = E_A − E_B na téže permutační sadě
a páruje prostřední slova, pozici, sekci, četnost a rodinu
předchozího tokenu.

## Metoda (stručně; plně v kritériích)

- Trojice tří po sobě jdoucích slov uvnitř téhož řádku;
  X2 = poslední dva znaky slova *i*, M = přesné prostřední slovo,
  Y = první znak slova *i+2*. Brána M ≥ 20 v tréninku.
- Tilt model (primární): P(Y | M, X2) ∝ P0(Y | M) · t(X2, Y)^γ,
  γ voleno jen na tréninku vnitřním splitem (folio mod 8);
  ve všech bězích vyšlo γ = 0,25. M0: P(Y | M), add-alpha 0,1.
- Primární split: folio mod 4, oba směry. Sekundární kontrola:
  paritní split (popisně). Buněčný model se nepočítá (předem
  v kritériích — pro tuto otázku prakticky necitlivý).
- Primární metrika E_x = přebytek ΔLL na testovacích trojicích
  s X2 = x nad permutační nulou (2 000 permutací X2 uvnitř
  vrstev stejného M v testu, seed 42). Jedna permutační sada
  na směr slouží všem koncovkám zároveň.
- D(A, B) = E_A − E_B na téže sadě. D_perm je centrován:
  pro permutaci k je E_x^(k) permutovaný přebytek (průměrná
  ΔLL pro koncovku x v permutaci k minus průměr přes všechny
  permutace) a D_perm[k] = E_A^(k) − E_B^(k);
  p_perm = podíl permutací s D_perm ≥ pozorované D. (Surové
  necentrované průměry by porovnávaly nesouměřitelné veličiny;
  tato interpretace je zapsána ve skriptu.)
- 95% interval D: průměr ± 1,96 × SE, blokový bootstrap po
  foliích (1 000 převzorkování, seed 42).
- G1lr kontrola: 5 simulací slovního bigramového generátoru
  s resetem na začátku řádku (ZL3b, seedy 0–4), stejná procedura.
- **Dosud nevyužitá testovací folia neexistují** — všechna folia
  byla testovací už ve v1, v2 i v testu koncovek. Test je proto
  nezávislý v otázce (nový řez dat), ne v datech; případné
  potvrzení je metodické, ne datové.

## Data

| Přepis | Trojic celkem | Folií | Trénink / test (směr 1) | Trénink / test (směr 2) |
|---|---|---|---|---|
| ZL3b | 28 703 | 102 | 13 596 / 7 513 | 15 107 / 7 119 |
| IT2a | 28 177 | 102 | 13 312 / 7 090 | 14 865 / 6 764 |

Brána M ≥ 20 ponechává ~62 % trojic jako způsobilé.
Shoda trojic mezi přepisy: 16 710 z 27 566 společných lokusů
(60,6 %) — stejně jako v testu koncovek.

## Replikace: E_x podle koncovky (průměr přes oba směry mod-4)

| Koncovka | n (ZL3b / IT2a) | E_x ZL3b | E_x IT2a | p_perm |
|---|---|---|---|---|
| dy | 2 534 / 2 486 | +0,0013 | −0,0001 | 0,148 / 0,515 |
| ey | 1 611 / 1 541 | +0,0062 | +0,0073 | 0,000 / 0,000 |
| hy | 729 / 729 | +0,0057 | +0,0075 | 0,024 / 0,004 |
| ky | 252 / 242 | −0,0095 | −0,0037 | — (n < 300) |
| ty | 154 / 151 | −0,0114 | −0,0070 | — (n < 300) |

Hodnoty souhlasí s testem koncovek na třetí desetinné místo
(dy 0,0014/−0,0001; ey 0,0062/0,0073; hy 0,0057/0,0075 tam).
Celkový přebytek tilt modelu (úroveň 2): ZL3b 0,0026/0,0027,
IT2a 0,0034/0,0033 po směrech. Rozdíl ey−dy (0,0049/0,0074)
je větší než celé celkové reziduum — protože -dy je ředí
a -ky/-ty jsou záporné.

## Primární kontrasty: podmínky verdiktu

Hlavní číslo = průměr D přes oba směry mod-4 splitu.

### D(ey, dy)

| Podmínka | ZL3b | IT2a |
|---|---|---|
| (a) D > 0,004 | 0,0049 ✓ | 0,0074 ✓ |
| (b) p_perm < 0,01 (průměr přes směry) a D > 0 ve všech 4 buňkách | p 0,0115 ✗ (směry 0,008 / 0,015); D > 0 ve všech 4 buňkách ✓ (0,0052; 0,0045; 0,0082; 0,0065) | p 0,0020 ✓ (0,0005 / 0,0035) |
| (c) D nad maximem G1lr (0,0000) | ✓ | ✓ |
| (d) D_sharedM > 0,002 | 0,0046 ✓ (n_A 1 129, n_B 1 857) | 0,0055 ✓ (1 125 / 1 878) |
| (e) D_shoda > 0,002 | 0,0060 ✓ (n_A 985, n_B 1 722) | 0,0078 ✓ (974 / 1 721) |
| (f) D_top10removed > 0,002 | 0,0047 ✓ | 0,0076 ✓ |

95% interval D: ZL3b [0,0000; 0,0097], IT2a [0,0026; 0,0120].

### D(hy, dy)

| Podmínka | ZL3b | IT2a |
|---|---|---|
| (a) D > 0,004 | 0,0044 ✓ | 0,0075 ✓ |
| (b) p_perm < 0,01 a D > 0 ve všech 4 buňkách | p 0,0833 ✗ (směry 0,051 / 0,116); D > 0 ve všech 4 buňkách ✓ (0,0053; 0,0035; 0,0074; 0,0075) | p 0,0067 ✓ (0,0035 / 0,010) |
| (c) D nad maximem G1lr (0,0000) | ✓ | ✓ |
| (d) D_sharedM > 0,002 | 0,0063 ✓ (n_A 301, n_B 973) | 0,0049 ✓ (307 / 1 085) |
| (e) D_shoda > 0,002 | 0,0055 ✓ (457 / 1 722) | 0,0083 ✓ (460 / 1 721) |
| (f) D_top10removed > 0,002 | 0,0042 ✓ | 0,0070 ✓ |

95% interval D: ZL3b [−0,0006; 0,0093], IT2a [0,0025; 0,0125].

Pro „STEJNÉ CHOVÁNÍ" by muselo platit |D| < 0,0015,
p_perm > 0,05 a |D_sharedM| < 0,0015 v obou přepisech —
neplatí ani jedna z podmínek pro žádný kontrast. Verdikt
proto není „stejné", ale NEROZHODNUTO: rozdíl je ve velikosti
přítomen a robustní, ale permutační významnost v ZL3b
předem stanovený práh nesplní.

## Sekundární kontrasty (popisně; ky/ty mají n < 300)

Průměr D přes oba směry mod-4; p_perm = průměr přes směry.

| Kontrast | D ZL3b | p ZL3b | D IT2a | p IT2a | G1lr max |
|---|---|---|---|---|---|
| ey − ky | +0,0156 | 0,0018 | +0,0110 | 0,0363 | 0,0068 |
| ey − ty | +0,0175 | 0,0025 | +0,0142 | 0,0227 | 0,0000 |
| hy − ky | +0,0151 | 0,0037 | +0,0111 | 0,0548 | 0,0036 |
| hy − ty | +0,0171 | 0,0067 | +0,0143 | 0,0325 | 0,0000 |
| ey − hy | +0,0005 | 0,44 | −0,0002 | 0,51 | 0,0045 |

-ey a -hy se mezi sebou neliší (D ≈ 0 v obou přepisech,
p ≈ 0,5) — obě jsou kladné proti -dy a záporným -ky/-ty.
Pozor: G1lr dokáže vyrobit rozdíl ey−ky až 0,0068
(simulace 4; ostatní 0,0000–0,0044), tedy část rozdílu
proti -ky je slučitelná s bigramovým generováním;
pozorované D (0,0110–0,0156) ale leží nad maximem G1lr.

## Řezy: je rozdíl dán koncovkou, nebo něčím jiným?

Průměr D přes oba směry; p_perm = průměr přes směry.

### 1. Sdílená prostřední slova

Rozdíl přežije párování na prostředních slovech, která se
v tréninku vyskytují aspoň 5× s každou z obou koncovek
(podmínka (d) výše): ey−dy 0,0046/0,0055, hy−dy 0,0063/0,0049.
Není tedy dán jen tím, že by -ey/-hy stály po jiných
prostředních slovech než -dy.

### 2. Znaménková shoda po M (společná podpora)

Pro M s aspoň 3 testovacími trojicemi v každé skupině:
podíl M, kde je průměrná ΔLL pro A větší než pro B.

| Kontrast | ZL3b (směr 1 / 2) | IT2a (směr 1 / 2) |
|---|---|---|
| ey > dy | 67,6 % (48/71, p 0,002) / 68,5 % (50/73, p 0,001) | 76,1 % (51/67, p 0,000) / 61,5 % (40/65, p 0,041) |
| hy > dy | 54,2 % (26/48, p 0,33) / 50,0 % (24/48, p 0,56) | 59,2 % (29/49, p 0,13) / 59,1 % (26/44, p 0,15) |

**Asymetrie:** výhoda -ey nad -dy je rozprostřená přes
prostřední slova (dvě třetiny až tři čtvrtiny M, významně
nad 50 % ve všech 4 buňkách). U -hy nad -dy žádná taková
shoda není — podíl je kolem 50–59 % a v žádné buňce není
významný. To je první známka, že -ey a -hy se chovají různě,
i když jejich průměrné E je podobné.

### 3. Pozice v řádku

| Kontrast | První polovina (ZL3b / IT2a) | Druhá polovina (ZL3b / IT2a) |
|---|---|---|
| ey − dy | 0,0052 / 0,0077 | 0,0042 / 0,0066 |
| hy − dy | 0,0013 / 0,0044 | 0,0109 / 0,0145 |

-ey−dy je v obou polovinách podobné. hy−dy je naopak
soustředěné do druhé poloviny řádku (ZL3b p 0,035,
IT2a p 0,003; v první polovině ZL3b p 0,40).

### 4. Currier A/B a sekce

| Kontrast | Jen Currier B (ZL3b / IT2a) | Mimo největší sekci (ZL3b / IT2a) |
|---|---|---|
| ey − dy | 0,0077 / 0,0096 (p 0,0005 / 0,0005) | 0,0037 / 0,0070 |
| hy − dy | −0,0004 / 0,0018 (p 0,53 / 0,31) | 0,0012 / 0,0052 |

**Pozoruhodné:** celkové lag-2 reziduum je z v2 jevem
Currier B — ale rozdíl hy−dy v B **zmizí úplně**
(v obou přepisech), zatímco ey−dy je v B nejsilnější.
Výhoda -hy nad -dy tedy nepochází z Currier B, nýbrž
z Currier A (a z druhé poloviny řádků). Rozdíl není tažen
jedinou sekcí: mimo největší sekci (Herbal, resp. Recepty
podle směru) zůstává D kladné, u hy−dy v ZL3b ale slabé
(0,0012, p 0,41).

### 5. Četnost prostředního slova (tercily podle četnosti M v tréninku)

| Kontrast | Tercil 1 — vzácná M (ZL3b / IT2a) | Tercil 2 | Tercil 3 — častá M |
|---|---|---|---|
| ey − dy | 0,0042 / 0,0083 | 0,0057 / 0,0080 | 0,0046 / 0,0055 |
| hy − dy | 0,0001 / 0,0050 | 0,0066 / 0,0100 | 0,0082 / 0,0084 |

ey−dy je ve všech tercilech podobné — není jevem častých
slov. hy−dy roste s četností M a ve vzácných M v ZL3b
mizí (0,0001).

### 6. Rodina předchozího tokenu

| Kontrast | Předchozí token končí na y (ZL3b / IT2a) | Jinak | Začátek řádku (bez i−1) |
|---|---|---|---|
| ey − dy | 0,0059 / 0,0084 | 0,0042 / 0,0066 | 0,0040 / 0,0067 |
| hy − dy | 0,0042 / 0,0093 | 0,0044 / 0,0057 | 0,0047 / 0,0088 |

Rozdíl nezávisí na tom, zda předchozí token končí na y —
v obou skupinách i na začátku řádku je D kladné a podobné.
(n na začátku řádku: ey 201/184, hy 88/75, dy 253/259.)

### 7. Robustnost vůči formulím

- Po odstranění TOP10 buněk (M, X2, Y) s danou koncovkou:
  ey−dy 0,0047/0,0076, hy−dy 0,0042/0,0070 — přežije
  (podmínka (f)).
- Po odstranění trojic, jejichž M patří mezi 20 nejčastějších
  prostředních slov: **ey−dy přežije (0,0054/0,0097),
  hy−dy v ZL3b zmizí (0,0003, p 0,47)**, v IT2a přežije
  (0,0044, p 0,19). V ZL3b je tedy rozdíl hy−dy nesen
  20 nejčastějšími prostředními slovy, ne koncovkou samou.

### 8. Nejisté mezery / shoda přepisů

Na podmnožině trojic totožných v ZL3b i IT2a
(16 710 z 27 566 společných lokusů, 60,6 %):
ey−dy 0,0060/0,0078, hy−dy 0,0055/0,0083 — rozdíl
přežije (podmínka (e)). Není tedy artefaktem jedné
transkripce; transkripční artefakt jako takový tím
vyloučen není (shoda je jen 60,6 %).

## Paritní split (sekundární kontrola)

| Kontrast | D ZL3b | p ZL3b | D IT2a | p IT2a |
|---|---|---|---|---|
| ey − dy | 0,0041 | 0,049 | 0,0049 | 0,0115 |
| hy − dy | 0,0037 | 0,116 | 0,0042 | 0,099 |

Stejný obraz jako v mod-4, o něco slabší; p-hodnoty
v paritě jsou horší než v mod-4 (u ey−dy v IT2a 0,0115
proti 0,0020 v mod-4).

## G1lr kontrola

Maximum průměrného D přes 5 simulací:

| Kontrast | G1lr max | Pozorované D (ZL3b / IT2a) |
|---|---|---|
| ey − dy | 0,0000 | 0,0049 / 0,0074 |
| hy − dy | 0,0000 | 0,0044 / 0,0075 |
| ey − ky | 0,0068 | 0,0156 / 0,0110 |
| ey − hy | 0,0045 | 0,0005 / −0,0002 |

Homogenní slovně-bigramový generátor s resetem na začátku
řádku rozdíl ey/hy proti dy **nevyrábí vůbec** (všechny
simulace ≤ 0,0000). Pozorované primární D leží vysoko nad
kontrolní mezí. (U ey−ky jedna simulace dosáhne 0,0068 —
část rozdílu proti -ky je s bigramovým generováním slučitelná.)

## Co výsledek znamená a co ne

- **-ey proti -dy:** rozdíl je ve velikosti stabilní
  (0,0049/0,0074), kladný ve všech 4 buňkách, ve všech
  řezech, na sdílených M i na shodných trojicích, nad G1lr
  a nezávislý na četnosti M i na rodině předchozího tokenu.
  Jediné, co brání verdiktu „ROZDÍL", je p_perm v ZL3b
  0,0115 proti předem stanovenému prahu 0,01. To je
  **těsné NEROZHODNUTO**, ne důkaz, že rozdíl neexistuje —
  a práh se zpětně nemění.
- **-hy proti -dy:** rozdíl je ve velikosti podobný
  (0,0044/0,0075), ale křehčí: p_perm v ZL3b 0,0833,
  v Currier B mizí, ve druhé polovině řádků a u častých
  M je nejsilnější a v ZL3b ho nesou 20 nejčastějších
  prostředních slov. „Rodina y" není homogenní: -ey se
  chová jako efekt daný koncovkou, -hy jako efekt daný
  kontextem (pozice, četnost, Currier A).
- **-ey proti -hy:** žádný rozdíl (D ≈ 0, p ≈ 0,5).
  Obě koncovky jsou kladné proti -dy a záporným -ky/-ty.
- **Co to nerozlišuje:** ani „ROZDÍL" by nerozlišil
  operátor od jazyka, formulí ani heterogenního generátoru.
  Zda je rozdíl slučitelný s heterogenním bigramovým
  generováním, testuje Karel v issue #8 — tento test sám
  to nerozhoduje.

## Omezení

- Žádná folia nejsou dosud nevyužitá jako testovací;
  potvrzení je metodické, ne datové.
- Brána M ≥ 20 zužuje test na častá prostřední slova
  (~62 % trojic).
- ky/ty mají n < 300; jejich D je popisné, verdikt se
  o ně neopírá. Řezy 3–6 jsou popisné, verdikt nestanovují
  (kromě podmínek (d)–(f)).
- Shoda trojic mezi přepisy je jen 60,6 % — transkripční
  artefakt nelze rozhodujícím testem vyloučit; řez 8 ho
  jen zmenšuje.
- Heterogenní bigramový generátor se testuje souběžně
  v #8; tento test sám nerozhoduje, zda je rozdíl
  slučitelný s bigramovým generováním.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- Znak m a hranice řádku/odstavce se řeší samostatně
  v #9; tento test m jako koncovku netestuje.
- Mnohonásobné testování (2 primární kontrasty × 2 přepisy):
  místo formální korekce se vyžaduje shoda v obou přepisech
  a v obou směrech; p-hodnoty se uvádějí nekorigované
  (stanoveno předem v kritériích).
- Interpretace D_perm je centrována (permutovaný přebytek
  minus jeho průměr přes permutace) — viz hlavička skriptu.
  Surové necentrované průměry by porovnávaly nesouměřitelné
  veličiny.

## Soubory

- Kritéria: `test-rodina-y-kriteria.md`
- Skript: `test_rodina_y.py` (seed 42)
- Výsledky: `rodina_y.json`
- Tato zpráva: `test-rodina-y.md`

## Doporučení do další práce (návrh, ne zadání)

- Rozdíl ey−dy je na hraně prahu p < 0,01 v ZL3b: citlivější
  metoda (např. model bez backoffu na marginální rozdělení
  u neviděných slov, jako navrženo v testu #6) by mohla
  rozhodnout, zda jde o skutečný rozdíl, nebo o šum.
- -hy si zaslouží vlastní rozbor: proč její výhoda nad -dy
  mizí v Currier B a ve vzácných M a proč je soustředěná
  do druhé poloviny řádků.
- Srovnání s heterogenním generátorem (#8) je pro interpretaci
  klíčové: G1lr rozdíl nevyrábí, ale heterogenní generátor
  s různými bigramovými tabulkami podle koncovky by ho
  vyrobit mohl.
