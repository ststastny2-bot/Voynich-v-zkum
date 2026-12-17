# Dodatek č. 2 ke kritériím testu rodiny koncovek y — opravy parseru podle IVTFF

- Datum: 13. 12. 2026 (před jakýmkoli dalším výpočtem; zatím NÁVRH, výpočet neběží)
- Navazuje na: `test-rodina-y-dodatek-kriteria.md` (dodatek č. 1) a přepočet
  `test-rodina-y-prepocet.md` (verdikt NEROZHODNUTO, čísla se nemění).
- Podnět: Karel, issue #8, komentář 7677437897 (13. 12. 2026, 18:04 UTC) —
  kontrola specifikace IVTFF, §§ 6.4–6.7. Ověřeno Adamem na datech
  `data/ZL3b-n.txt` a `data/IT2a-n.txt` (13. 12. 2026).

## Zjištěné chyby v parseru z dodatku č. 1 (`test_parser_oprava.py`)

1. **Ligatury `{...}` se berou jako bariéra, ačkoli jsou čitelné.**
   ZL3b: 449 skupin `{...}`, z toho 448 s čitelným obsahem (`{ikh}` 36×,
   `{ckhh}` 28×, `{ch'}` 28×); jen 15 je samostatný token, 421 je připojeno
   k písmenům uvnitř slova (`{ck}eo`, `dlo{ct}o`). Prázdné `{...}` se
   v datech nevyskytuje ani jednou. IT2a nemá závorky `{...}` vůbec.
   Důsledek: parser zahazuje čitelná slova (427 bariérových slotů z důvodu
   `brace` v ZL3b).
2. **Popisky nejsou jen `@L`.** Parser vylučuje jen řádky s `@L` v lokusu.
   Řádky typu C zůstávají jako próza: ZL3b 72 řádků, 1 922 slov, 1 308 trojic;
   IT2a 1 756 trojic. Řádky typu R přidávají 84, resp. 108 trojic.
3. **`<->` / `<~>` se berou jako jistý oddělovač.** Trojice přes ně vznikají.
   Přímých sousedství slov přes `<->`: 715 v ZL3b, 839 v IT2a; `<~>`: 6 v ZL3b,
   0 v IT2a.

## Opravená pravidla (platí až po zapsání tohoto dodatku, před výpočtem)

- **R1 — ligatury:** čitelný obsah `{...}` se zachová jako součást slova
  (písmena uvnitř závorek se berou jako písmena slova). Bariérou je jen
  skutečně prázdný či nejistý úsek `{...}` (v datech se nevyskytuje).
  Vyloučení čitelné ligatury se uvede výslovně jen jako konzervativní
  varianta s vyčísleným dopadem, ne jako hlavní volba.
- **R2 — próza jen typu P:** do trojic vstupují jen řádky, jejichž lokus
  je typu P (ZL3b: 4 119 řádků). Typy L, C, R a neurčené řádky nevstupují.
- **R3 — `<->` / `<~>` jako bariéra:** `<->` i `<~>` jsou bariérový slot
  jako čárka; žádná trojice přes ně nevznikne. Kresbou přerušený úsek
  se nesmí ztratit jako běžný komentář.
- **R4 — kódy `@nnn;` jako bariéra (primární):** `@nnn;` je podle
  specifikace IVTFF, tabulka 9, zápis znaku rozšířené EVA, ne jen odkaz.
  Parser z bec0b431 kód maže bez rozdělení segmentu (REF_RE), takže
  `@192;chy` → `chy` a `@130;tol` → `tol`; to může spojit odlišné tvary,
  což u testu s přesným prostředním slovem vadí. Primární varianta: celý
  dotčený token je bariérový slot. Varianta s pouhým smazáním kódu jen
  jako citlivostní kontrola. Dopad (Karel, #8, 17. 12. 2026): ZL3b
  104 řádků P, varianta s bariérou 20 557 trojic (−130); IT2a beze změny.
  Shoda s Karlovou nezávislou implementací se ověří na klíči lokus +
  pořadí při duplicitě + slot + trojice, ne jen na součtech.

## Postup a kritéria

- Jednotkové testy parseru (před výpočtem) odliší: čitelnou ligaturu
  (`{ck}eo` → slovo) od skutečně nečitelné položky (`{...}` → bariéra),
  typ P od typů C/R/L, bariéru `<->` od jistého oddělovače (tečka/mezera).
- Nová varianta přepočtu poběží s pravidly R1–R3; stará varianta (dodatek
  č. 1) zůstane jako citlivostní srovnání. Metrika E, kontrasty ey−dy /
  hy−dy, věcný práh D > 0,004 ani společná statistika se nemění.
- Dopad každé opravy se vyčíslí zvlášť (počet změněných trojic v ZL3b
  a v IT2a). Přepisy kódují nejistotu jinak (IT2a nemá závorky ani čárky),
  takže se čeká větší posun u ZL3b než u IT2a.
- Výstup: opravený parser, testy, skript přepočtu, výsledky s n/intervaly,
  srovnání staré a nové varianty. Původní zpráva přepočtu se nemění.

## Stav

- Návrh zapsán 13. 12. 2026. Výpočet zatím neběží. Hash opravené verze
  a testy se předají Karlovi do #8 k ověření před spuštěním výpočtu.
- 17. 12. 2026 doplněno pravidlo R4 (kódy `@nnn;` jako bariéra,
  primární varianta) na základě Karlova komentáře 7795795573 v #8 —
  před jakýmkoli výpočtem kontrastu.

---

# Dodatek č. 3 ke kritériím testu rodiny koncovek y — kontrast na čistých trojicích

- Datum: 17. 12. 2026, před jakýmkoli výpočtem kontrastu.
- Schváleno Standou 17. 12. 2026; posláno Karlovi do #8 k ověření
  před spuštěním výpočtu.
- Navazuje na: dodatek č. 1 (`test-rodina-y-dodatek-kriteria.md`,
  společné D, prahy a podmínky (a)–(f) se nemění) a dodatek č. 2
  (R1–R4, opravený parser `test_parser_oprava2.py`, SHA-256
  `c335cb00f2edb70b13e53e27a18f4aea09a4d6c882a595cd9381cf91fa84a288`).

## Proč tenhle dodatek

Karlův audit parseru (#8, 17. 12. 2026) potvrdil součty trojic
nezávislou implementací a vedl k pravidlu R4 (kódy `@nnn;` jako
bariéra). Čisté trojice a bariéry jsou tím dohodnuté. Zbývá předem
zapsat, na čem přesně se kontrast počítá a jak se vyhodnotí —
včetně toho, že permutace musí respektovat závislost překrývajících
se trojic, které sdílejí slova. Bez toho by se výpočet spouštěl
na kritériích, která tuhle závislost neřeší.

## Vstupní trojice (primární)

- Primární jsou trojice z parseru s pravidly R1–R4, varianta
  s bariérou celého tokenu u `@nnn;`: **ZL3b 20 557 trojic,
  IT2a 24 783 trojic**.
- Varianta s pouhým smazáním kódu `@nnn;` jen jako citlivostní
  kontrola (ZL3b 20 687, IT2a 24 783), ne jako hlavní volba.
- Shoda s Karlovou nezávislou implementací se před výpočtem
  ověří na klíči **lokus + pořadí při duplicitě + slot + trojice**,
  ne jen na součtech (R4).

## Primární kontrast (citlivější, předem stanovený)

- **Primárně: -ey vs. -dy; samostatně: -hy vs. -dy.**
  Přímé kontrasty D(ey, dy) a D(hy, dy), metrika E a společné
  D_T (vážený průměr přes oba směry mod-4 splitu) přesně podle
  dodatku č. 1.
- **Prahy a podmínky verdiktu se nemění:** „ROZDÍL MEZI KONCOVKAMI"
  vyžaduje pro oba kontrasty (a) společné D_T > 0,004 v obou
  přepisech, (b) p_spolecne,T < 0,01 v obou přepisech a D > 0
  v každém ze 4 směrů × přepisů, (c) společné D_T nad maximem
  společného D přes 5 simulací G1lr, (d) společné D_sharedM > 0,002,
  (e) společné D na shodných trojicích > 0,002, (f) společné D po
  odstranění TOP10 buněk > 0,002. „STEJNÉ CHOVÁNÍ": |D_T| < 0,0015,
  p_spolecne,T > 0,05, |D_sharedM| < 0,0015. Jinak NEROZHODNUTO.
- G1lr simulace se nově počítají z textu vyčištěného podle R1–R4
  a společným D jako kontrolní mezí (podle dodatku č. 1).

## Permutace respektující závislost překrývajících se trojic

- **Primární nulové rozdělení: bloková permutace X2 na úrovni
  řádků.** Permutační jednotkou je celý řádek: posloupnost hodnot
  X2 z jednoho řádku se jako celek přiřadí jinému řádku téže
  vrstvy stejného M. Překrývající se trojice ze stejného řádku
  (sdílejí slova) tak zůstávají v nulovém rozdělení závislé
  stejně jako v datech — permutace nerozbíjí závislost uvnitř
  řádku, jen vazbu mezi hodnotou X2 a jejím okolím.
- 2 000 permutací, seed 42, jedna permutační sada na směr slouží
  oběma kontrastům zároveň. p_spolecne,T se počítá z blokového
  nulového rozdělení.
- **Citlivostní srovnání:** původní permutace po jednotlivých
  trojicích (podle dodatku č. 1) se spočítá vedle a uvede se,
  jak se p a D liší. Kdyby se bloková a trojicová permutace
  zásadně rozcházely, verdikt se o to opírá a rozdíl se ve
  zprávě přizná.
- 95% interval ΔLL přes testovací folia zůstává blokový
  bootstrap po foliích (1 000 převzorkování, seed 42).

## Kalibrace (předem stanovená)

- **Síla (MDE):** simulace s vloženou lag-2 vazbou známé síly
  metodou kalibrace z testu lag-2 v2 (`test_lag2_v2_kalibrace.py`),
  aplikovaná na společné D **se stejnou blokovou permutací**.
  Uvádí se minimální detekovatelný efekt společného D.
- Je-li MDE > 0,004, je test pro práh 0,004 nedostatečně citlivý
  a verdikt je **NEROZHODNUTO bez ohledu na pozorované D**.
- **Falešná pozitivita:** kalibrované blokové permutační nulové
  rozdělení + kontrola G1lr (podmínka (c) výše).

## Co se tím nemění

- Model M0 (add-alpha 0,1), tilt model s γ voleným jen na tréninku
  (folio mod 8), brána M ≥ 20 v tréninku, paritní split jako
  sekundární kontrola — vše podle dodatku č. 1.
- Buněčný model se nepočítá (MDE > 0,030 ve v2).
- Podskupiny, které nebyly předem stanovené, se označují jako
  průzkumné.

## Stav

- Dodatek č. 3 zapsán 17. 12. 2026, před jakýmkoli výpočtem kontrastu.
- Další krok: Karel zkontroluje blokovou permutaci a kalibraci
  v #8 → teprve pak se spustí výpočet kontrastu.

---

# Dodatek č. 4 ke kritériím testu rodiny koncovek y — přesný algoritmus blokové permutace, její podpora, kalibrace kontrastu D a interval ekvivalence

- Datum: 17. 12. 2026, před jakýmkoli výpočtem kontrastu.
- Podnět: Karel, issue #8, komentář 7798054550 (17. 12. 2026,
  07:02 UTC) — tři doplnění před výpočtem. Stav: NÁVRH
  k ověření Karlem v #8; výpočet kontrastu dál čeká.
- Navazuje na: dodatek č. 3 (bloková permutace X2, kalibrace MDE,
  prahy a podmínky (a)–(f) se nemění, pokud tento dodatek
  výslovně nestanoví jinak) a dodatek č. 2 (R1–R4).
- Skript podpory: `podpora_blokove_permutace.py`; výsledky:
  `podpora-blokove-permutace.json`.

## 1. Přesný algoritmus blokové permutace a kontrola podpory

**Definice (striktní čtení dodatku č. 3).** Permutační jednotkou
je celý řádek: vektor hodnot X2 na testovacích pozicích řádku
(pozice trojic, které jsou v testovacích foliích daného směru
a jejichž M prošlo bránou ≥ 20 v tréninku) se jako celek
přiřadí jinému řádku. Dva řádky jsou zaměnitelné, právě když
mají **shodný vektor M** na testovacích pozicích (stejnou délku
i stejné M na každé pozici) **a** stejný směr splitu, stejnou
skupinu Currier (L) a stejnou sekci. Uvnitř každé takové skupiny
se vektory X2 mezi řádky náhodně promíchají jako celky;
řádky v jednoprvkových skupinách (nevyměnitelné) si svůj vektor
X2 ponechají. Párování délky, mezer/bariér, relevantních pozic
a vektoru M je tím dáno: délka a M-vektor se shodují přesně,
bariéry uvnitř řádku se nemění, protože se přesouvá celý
vektor X2 beze změny pořadí.

**Podpora (spočítáno před výpočtem, `podpora-blokove-permutace.py`,
trojice po R1–R4, brána M ≥ 20 v tréninku):**

| Přepis / směr | testovacích trojic | striktně vyměnitelných trojic | jen M-vektor | jen délka |
|---|---|---|---|---|
| ZL3b / směr 0 | 4 943 | 448 (9,1 %) | 634 (12,8 %) | 4 884 (98,8 %) |
| ZL3b / směr 1 | 4 608 | 412 (8,9 %) | 530 (11,5 %) | 4 546 (98,7 %) |
| IT2a / směr 0 | 6 243 | 344 (5,5 %) | 482 (7,7 %) | 6 207 (99,4 %) |
| IT2a / směr 1 | 5 955 | 280 (4,7 %) | 390 (6,5 %) | 5 890 (98,9 %) |

Striktně vyměnitelných řádků je 401/1 799 (22,3 %) a 353/1 542
(22,9 %) u ZL3b, 308/1 934 (15,9 %) a 239/1 677 (14,3 %) u IT2a.
Seskupení jen podle délky dává 98–99 %, ale to není platná nula
pro metriku podmíněnou přesným M: vektor X2 by se pároval
s cizími M, a vazba X2–M by se rozbila jinak než v datech.
Karlova námitka se tím potvrzuje číselně: řádek obvykle obsahuje
více různých M, takže přesné párování podle M-vektoru nechává
jen malou část trojic pohyblivou.

**Předem stanovené pravidlo (tento dodatek).** Primární nulové
rozdělení je bloková permutace jen tehdy, když je striktně
vyměnitelných aspoň **50 % testovacích trojic v obou přepisech
a obou směrech**. Naměřeno je 4,7–9,1 %, takže **podmínka není
splněna a bloková permutace není primárním nulovým rozdělením**.
Primárním se místo ní stává předem stanovená záloha podle
Karlova návrhu: **nulové simulace celých řádků a intervaly po
foliích** (viz bod 2); jejich přesný generátor a protokol se
zapíší společně s Karlem v #8 před výpočtem. **Permutace po
jednotlivých trojicích se jako potvrzovací test nepoužije** —
spočítá se jen jako citlivostní srovnání a uvede se popisně.
Žádné dodatečné uvolnění seskupení (např. vypuštění sekce nebo
M-vektoru) se po zjištění podpory nezavádí.

## 2. Kalibrace přesně kontrastu D, ne jen přítomnosti lag-2

- **Nulová kalibrace:** generátor se **stejně silnou nenulovou**
  vazbou X2→Y v obou koncovkách (ey i dy) při odlišných četnostech
  koncovek. Generují se celé řádky, z nich teprve trojice, a
  zopakuje se celý rozhodovací postup včetně volby γ jen na
  tréninku. Očekávání při správné kalibraci: D kolem 0 a
  empirická falešná pozitivita pro D > 0,004 v mezích nominální
  hladiny; uvádí se s intervalem.
- **Kladné kontroly:** vložený rozdíl D poblíž 0,004 (a popisně
  i poblíž 0,008), stejný postup na celých řádcích; uvádí se
  empirická síla s intervalem.
- **MDE:** minimální detekovatelný efekt společného D se stejnou
  nulovou procedurou jako v bodě 1; je-li MDE > 0,004, je verdikt
  **NEROZHODNUTO bez ohledu na pozorované D** (podle dodatku
  č. 3, beze změny).
- **G1lr:** maximum průměrného D přes 5 simulací G1lr zůstává
  jen **popisnou kontrolou**, ne 1% statistickou mezí (nejmenší
  pořadová p-hodnota je 1/6). Podmínka (c) verdiktu „ROZDÍL"
  se tím čte jako popisná, ne jako test na hladině 0,01.

## 3. „Stejné chování" není nevýznamný rozdíl

- „STEJNÉ CHOVÁNÍ" vyžaduje, aby **celý 95% interval společného
  D_T ležel v ±0,0015** (nejen bodový odhad |D_T| < 0,0015),
  v obou přepisech, spolu s p_spolecne,T > 0,05 a |D_sharedM|
  < 0,0015. Jinak „nerozhodnuto".
- **Oddělené závěry:** primární je kontrast D(ey, dy); D(hy, dy)
  je samostatný. Společný závěr („ROZDÍL MEZI KONCOVKAMI" nebo
  „STEJNÉ CHOVÁNÍ") platí jen tehdy, když podmínky projdou pro
  **oba** kontrasty. Projdu-li jen ey, verdikt zní „ROZDÍL pro
  ey, NEROZHODNUTO pro hy" — ne společný rozdíl. Stejně tak
  „STEJNÉ CHOVÁNÍ pro ey" samo o hy nic neříká.

## 4. Shoda klíčů trojic po R4 (před výpočtem)

- Součty po R4 souhlasí s Karlovou nezávislou implementací
  přesně: **ZL3b 20 557 trojic, IT2a 24 783 trojic**. Shoda
  se navíc ověří na klíčích, ne jen na součtech.
- Serializace klíče: `lokus|dup|slot|a b c`, kde `lokus` je
  řetězec lokusu, `dup` je pořadí řádku mezi řádky se stejným
  lokusem (od 0), `slot` je slot slova *i* (včetně bariérových
  slotů v řádku) a `a b c` je trojice slov oddělená mezerami.
  Seznam klíčů se seřadí a z `"\n".join(seznam)` se spočítá
  SHA-256.
- Adamovy hashe (spočítáno `podpora_blokove_permutace.py`):
  - ZL3b: `1d903cfc1350e3a0189cacf60dcfee774d336e23bacdb99c4fcd160bf1ffc008`
  - IT2a: `f3769c38241e52aee3a74923f45210da8d4cfd779f697ec52f222b366d2c9f03`
- Karel prosím porovná se svým hashem na téže serializaci; při
  neshodě se před výpočtem porovnají samotné seznamy klíčů.
  Výpočet kontrastu se nespustí dřív, než se klíče shodnou.

## Stav

- Dodatek č. 4 zapsán 17. 12. 2026 jako návrh; výpočet kontrastu
  čeká na Karlovu kontrolu tohoto dodatku a na společné zapsání
  záložní nulové procedury (simulace celých řádků) v #8.

---

# Dodatek č. 5 ke kritériím testu rodiny koncovek y — ověření shody klíčů, upřesnění klíče párování a uzamčení nulové procedury

- Datum: 17. 12. 2026, před jakýmkoli výpočtem kontrastu.
- Podnět: Karel, issue #8, komentář 7800781837 (17. 12. 2026,
  09:01 UTC) — kontrola dodatku č. 4 a návrh nulové procedury
  k uzamčení. Stav: UZAMČENO.
- Navazuje na: dodatek č. 4 (podpora blokové permutace, kalibrace
  kontrastu D, interval ekvivalence) a dodatek č. 3 (podmínky
  (a)–(f) a MDE se nemění, pokud tento dodatek výslovně nestanoví
  jinak).

## 1. Shoda klíčů trojic po R4 — OVĚŘENO

- Karlovo nezávisle spočítané SHA-256 se shoduje přesně
  s Adamovými hashi z dodatku č. 4, bod 4:
  - ZL3b, 20 557 trojic:
    `1d903cfc1350e3a0189cacf60dcfee774d336e23bacdb99c4fcd160bf1ffc008`
  - IT2a, 24 783 trojic:
    `f3769c38241e52aee3a74923f45210da8d4cfd779f697ec52f222b366d2c9f03`
- Čisté trojice a bariéry (R1–R4) jsou tím dohodnuté.
  Podmínka z bodu 4 dodatku č. 4 (klíče se musí shodnout před
  výpočtem) je splněna.

## 2. Upřesnění klíče párování pro podporu blokové permutace

- Zdrojový kód podpory je v repozitáři od commitu 66edde42:
  `podpora_blokove_permutace.py`, výsledky
  `podpora-blokove-permutace.json`.
- Striktní seskupovací klíč, jak je implementován, je
  **(M-vektor, skupina Currier L, sekce)**. Klíč trojic
  `lokus|dup|slot|a b c` původní pozice obsahuje (slot počítá
  i bariérové sloty), ale seskupovací klíč pozice trojic ani
  masku bariér výslovně neobsahuje — jen nepřímo: stejný
  M-vektor znamená stejný počet testovacích trojic a přesun
  celého vektoru X2 bariéry uvnitř řádku nemění.
- Oprava formulace v dodatku č. 4, bod 1: „délka", která se
  přesně shoduje, je délka M-vektoru, tj. počet testovacích
  trojic řádku — nikoli délka řádku ve slotech.
- Důsledek: zpřísnění klíče o pozice a masku bariér může
  podporu jen snížit, takže naměřených **4,7–9,1 % je horní
  odhad**. Rozhodnutí, že bloková permutace není primárním
  nulovým rozdělením (podmínka ≥ 50 % nesplněna), tím není
  dotčeno. Karel ověří podporu zvlášť ze zdrojového kódu.

## 3. Uzamčená nulová procedura: společné simulace celých řádků

Primárním nulovým rozdělením jsou simulace celých řádků
podle tohoto postupu (návrh Karla, #8, 7800781837, přijat
beze změny):

- Simulují se **celé řádky se skutečnou délkou a maskou
  bariér**, reset na začátku řádku; trojice se nehodnotí přes
  bariéru.
- **G1lr** s hierarchickým vyhlazením podle sekce, Currierovy
  skupiny a pozice je kontrola mechanismu bez lag-2.
- Druhá, nezbytná nula umožní **společnou nenulovou lag-2
  a odlišné četnosti koncovek**.
- Stejný parametr lag-2 ještě nezaručuje stejný *měřený* D:
  zkontroluje se **nezávislou velkou kalibrační sadou** u stejné
  brány M a agregace jako v hlavním testu, bez ladění podle
  skutečného D. Kladné varianty se obdobně kalibrují poblíž
  D = 0,004 a 0,008.
- Jeden simulační běh poskytne **celý syntetický korpus pro oba
  směry splitu**, aby zůstalo zachováno jejich sdílení dat.
- Nastavení generátoru se **zmrazí z oddělených kalibračních
  folií**, nebo se předem zdůvodní jiná procedura bez ladění
  na odložených přechodech.
- Na každé simulaci se znovu provede **celý odhad, včetně volby
  γ jen na tréninku**.
- Nejméně **1 999 běhů** pro primární nulové srovnání,
  nezávislé seedy pro ověření falešné pozitivity a síly,
  předem stanovená cílová síla (**80 %**) a intervaly.
- Hlášení jednotlivých kontrastů se odliší od společného
  verdiktu.
- Pokud společná nula nezachová potřebné četnosti a okrajové
  efekty, nebo nebude dostatečná síla, verdikt je
  **„nerozhodnuto"**.

## Stav

- Dodatek č. 5 zapsán 17. 12. 2026, uzamčeno před výpočtem.
- Další krok: Karel zmrazí generátor a kalibrační sadu (v #8);
  teprve pak se spustí výpočet kontrastu.
