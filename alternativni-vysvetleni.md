# Alternativní vysvětlení rozdílů Voynich vs. historická kontrola

**Úsek 5** (navazuje na Dášin úkol z 10. 12. 2026, bod 5)
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — všechny alternativy otestovány, verdikty v §1 a §6.

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§5 je spočítáno z níže uvedených souborů; čísla uvádím s N a baseline.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako operátory ve středověkých systémech zkracování — zakončení slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1, §6 a §7. Nepředpokládám jazyk Voynicha ani více písařů. Žádný výsledek sám o sobě nepřisuzuji jazyku ani zápisu.
- **Rozdíly k vysvětlení (fakt, ze `srovnani-voynich-cgm38.md`):** Voynich MI 0,1315 vs. Cgm 0,0634; poměr k baseline 16,6× vs. 4,05×; held-out Voynich +0,065 (Currier B +0,137) vs. Cgm −0,011; vazba mizí přes konec řádku v obou korpusech (Voynich 1,31× baseline, Cgm 1,12×).

## 1. Hlavní závěr — žádná testovaná alternativa rozdíly nevysvětluje celé

| Alternativa | Verdikt pro Voynicha | Verdikt pro Cgm 38 |
|---|---|---|
| A. Gramatické kolokace frekventovaných slov | **Oslabena** — po odstranění TOP100 na obou stranách zůstává 5,1× baseline; mezi vzácnými slovy absolutní MI 0,116 z 0,132 | **Potvrzena jako hlavní nositel** — po odstranění TOP100/funkčních slov padá poměr na 1,3–2,0× |
| B. Ustálené formulace (bigramy i trigramy) | **Oslabena** — po odstranění bigramů ≥3 a trigramů ≥3 zůstává 13,7× baseline; opakované trigramy prakticky neexistují (150 párů) | **Oslabena** — poměr padá ze 4,05× na 2,6×, ale ne na baseline |
| C. Místní opakování slov (copy efekt) | **Oslabena** — po odstranění opakování v okně ±20 zůstává 12,9× baseline a held-out +0,053 | **Oslabena** — copy-rate je v Cgm vyšší než ve Voynichovi, vazba přitom slabší |
| D. Písařské konvence (sekce/folia/pozice) | **Oslabena** — vazba je ve všech sekcích, všech 48 foliích i na všech pozicích řádku; heterogenita A/B existuje, ale rozdíl nevysvětluje | **Oslabena** — vazba je i v Cgm v celém vzorku, nejsilnější ve středu řádku |
| E1. Naivní kopírování (kopíruj slovo, změň 1 znak) | **Vyloučeno** — 2–13 % reálné síly, záporný held-out, žádný kontrast uvnitř/přes řádek; původní měření reprodukováno | **Vyloučeno** — totéž, poměry 1,0–2,7× vs. reálných 4,05× |
| E2. Znakový bigramový proud (G2) | **Vyloučeno** — 0,99× baseline; vnitroslovní strukturu reprodukuje, vazbu ne | netestováno (model je pro abecedu a–z) |
| E3. Slovní bigram + reset na řádku (G1lr) | **Zůstává otevřený** — reprodukuje všechny čtyři headline hodnoty (MI, poměr, held-out, mizení přes řádek) | **Částečně** — reprodukuje MI, poměr i cross-line, NE záporný held-out |

**Moje interpretace shrnutí:** Po všech filtrech zůstává poměr k baseline u Voynicha 5–14×, zatímco u Cgm jen 1,3–2,6× — tj. rozdíl mezi korpusy přetrvává v poměru zhruba 4–5× i po nejpřísnějším očištění. To znamená: rozdíl není artefakt frekventovaných slov, frází, opakování ani jedné sekce. Současně ale platí, že **slovní bigramový proces s resetem na začátku řádku reprodukuje voynichský otisk celý** — takže k vysvětlení síly, přenositelnosti i vnitrořádkovosti vazby není potřeba žádný exotický mechanismus. Stejný otisk by ovšem měla i syntaxe přirozeného jazyka. Tento test proto nerozlišuje "generování z bigramů" od "jazyka" — jen zužuje prostor mechanismů na ty, které jsou v podstatě bigramové uvnitř řádku (viz §7, co by je rozlišilo).

## 2. Data a metoda

**Voynich (fakt):** `data/ZL3b-n.txt` (primární) + `data/IT2a-n.txt` (replikace). Parsování převzato z `test_karel_rl.py` (stejné čištění, stejné dělení Currier A/B). 102 folií, 33 081 párů uvnitř řádku (ZL3b), 4 961 párů přes konec řádku.

**Cgm 38 (fakt):** extrakce a zarovnání převzaty z `test_srovnani_voynich_cgm38.py` (stejný kód, stejná data). Vzorek 009ra–013ra, 17 folií, 16 108 párů uvnitř řádku, 676 párů přes konec řádku.

**Metrika (pro obě strany stejně):** MI (poslední znak předchozího slova → první znak dalšího slova), naty, plug-in odhad; permutační baseline mícháním následujících začátků uvnitř folia, 200 permutací, seed 42; held-out Δ log-likelihood na pár (alpha 0,1, oběma směry). Páry jen uvnitř řádku, pokud není uvedeno jinak.

**Reprodukce výchozích čísel (fakt):** Skript reprodukuje výchozí MI přesně: Voynich ZL3b 0,1315 (33 081 párů), IT2a 0,1236, Cgm dipl 0,0634 / anno 0,0629. Nové jsou až filtry, stratifikace a simulace v této zprávě.

**Opravy chyb nalezených při práci (fakt, přiznané):**
1. První verze mého parsování brala i 161 řádků rozety (`<fRos>`, kruhový text a štítky), které předchozí testy záměrně vylučují (33 454 místo 33 081 párů). Opraveno přesným převzetím `FOLIO_RE` z `test_karel_rl.py`; po opravě 33 081 párů.
2. V simulacích se u párů přes konec řádku bralo celé slovo místo koncového/počátečního znaku (4 015 × 3 933 kategorií, MI 7,6 — nesmysl). Opraveno.
3. Příznak "řádek začíná odstavec" jsem nejprve počítal i pro `*P0`/`+P0`, které nese většina řádků (3 849 z 5 451); správně je jen `@P0` (224 řádků), jako v `test-dy-qo.md`. Opraveno.
4. U simulací na Cgm se koncovka/začátek braly holým `[-1]`/`[0]`, takže kombinující zkracovací značky vytvářely falešné kategorie a nafukovaly baseline (0,05 místo 0,016). Opraveno přes `cz.last_letter`/`first_letter`.
5. U bigramového modelu s resetem na řádku prázdné reálné řádky (hlavičky folií) posouvaly generovaný proud o jeden token a falešně zachovávaly cross-line vazbu (0,10 místo ~0,02). Opraveno stavbou řádků přímo; po opravě cross-line MI 0,0235 (1,03×).

## 3. A. Přirozená jazyková struktura (gramatické kolokace)

**Testy (fakt):** odstranění TOP50/TOP100 nejčastějších slov na jedné i obou stranách páru; páry jen mezi vzácnými slovy (frekvence ≤ 10 a ≤ 5 v korpusu); stratifikace podle délky předchozího slova; u Cgm navíc odstranění funkčních slov (seznam středohornoněmeckých členů, předložek, zájmen, pomocných sloves — viz skript) a stratifikace prev = funkční vs. obsahové slovo.

**Voynich ZL3b (IT2a v závorce):**

| Filtr | MI | Baseline | Poměr | N |
|---|---|---|---|---|
| Všechny páry | 0,1315 (0,1236) | 0,0079 | 16,6× (17,2×) | 33 081 |
| Bez TOP50 prev | 0,1155 (0,1119) | 0,0108 | 10,7× (11,9×) | 21 617 |
| Bez TOP50 na obou stranách | 0,1005 (0,1016) | 0,0146 | 6,9× (7,8×) | 14 444 |
| Bez TOP100 na obou stranách | 0,1002 (0,0967) | 0,0197 | 5,1× (5,9×) | 10 112 |
| Jen vzácná slova (≤10) na obou stranách | 0,1161 (0,1190) | 0,0411 | 2,8× (3,0×) | 3 389 |
| Jen vzácná slova (≤5) na obou stranách | 0,1170 (0,1242) | 0,0557 | 2,1× (2,5×) | 2 182 |
| Prev v TOP100 | 0,1623 (0,1522) | 0,0087 | 18,8× (17,8×) | 15 141 |
| Prev mimo TOP100 | 0,1170 (0,1105) | 0,0123 | 9,5× (10,6×) | 17 940 |

Podle délky předchozího slova (ZL3b): 1–2 znaky MI 0,2549 (4,3×, N 3 355); 3–4 znaky 0,1328 (7,7×, N 8 968); 5–6 znaků 0,1133 (11,1×, N 14 703); 7+ znaků 0,0860 (4,8×, N 6 055). Vazba je nejsilnější u krátkých slov, ale přítomná u všech délek.

**Cgm 38 dipl (anno stejně):**

| Filtr | MI | Baseline | Poměr | N |
|---|---|---|---|---|
| Všechny páry | 0,0634 (0,0629) | 0,0157 | 4,05× | 16 108 |
| Bez TOP50 na obou stranách | 0,0760 (0,0915) | 0,0483 | 1,58× (1,54×) | 5 263 |
| Bez TOP100 na obou stranách | 0,0943 (0,1167) | 0,0681 | 1,39× (1,32×) | 3 652 |
| Jen vzácná slova (≤10) | 0,1309 (0,1694) | 0,1008 | 1,30× (1,30×) | 2 384 |
| Prev je funkční slovo | 0,1415 (0,1411) | 0,0254 | 5,57× (5,73×) | 6 200 |
| Prev je obsahové slovo | 0,0632 (0,0650) | 0,0253 | 2,49× (2,57×) | 9 908 |
| Bez všech funkčních slov (obě strany) | 0,0828 (0,0863) | 0,0424 | 1,95× (2,01×) | 5 957 |

**Moje interpretace:** V Cgm je vazba z velké části nesena frekventovanými a funkčními slovy — po jejich odstranění zbývá poměr 1,3–2,0×, tedy těsně nad náhodou. Ve Voynichovi po stejném odstranění zbývá 5–9×. Rozdíl mezi korpusy tedy **není** dán tím, že by Voynich měl jen víc frekventovaných kolokací — naopak, jeho vazba je *méně* závislá na frekventované páteři než historická. Pozor na čtení "jen vzácná slova": absolutní MI tam ve Voynichovi téměř neklesá (0,116 vs. 0,132), ale baseline roste na 0,041, protože při N ≈ 3 400 a 25 × 23 kategoriích je plug-in odhad silně vychýlený. Pokles poměru je tedy z velké části artefakt malého N, ne vymizení efektu — rozhodující je, že absolutní MI zůstává. U Cgm je tomu stejně (MI dokonce roste na 0,13), jenže tam je baseline 0,10, takže poměr padá na 1,3×.

**Verdikt A:** Varianta "vazbu nesou frekventované gramatické kolokace" je pro Voynicha **oslabena**, pro Cgm **potvrzena jako hlavní nositel jeho slabší vazby**. Obecná syntax jako taková (bez ohledu na frekvenci) **zůstává otevřená** — Voynich nemá POS anotaci, takže "gramatickou shodu" v obecném smyslu tento test nevylučuje. Co by ji rozlišilo: viz §7.

## 4. B. Ustálené formulace

**Testy (fakt):** odstranění bigramů s frekvencí ≥ 20 (známé), ≥ 10, ≥ 5 a ≥ 3; odstranění párů uvnitř opakovaných trigramů s frekvencí ≥ 5 a ≥ 3; nejpřísnější kombinace bigramy ≥ 5 + trigramy ≥ 3.

**Voynich ZL3b (IT2a v závorce):**

| Filtr | MI | Baseline | Poměr | Odstraněno párů |
|---|---|---|---|---|
| Všechny páry | 0,1315 | 0,0079 | 16,6× | — |
| Bez bigramů ≥ 20 | 0,1243 (0,1186) | 0,0080 | 15,5× | 316 |
| Bez bigramů ≥ 10 | 0,1179 (0,1143) | 0,0080 | 14,7× | 998 |
| Bez bigramů ≥ 5 | 0,1077 (0,1042) | 0,0083 | 12,9× | 2 783 |
| Bez bigramů ≥ 3 | 0,0973 (0,0967) | 0,0081 | 12,1× | 4 877 (14,7 %) |
| Bez trigramů ≥ 5 | 0,1312 (0,1235) | 0,0079 | 16,7× | 20 (10) |
| Bez trigramů ≥ 3 | 0,1281 (0,1216) | 0,0074 | 17,4× | 150 (123) |
| Bez bigramů ≥ 5 a trigramů ≥ 3 | 0,1059 (0,1030) | 0,0077 | 13,7× | 2 820 |

**Cgm 38 dipl (anno stejně):**

| Filtr | MI | Baseline | Poměr | Odstraněno párů |
|---|---|---|---|---|
| Všechny páry | 0,0634 (0,0629) | 0,0157 | 4,05× | — |
| Bez bigramů ≥ 20 | 0,0571 (0,0545) | 0,0165 | 3,46× | 704 |
| Bez bigramů ≥ 10 | 0,0506 (0,0481) | 0,0169 | 3,00× | 1 244 |
| Bez bigramů ≥ 5 | 0,0460 (0,0442) | 0,0182 | 2,52× | 2 184 |
| Bez bigramů ≥ 3 | 0,0454 (0,0439) | 0,0197 | 2,31× | 3 252 (20,2 %) |
| Bez trigramů ≥ 5 | 0,0579 (0,0549) | 0,0159 | 3,64× | 259 |
| Bez trigramů ≥ 3 | 0,0559 (0,0506) | 0,0163 | 3,44× | 675 |
| Bez bigramů ≥ 5 a trigramů ≥ 3 | 0,0461 (0,0444) | 0,0181 | 2,56× | 2 298 |

**Fakt navíc:** Opakovaných trigramů je ve Voynichovi nápadně málo — jen 20 párů leží v trigramu s frekvencí ≥ 5 (v Cgm 259 párů) a 150 párů v trigramu ≥ 3 (v Cgm 675). Delší ustálené obraty tedy ve Voynichovi v datech téměř nejsou, zatímco v Cgm ano.

**Moje interpretace:** Odstranění i nízko-frekventovaných bigramů (≥ 3, tj. 14,7 % všech párů) sníží voynichský poměr jen z 16,6× na 12,1×. Formule tedy nesou část vazby, ale ne její podstatu. V Cgm stejný filtr sníží poměr ze 4,05× na 2,31× — formule tam nesou větší díl. Po nejpřísnějším filtru je rozdíl mezi korpusy pořád 13,7× vs. 2,6×.

**Verdikt B:** **Oslabena** na obou stranách; ve Voynichovi výrazněji. Zůstává otevřená varianta "obraty s frekvencí 1–2, které filtr nechytá" — ale ty jsou pak už nerozlišitelné od obecné bigramové struktury (viz §5, G1). Test, který by je rozlišil: viz §7.

## 5. C. Místní opakování slov (copy efekt)

**Testy (fakt):** copy-rate (podíl tokenů rovných některému z předchozích 20 tokenů v proudu folia, vs. zamíchaný proud); odstranění párů, kde se prev nebo next opakuje v okně ±5 / ±20 tokenů; odstranění párů, kde je next kopií některého z předchozích 5 / 20 tokenů; MI a held-out po odstranění; identické páry prev == next.

| Míra | Voynich ZL3b (IT2a) | Cgm dipl (anno) |
|---|---|---|
| Copy-rate (předchozích 20) | 12,2 % (12,1 %) | 16,8 % (20,1 %) |
| Copy-rate po zamíchání (průměr / max z 20×) | 10,1 % / 10,3 % | 12,4 % / 12,8 % (15,1 % / 15,5 %) |
| MI po odstranění opakování ±5 | 0,1264 (16,0×), N 28 151 | 0,0651 (3,52×), N 13 730 |
| MI po odstranění opakování ±20 | 0,1151 (12,9×), N 20 874 | 0,0673 (2,30×), N 8 560 |
| MI po odstranění next=kopie z předch. 20 | 0,1223 (16,2×), N 28 714 | 0,0629 (3,33×), N 13 396 |
| Held-out po odstranění opakování ±20 | +0,0532 (+0,0476) | −0,0573 (−0,0622) |
| Held-out po odstranění next=kopie z předch. 20 | +0,0574 (+0,0548) | −0,0231 (−0,0222) |
| Identické páry prev == next | 299 (MI beze změny: 0,1317) | 21 (MI beze změny: 0,0640) |

**Moje interpretace:** Opakování slov je v Cgm *silnější* než ve Voynichovi (copy-rate 16,8 % vs. 12,2 %, nadbytek nad zamícháním 4,4 p. b. vs. 2,1 p. b.), a přitom je tam vazba slabší. Copy efekt tedy rozdíl mezi korpusy nevysvětluje — působí spíš opačným směrem. Ve Voynichovi odstranění 37 % párů (opakování ±20) sníží held-out jen z +0,065 na +0,053 a poměr z 16,6× na 12,9×.

**Verdikt C:** **Oslabena** — místní opakování vysvětluje jen malou část voynichské vazby a rozdíl proti Cgm nevysvětluje vůbec (Cgm opakuje víc).

## 6. D. Písařské konvence (heterogenita a pozice)

**Testy (fakt):** MI podle sekce (Voynich) a podle folia (oba korpusy, jen folia s N ≥ 200, resp. ≥ 100); MI podle pozice páru v řádku (prev první slovo, pozice 1–2, střed, next poslední/předposlední slovo, první/druhá polovina řádku, jádro středu řádku); řádky začínající odstavec (@P0) vs. ostatní (jen Voynich).

**Heterogenita — Voynich ZL3b (IT2a v závorce):**

| Sekce | MI | Poměr | N |
|---|---|---|---|
| Herbal | 0,1185 (0,1016) | 6,1× (5,8×) | 9 987 |
| Astronomická | 0,1421 (0,1274) | 3,8× (3,6×) | 2 324 |
| Biologická | 0,1948 (0,1921) | 15,1× (15,4×) | 6 027 |
| Kosmologická | 0,2061 (0,1940) | 4,7× (6,4×) | 1 661 |
| Farmaceutická | 0,1162 (0,1100) | 4,4× (4,5×) | 3 304 |
| Recepty | 0,1811 (0,1746) | 16,4× (17,2×) | 9 778 |
| Currier A / B | 0,1076 / 0,1721 | 7,4× / 22,5× | 13 878 / 19 203 |

Per folio (48 folií s N ≥ 200): poměr k baseline 1,26–5,92×, medián 2,38× — **všechna folia nad baseline**. (Absolutní MI na foliích 0,15–0,83 je nafouknutá malým N; rozhodující je poměr.) Cgm per folio (17 folií): poměr 1,13–1,56×, medián 1,33×.

**Pozice v řádku (ZL3b; IT2a stejný vzorec):**

| Pozice | Voynich MI | Poměr | N | Cgm dipl MI | Poměr | N |
|---|---|---|---|---|---|---|
| Prev je první slovo řádku | 0,1573 | 5,8× | 4 378 | 0,2973 | 1,23× | 693 |
| Prev na pozici 1–2 | 0,1251 | 7,2× | 8 185 | 0,1905 | 1,35× | 1 359 |
| Prev ve středu řádku | 0,1459 | 11,9× | 16 782 | 0,0675 | 3,64× | 13 442 |
| Next je poslední slovo řádku | 0,1491 | 4,9× | 4 378 | 0,2902 | 1,10× | 693 |
| První polovina řádku | 0,1368 | 11,9× | 17 684 | 0,0767 | 2,61× | 8 235 |
| Druhá polovina řádku | 0,1372 | 10,8× | 15 397 | 0,0779 | 2,54× | 7 873 |
| Jádro středu (prev není první, next není poslední) | 0,1352 | 14,5× | 24 512 | 0,0663 | 3,90× | 14 725 |
| Řádek začíná odstavec (@P0) | 0,1194 | 2,34× | 1 781 | — | — | — |
| Řádek nezačíná odstavec | 0,1351 | 16,0× | 31 300 | — | — | — |

**Moje interpretace:** Vazba není jevem jedné sekce, jednoho folia ani jedné pozice — je všude, nejsilnější ve středu řádku. Rozdíl mezi sekcemi a mezi Currier A/B existuje (B je ~3× silnější v poměru k baseline než A), ale žádná sekce vazbu nemá "nulovou", takže heterogenita rozdíl proti Cgm nevysvětluje. U řádků začínajících odstavec je absolutní MI téměř stejná jako jinde (0,119 vs. 0,135); nízký poměr 2,34× je dán malým N (baseline 0,051 vs. 0,0084), ne slabší vazbou. V Cgm je vazba naopak vázaná na střed řádku — na okrajích (N = 693) je poměr jen 1,1–1,4×, což je při té baseline v podstatě náhoda.

**Verdikt D:** **Oslabena** jako vysvětlení rozdílu. Zůstává otevřené, *proč* je vazba v Currier B silnější než v A a v Biologické/Receptách silnější než v Herbalu — zda obsahem, nebo písařem, z těchto dat nerozlišíme (a více písařů nepředpokládáme). Test: viz §7.

## 7. E. Mechanické vytváření textu (simulace)

**Metoda (fakt):** Vlastní simulace kopírování: každé nové slovo s pravděpodobností `copy_prob` zkopíruje náhodné slovo z předchozích `window` tokenů a změní 1 znak (substituce / substituce–delece–inzerce / beze změny), jinak se vzorkuje z unigramové distribuce. Generuje se po foliích se stejnou strukturou délek řádků jako reálný korpus. Měřeno: MI všech koncovek → začátek, MI jen r/l, held-out ΔLL, MI přes konec řádku — vše stejnou metrikou jako na reálných datech. Dále modely G1 (slovní bigram, z `test-karel-rl.md` E1) a G2 (znakový bigram nad proudem znaků včetně mezer), G1 i ve variantě s restartem řetězce na začátku každého řádku.

### E1. Reprodukce naivní simulace z `test-karel-rl.md`

Původní čísla (r/l MI, 10 seedů, okno 20, 1 znaková substituce): copy_prob 0,3 → 0,0015; 0,5 → 0,0018; 0,8 → 0,0038. **Moje reprodukce stejným algoritmem** (rychlejší vzorkování, jiný proud náhodných čísel): 0,3 → **0,0019** (min 0,0010, max 0,0023); 0,5 → **0,0018** (0,0008–0,0023); 0,8 → **0,0036** (0,0024–0,0053). **Reprodukováno** — stejný řád, stejné pořadí podle copy_prob. All-endings MI v téže simulaci: 0,0078 / 0,0081 / 0,0109, tj. **6–8 % reálných 0,1315**.

### E2. Rozšířené kopírovací varianty (ZL3b celý korpus, 3 seedy)

| Varianta (okno / p / mutace) | MI | Poměr | Held-out | MI přes řádek / poměr |
|---|---|---|---|---|
| Reálný Voynich | 0,1315 | 16,6× | +0,065 | 0,0369 / 1,31× |
| w20 / 0,50 / sub | 0,0066 | 1,05× | −0,0156 | 0,0336 / 1,01× |
| w20 / 0,80 / sub | 0,0091 | 1,41× | −0,0169 | 0,0373 / 1,09× |
| w5 / 0,80 / sub | 0,0165 | 2,55× | −0,0171 | 0,0448 / 1,33× |
| w50 / 0,80 / sub | 0,0088 | 1,23× | −0,0184 | 0,0352 / 0,99× |
| w20 / 0,80 / exact (bez mutace) | 0,0148 | 2,06× | −0,0224 | 0,0332 / 1,31× |
| w20 / 0,80 / sub-del-ins | 0,0141 | 1,87× | −0,0180 | 0,0437 / 1,21× |
| w20 / 0,95 / sub | 0,0322 | 1,67× | −0,0285 | 0,0585 / 1,31× |

Nejlepší varianta (úzké okno 5, p = 0,8) dosahuje 2,55× baseline, tj. **12,5 % reálné MI**; varianta s p = 0,95 má vyšší absolutní MI (0,0322), ale poměr jen 1,67×, protože kopírování zároveň nafukuje baseline. **Všechny varianty mají záporný held-out** (−0,016 až −0,029) proti reálným +0,065 — pravidlo naučené na simulovaných foliích se na nová folia nepřenáší, naopak škodí. A žádná varianta nevytváří kontrast uvnitř řádku vs. přes jeho konec: cross-line MI je v simulacích stejného řádu jako within-line (na rozdíl od reálných dat 16,6× vs. 1,31×).

**Cgm 38 dipl (stejné varianty):** MI 0,018–0,054, poměry 1,04–2,74× (nejlepší exact-copy 2,74×) vs. reálných 0,0634 / 4,05×; held-out −0,036 až −0,064 vs. reálných −0,011. Naivní reprodukce na Cgm: all-endings MI 0,016–0,020 (25–30 % reálné absolutní MI, ale poměr k baseline ~1×). Kopírování tedy nevysvětluje ani historickou vazbu — a pozor: absolutní MI simulací na Cgm (0,05) se blíží reálné (0,063), zatímco poměr k baseline je 2–4× nižší. To je další doklad, že samotná absolutní MI klame a rozhodující je poměr k baseline a held-out.

### E3. Modely G1 (slovní bigram) a G2 (znakový bigram) — experiment E1 z `test-karel-rl.md`

| Model | MI end→start | Poměr | Held-out | MI přes řádek / poměr |
|---|---|---|---|---|
| Reálný Voynich | 0,1315 | 16,6× | +0,065 | 0,0369 / 1,31× |
| G1 slovní bigram (spojitý proud) | 0,114 | 22,1× | +0,097 | 0,132 / 5,44× |
| **G1 + reset na začátku řádku** | **0,1091** | **21,6×** | **+0,0944** | **0,0235 / 1,03×** |
| G2 znakový bigram | 0,0051 | 0,99× | −0,0119 | 0,0239 / 0,97× |
| Reálný Cgm dipl | 0,0634 | 4,05× | −0,011 | 0,2527 / 1,12× |
| G1 na Cgm | 0,0680 | 4,37× | +0,0266 | 0,283 / 1,14× |
| G1 + reset na Cgm | 0,0664 | 4,25× | +0,0220 | 0,2477 / 1,02× |

**Fakt (E1, doplněno):** G2 reprodukuje vnitroslovní znakovou bigramovou MI téměř přesně (1,148 vs. 1,145 reálně), ale rozdělení délek slov selhává: G2 je ploché s vrcholem na 3 znacích a ocasem do 52 znaků, zatímco reálné má vrchol na 5 znacích (24,6 %) a maximum 14. G1 vzorkuje reálná slova, takže délky i vnitroslovní strukturu má z konstrukce správně.

**Moje interpretace:** Spojitý slovní bigram (G1) reprodukuje sílu i přenositelnost vazby, ale **předpovídá její pokračování přes konec řádku** (5,44×), které reálný text nemá. Teprve bigramový model **s resetem na začátku řádku** reprodukuje všechny čtyři headline hodnoty najednou: MI 0,109 (83 % reálné), poměr 21,6×, held-out +0,094 a cross-line 1,03×. To je nejsilnější jednotlivý výsledek tohoto úseku: voynichský otisk je celý slučitelný s procesem, který je v podstatě bigramový uvnitř řádku a na konci řádku se restartuje. U Cgm reprodukuje G1 s resetem MI, poměr i cross-line, ale **ne** záporný held-out (+0,022 vs. −0,011) — stacionární model se přenáší, reálný Cgm ne, protože se jeho podmíněné rozdělení mezi polovinami vzorku mění (prolog vs. kniha I). Rozdíl v held-out mezi korpusy tedy nevysvětluje žádný stacionární model; vysvětluje ho až nestacionarita obsahu Cgm.

**Verdikt E:**
- Naivní kopírování: **vyloučeno** (reprodukováno původní měření).
- Kopírování ve všech testovaných variantách: **oslabeno** — žádná nedosahuje ani 25 % reálné síly v poměru k baseline ani kladného held-out. Zůstává otevřená varianta "kopírování podmíněné na předchozím slově" — ta je ale už totožná s bigramovým modelem (G1).
- Znakový bigram (G2): **vyloučen** jako vysvětlení vazby end→start. E1: G2 projde jen kritériem (b) (vnitroslovní MI), selže v (a) i (c).
- Slovní bigram + reset na řádku (G1lr): **zůstává otevřený** jako dostačující mechanismus pro Voynicha i pro Cgm (s výhradou held-out u Cgm). To **nedokazuje**, že text tak vznikl — stejný otisk by měla syntaxe přirozeného jazyka. Co by "generování z bigramů" od "jazyka" rozlišilo: viz §8.

## 8. Co by zbývající otevřené alternativy rozlišilo

1. **Obecná syntax (A) vs. generování z bigramů (E3):** (a) Test na delších závislostech: bigramový model předpovídá, že vazba koncovka → začátek o dvě slova dál (lag 2) je ~0; syntax s delšími závislostmi ji může mít nenulovou. V `test-karel-rl.md` je lag-2 MI 0,0056 (proti 0,0866 na lag 1) — slabá, ale nenulová; bylo by třeba ji změřit stejnou metrikou i s baseline a na Cgm. (b) Sémantická koherence: bigramový generátor produkuje text bez významu; test, zda voynichský text má strukturu na úrovni delších celků (např. opakující se odstavcové vzorce, které bigram nevysvětlí), je otevřený. (c) Srovnání s dalším historickým rukopisem stejným protokolem — jeden Cgm nestačí k tomu, aby se "běžná úroveň" stanovila.
2. **Formule s frekvencí 1–2 (B):** Měření MI jen na párech, jejichž bigram se v celém korpusu vyskytuje právě jednou (hapaxové bigramy). Pokud vazba přežije i tam, formule s nízkou frekvencí ji nevysvětlují. (Pozor: N bude malé a baseline vysoká — je třeba uvádět absolutní MI i poměr.)
3. **Písař / obsah (D):** Srovnání stejné sekce napříč Currier A/B (např. Herbal v A vs. Herbal v B) — oddělí efekt sekce od efektu skupiny. A srovnání s druhým historickým rukopisem, aby se ukázalo, zda je Cgm výjimečný, nebo typický.
4. **Kopírování podmíněné na předchozím slově (E):** Simulace, která kopíruje slovo, jež v reálném textu následovalo po slově s danou koncovkou — to je ale už G1; rozlišení od G1 není možné bez dodatečného předpokladu (např. že kopírování probíhá jen v okně ±20, což G1 nedělá — test: MI v G1 po odstranění opakování ±20 vs. v reálných datech).
5. **Held-out u Cgm (E3):** Rozdělení Cgm na menší bloky (po 4–5 foliích) a held-out mezi sousedními bloky — ukáže, zda je záporný held-out dán jedním zlomem (prolog → kniha I), nebo postupným driftem. A stejný test na Voynichovi po sekcích.

## 9. Omezení (upřímně)

- **Jeden historický rukopis, jeden jazyk** (střední horní němčina), a jen vzorek 009ra–013ra (17 folií). Srovnání s jedinou kontrolou nemůže stanovit "běžnou úroveň" historických textů.
- **MI má při malém N silný plug-in bias.** U stratifikací s N v tisících (vzácná slova, jednotlivá folia, okraje řádku, @P0 řádky) je absolutní MI nespolehlivá; uvádím proto vždy i baseline a poměr, a u malých N čtu primárně absolutní MI proti baseline, ne poměr samotný.
- **Voynich nemá POS anotaci.** Test A proto testuje jen "frekventované gramatické kolokace", ne syntax obecně.
- **Simulace jsou modely, ne důkaz mechanismu.** G1lr ukazuje, že bigramový proces s resetem *stačí* k reprodukci otisku; neukazuje, že text tak vznikl. Naopak kopírovací simulace vyvracejí jen testované varianty kopírování, ne "opisování" obecně.
- **Currier A/B** je pracovní dělení z literatury, ne fakt z rukopisu; sekce jsou rovněž převzaté.
- **G2 na Cgm netestován** (model je stavěný na abecedě a–z; diplomatické tokeny Cgm obsahují značky, které by bylo třeba nejprve normalizovat).

## 10. Soubory

- Zpráva: `~/workspace/voynich/alternativni-vysvetleni.md` (tento soubor)
- Skript: `~/workspace/voynich/test_alternativni_vysvetleni.py` (reprodukovatelný; seed 42, 200 permutací, alpha 0,1)
- Výsledky: `~/workspace/voynich/alternativni_vysvetleni.json`
- Východisko: `srovnani-voynich-cgm38.md`, `test-zkratky-historicke.md`, `test-karel-rl.md`, `test-dy-qo.md`
- Data: `data/ZL3b-n.txt`, `data/IT2a-n.txt`, `data-historicke/F001_dipl_raw.txt`, `F001_anno_raw.txt`
