# Dodatek kritérií — oprava a reprodukovatelný přepočet testu #7

**Datum stanovení:** 13. 12. 2026, před spuštěním jakéhokoli
nového výpočtu v `test_rodina_y_prepocet.py`.
**Zadání:** Dáša, issue
[#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7),
komentář 7675778193 (13. 12. 2026, 16:17 CET); Standa schválil
pokračování po kontrole výsledku #7. Zadání od Dáši platí jako
schválené Stanislavem (13. 12. 2026).
**Původní kritéria:** `test-rodina-y-kriteria.md` (13. 12. 2026).
**Původní zpráva:** `test-rodina-y.md` — její výsledky se
**nemění ani nepřepisují**; zpráva se pouze označí jako
**čekající na ověření**, dokud přepočet nedoběhne.
**Skript:** `test_rodina_y_prepocet.py` · **Výsledky:**
`rodina_y_prepocet.json` · **Zpráva:**
`test-rodina-y-prepocet.md` · **Jednotkové testy parseru:**
`test_parser_oprava.py` · Seed 42.
**Související:** `test-lag2-v2.md`, `test-lag2-koncovky.md`,
issue [#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8)
(Karel — heterogenní generátor), issue
[#9](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/9)
(Dáša — znak m a hranice).

## Audit uloženého commitu 7bac81e (proveden před tímto dodatkem)

Audit potvrzuje nález Dáši i Karla (komentář 7676380348 v #8):

1. `test_rodina_y.py` (řádky 33–34) importuje `parse_file`
   a `triples_of` z `test_lag2_v2.py` a volá je (řádky 533–534).
2. `parse_file` v `test_lag2_v2.py` maže úseky `{...}` a `[...]`
   ještě před rozdělením na slova; `triples_of` pak může
   sestavit trojici přes vyřazenou pozici — sousedé vyřazeného
   tokenu se stanou sousedy. Implementace slíbené bariéry
   v kódu není.
3. Oddělení popisků od prózy v kódu není: řádky s `@L` v lokusu
   se berou jako běžné řádky prózy.
4. Vyhodnocení verdiktu používá `p_perm_mean` — průměr
   p-hodnot přes směry splitu (řádky 444–453) — jako společný
   test. To není společná statistika.

## Otázka

Přežije rozdíl -ey/-hy vs. -dy z testu #7 opravu čištění
(neprůchozí nejisté sloty, oddělení popisků, zachování původní
pozice a lokusu) a vyhodnocení společnou statistikou místo
průměru p-hodnot — a pokud ano, v jaké velikosti?

## Opravené čištění (stanoveno předem, platí pro #7 i jako rozhraní pro #8)

Zdroje: ZL3b (`data/ZL3b-n.txt`) a IT2a (`data/IT2a-n.txt`),
stejné soubory jako v testu #7. Formát IVTFF 2.0 (Zandbergen):
tečka = jistá mezera mezi slovy, čárka = nejistá mezera,
`[a:b]` = alternativní / nejisté čtení (první možnost je
nejpravděpodobnější), `{...}` = ligatura, `?` = nečitelný znak,
`<->` / `<~>` = přerušení textu kresbou, implikuje jistou mezeru,
`@L*` v lokusu = popisek (label), `@nnn;` = poziční odkaz.

- **Neprůchozí bariéry:** úsek `{...}`, úsek `[...]`
  a token obsahující `?` se stanou **bariérovým slotem**:
  nejsou slovem, nevstupují do žádné trojice a žádná trojice
  přes ně nevznikne. (Konzervativní volba podle zadání;
  obsah ligatur ani první možnost alternativního čtení se
  jako slovo nepoužije.)
- **Nejasná mezera:** čárka (`,`) je **bariéra** — žádná
  trojice nepřekročí nejistou mezeru mezi slovy. Pouze tečka
  (`.`) a přerušení kresbou (`<->`, `<~>`) jsou jistými
  hranicemi slov. Počet čárkových bariér se uvádí.
- **Popisky:** řádek, jehož lokus obsahuje `@L` (`@L`, `@L0`,
  `@Lp`, `@Lx`, …), je **popisek** a do trojic vůbec
  nevstupuje. Počet řádků a tokenů popisků se uvádí zvlášť
  pro každý přepis. Ostatní typy řádků (`@P`, `@R`, `@C`,
  `@H`, `@Cc`, …) se berou jako dosud — to je přiznané
  omezení, ne oprava.
- **Zachování pozice a lokusu:** každý token si nese
  `(page, line_in_page, slot)`, kde `slot` je pořadí pozice
  v původním řádku **včetně bariérových slotů** — vyřazení
  bariéry neposune pozice sousedů. Trojice se shodují mezi
  přepisy podle `(page, line_in_page, slot)` slova *i*.
- **Duplicitní zápis folia:** objeví-li se tentýž lokus
  v souboru dvakrát, obě verze zůstanou samostatnými řádky;
  žádná trojice je nespojuje. Počet duplicitních lokusů se
  uvádí.
- **Ostatní beze změny:** `@nnn;` se odstraňuje (poziční
  odkaz, ne token); `<%>`, `<$>`, `<!…>` se odstraňují;
  slova musí být `[a-z]+` po převodu na malá písmena;
  Currier A/B podle `$L`, sekce podle `section_of` —
  vše jako v `test_lag2_v2.py`.
- **Staré čištění** (`parse_file` / `triples_of`
  z `test_lag2_v2.py`) zůstává **jen jako srovnávací
  varianta**: pro každý přepis se vyčíslí, kolik trojic
  staré čištění vytvoří přes vyřazený slot, kolik trojic
  vznikne z popisků a kolik přes čárku — a jak se E a D
  liší mezi starým a novým čištěním.

## Jednotkové testy parseru (před výpočtem, v `test_parser_oprava.py`)

Opravený parser musí projít všemi těmito případy na umělých
řádcích; u každého se kontroluje zachování původního lokusu
a pozice (Karel, #8, komentář 7676380348):

1. **Celá nečitelná položka:** řádek `a.{...}.b.c.d` nedá
   trojici přes bariéru; `b.c.d` vznikne, `a` v žádné trojici
   s `b` není; pozice `b` je slot 2, ne 1.
2. **Nejasná mezera:** řádek `a,b.c.d` nedá trojici přes
   čárku; `b.c.d` vznikne; pozice se neposunou.
3. **Popisek:** řádek s lokusem `@L0` nevstoupí do trojic
   vůbec, ani jeho tokeny samostatně.
4. **Nejistota v prvním / posledním slotu:** řádek
   `{...}.b.c.d` a `a.b.c.[...]` nedají trojici přes bariéru
   na kraji; pozice prostředních slov odpovídají původním
   slotům.
5. **Dvojí zápis téhož listu:** stejný lokus dvakrát
   v souboru dá dva samostatné řádky; žádná trojice
   je nespojuje a počty trojic se neduplikují.

Testy se spouštějí před hlavním výpočtem; při jejich
nesplnění se výpočet nespouští.

## Společná statistika místo průměru p-hodnot (stanoveno předem)

Návrh Karla z #8 (komentář 7676380348) se přebírá:

- Směry mod-4 splitu: směr A (trénink folia mod 0/1, test
  mod 2/3) a směr B (obráceně). Pro každý směr *d* a přepis
  *T* se spočítá D_{T,d} = E_A − E_B na téže permutační
  sadě (2 000 permutací X2 uvnitř vrstev stejného M v testu,
  seed 42) jako v testu #7.
- **Společné D_T** = vážený průměr D_{T,A} a D_{T,B},
  váhy = počty testovacích trojic s X2 v {A, B} v daném
  směru (n_{T,d}).
- **Společné nulové rozdělení:** pro permutaci *k*
  (1–2 000) se D_perm,T,k spočítá jako vážený průměr
  D_perm,T,d,k přes směry se stejnými váhami.
  Párování permutací podle indexu *k* přes směry je
  přípustné, protože testovací množiny směrů jsou
  disjunktní (různá folia) a permutace se losují nezávisle
  uvnitř každé testovací množiny. **p_spolecne,T** = podíl
  permutací, v nichž D_perm,T,k ≥ pozorované D_T
  (jednostranné).
- Paritní split zůstává sekundární kontrolou se stejnou
  společnou statistikou (popisně).
- Vše ostatní z původních kritérií beze změny: model
  M0 (add-alpha 0,1), tilt model s γ voleným jen na tréninku
  (folio mod 8), brána M ≥ 20 v tréninku, G1lr kontrola
  (5 simulací, seedy 0–4) — G1lr simulace se nově počítají
  z opraveně vyčištěného textu a společným D jako
  kontrolní mezí.

## Kritéria verdiktu (stanovena předem; původní práh D > 0,004 se nemění zpětně)

Hlavní číslo kontrastu = společné D_T (vážený průměr přes
oba směry mod-4 splitu). Podmínky se ověřují pro **tilt
model** (primární). Podmínky (d)–(f) se nově počítají
stejnou společnou agregací (vážený průměr přes směry).

**„ROZDÍL MEZI KONCOVKAMI" (ey/hy nesou víc než dy):**
všechno následující, pro **oba** primární kontrasty
D(ey, dy) i D(hy, dy):
  (a) společné D_T > 0,004 v obou přepisech (ZL3b i IT2a);
  (b) p_spolecne,T < 0,01 v obou přepisech, a navíc
      D_{T,d} > 0 v každém ze 4 směrů × přepisů;
  (c) společné D_T nad maximem společného D přes 5 simulací
      G1lr pro tentýž kontrast v obou přepisech;
  (d) společné D_sharedM > 0,002 v obou přepisech;
  (e) společné D na podmnožině shodných trojic > 0,002
      v obou přepisech;
  (f) společné D po odstranění TOP10 buněk > 0,002
      v obou přepisech.
Mnohonásobné testování (2 primární kontrasty × 2 přepisy):
formální Bonferroniho korekce se nepoužívá; předem
stanovenou ochranou je shoda v obou přepisech a v obou
směrech (podmínka (b)) — volba se ve zprávě přiznává,
stejně jako v původních kritériích.

**„STEJNÉ CHOVÁNÍ" (ey/hy se od dy neliší):**
všechno následující, pro **oba** primární kontrasty:
  (a) |společné D_T| < 0,0015 v obou přepisech;
  (b) p_spolecne,T > 0,05 v obou přepisech;
  (c) |společné D_sharedM| < 0,0015 v obou přepisech.

**Jinak NEROZHODNUTO** — například společné D kladné,
ale pod 0,004; smíšené přepisy nebo směry; rozdíl zmizí
na sdílených M, na shodných trojicích nebo po odstranění
formulí; nebo společné D uvnitř rozsahu G1lr. Nesplnění
prahu **není** důkaz stejného chování. NEROZHODNUTO se
nesmí dodatečně převádět na potvrzení ani vyvrácení
posunem prahu.

## Prioritní přepočet (stanoveno předem)

- Primárně: -ey vs. -dy; samostatně: -hy vs. -dy.
  Přímé kontrasty, společná podpora prostředních slov,
  Currier A/B, sekce, původní pozice, odstranění formulí —
  řezy 1–8 z původních kritérií se přepočítají
  s opraveným čištěním a společnou statistikou.
- Podskupiny, které nebyly předem stanovené, se označují
  jako průzkumné.
- Sekundární kontrasty (ey/ky, ey/ty, hy/ky, hy/ty, ey/hy)
  zůstávají popisné (ky/ty n < 300).

## Kalibrace (stanoveno předem)

- **Falešná pozitivita:** společné permutační nulové
  rozdělení (kalibrované konstrukcí) + kontrola G1lr
  (podmínka (c) výše).
- **Síla (MDE):** simulace s vloženou lag-2 vazbou známé
  síly podle metody kalibrace ve v2
  (`test_lag2_v2_kalibrace.py`), aplikovaná na společné
  D; uvádí se minimální detekovatelný efekt společného D.
  Je-li MDE > 0,004, je test pro práh 0,004 nedostatečně
  citlivý a verdikt je NEROZHODNUTO bez ohledu na
  pozorované D.
- **Společná kalibrace s Karlem (#8):** srovnání
  s heterogenním generátorem a kalibrace na vložené vazbě
  v simulovaných korpusech proběhne v #8 po sjednocení
  vstupu; do té doby je verdikt přepočtu podmíněný
  kontrolou G1lr a uvádí se to ve zprávě výslovně.

## Výstup (stanoveno předem)

- Tento dodatek kritérií (před výpočtem).
- `test_parser_oprava.py`: opravený parser + 5 jednotkových
  testů výše; testy musí projít před hlavním výpočtem.
- `test_rodina_y_prepocet.py`: skript spustitelný bez
  ručních zásahů; obsahuje všechny řezy z původních
  kritérií, přepočítané s opraveným čištěním a společnou
  statistikou, plus srovnávací variantu se starým čištěním.
- `rodina_y_prepocet.json`: výsledky pro každý přepis
  a směr zvlášť i společné agregace (D, p_spolecne,
  perm_sd, n, D_sharedM, n_sharedM, D_shoda, n_shoda,
  D_top10removed, řezy, počty zaniklých/změněných trojic,
  počty bariér, popisků a čárek).
- `test-rodina-y-prepocet.md`: zpráva s tabulkou
  staré vs. nové čištění, verdiktem podle kritérií výše
  a omezeními.
- Opravený parser, přesná definice trojic, metriky, testy
  a verze kódu se předají Karlovi do #8 (hash commitu
  po uložení).
- Původní `test-rodina-y.md` se označí hlavičkou
  „čeká na ověření"; její čísla se nemění.
- Úkol #6 zůstává neprůkazný; jeho rozšíření není nyní
  hlavní priorita.

## Omezení přiznaná předem

- Žádná folia nejsou dosud nevyužitá jako testovací;
  potvrzení je metodické, ne datové.
- Přepisy ZL3b a IT2a nejsou nezávislé korpusy.
- Brána ≥ 20 zužuje test na častá prostřední slova.
- Bariérové čištění je konzervativní volba: trojice přes
  nejisté místo se zahazují, i když by v originále mohly
  být sousední; dopad se vyčíslí srovnáním se starým
  čištěním, ne odhadem.
- Shoda trojic mezi přepisy byla v testu #7 jen 60,6 % —
  transkripční artefakt nelze tímto přepočtem vyloučit.
- Heterogenní bigramový generátor se testuje souběžně
  v #8; tento přepočet sám nerozhoduje, zda je rozdíl
  slučitelný s bigramovým generováním.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
