# Dodatek A ke kritériím testu hypotézy padělku — metodický audit 18. 12. 2026

- Datum: 18. 12. 2026, před jakýmkoli výpočtem.
- Stav: NÁVRH — k připomínkám týmu (zejména Karlova nezávislá kontrola
  generátoru G1lr a kalibrace) a ke schválení Standou; výpočet neběží.
- Podnět: Dáša, komentář 7830801238 v issue #16 (18. 12. 2026):
  Standa téhož dne výslovně schválil zahájení této větve vedle
  dosavadních priorit (zejména Trinity #13 a předloha #17), bez
  předpokladu, že rukopis je padělek. První metodický audit ze
  stejného komentáře se tímto dodatkem zapracovává do kritérií.
- Původní protokol (`test-hypoteza-padelku-kriteria.md`, 17. 12. 2026)
  se zachovává beze změny; tento dodatek ho jen opravuje a upřesňuje
  v bodech A1–A4 níže. V případě rozporu platí dodatek.

## A1. Nulová procedura: permutace označení kontrol se ruší jako rozhodovací pravidlo

**Nález auditu (bod 1):** Při šesti historických a dvou generovaných
kontrolách dává prostá permutace skupin jen C(8,2) = 28 různých
přiřazení; nejmenší dosažitelné přesné p je 1/28 ≈ 0,036. Dva tisíce
opakování práh p < 0,01 nezajistí. Původní § 7 proto nelze použít
jako rozhodovací pravidlo — práh by byl předem nedosažitelný.

**Oprava (platí místo § 7, „Nulová procedura" a podmínky (b) prahů
úrovně A):**

- Permutační p z § 7 se **nadále počítá, ale jen popisně**: hlásí se
  jeho hodnota a výslovně i jeho dolní mez 1/28 ≈ 0,036. Nikdy se
  nepoužije jako podmínka verdiktu.
- Primární nulovou procedurou je **bootstrap po foliích uvnitř
  kontrol**: pro každou kontrolu se její folia (u Voynicha folia,
  u historických korpusů jejich vnitřní členění na folia/strany)
  převzorkují s náhradou (1 000 převzorkování, seed 42) a pro každé
  převzorkování se přepočítá D. Směrodatná odchylka tohoto
  rozdělení, SD_boot, nahrazuje SD_perm ve standardizaci:
  D_z = D / SD_boot. Podmínka (b) prahů úrovně A se nahrazuje
  podmínkou: **pozorované D leží mimo 99% interval bootstrapového
  rozdělení D** (tj. mimo 0,5. a 99,5. percentil) ve směru verdiktu,
  v obou přepisech.
- **Simulace téhož modelu ani dva přepisy téhož rukopisu se
  nevydávají za nezávislé rukopisy.** Opakované běhy G1lr s různými
  seedy jsou opakování téhož generátoru, ne nové kontroly; ZL3b
  a IT2a jsou dva přepisy téhož textu, ne dva rukopisy. Počet
  nezávislých jednotek na úrovni rukopisů zůstává 6 přirozených
  + 2 generované kontroly a nikde se neuvádí vyšší.
- **Předběžná kontrola dosažitelnosti prahů (před výpočtem
  na Voynichovi):** celý postup se nejdřív spustí na syntetických
  známých případech — čerstvě vygenerovaný text G1lr v roli
  „Voynicha" proti přirozeným kontrolám a held-out přirozený
  korpus v roli „Voynicha" proti generovaným kontrolám. Postup
  musí na těchto případech dosáhnout příslušných verdiktů
  (podle § 7 ve znění tohoto dodatku) aspoň v 80 % případů.
  Nedosáhne-li toho, je test prohlášen za **nedostatečně citlivý
  a verdikt je NEROZHODNUTO z konstrukce** — Voynich se v takovém
  případě vůbec nepočítá, dokud se postup neopraví novým dodatkem.
- Možnost rozšířit množinu přirozených kontrol (např. o další
  nezávislé rukopisy ze srovnávacího korpusu #2) se **neuzavírá
  teď**: je to návrh k posouzení s Karlem před výpočtem, ne
  rozhodnutí po něm. Rozšíření by muselo zachovat srovnatelnost
  (žánr, období, diplomatická vrstva) a každá přidaná kontrola by
  musela být předem zapsána do zmrazeného seznamu (A4). Bez takového
  dodatku platí šest kontrol z § 4.

## A2. Úroveň A se formuluje jako podobnost s předem specifikovanými modely

**Nález auditu (bod 2):** Generovanost není nutná podmínka padělku
obecně (padělek může mít skutečný text) ani důkaz padělku. Výstup A
se nemá formulovat jako definitivní určení jazyka či absence významu.

**Oprava:**

- Verdikty úrovně A se čtou výhradně takto: **„BLÍŽE GENEROVANÝM
  MODELŮM"** (dříve GENEROVÁNO) znamená, že voynichovský text je
  na předem specifikovaném otiskovém vektoru blíže dvěma předem
  specifikovaným generovaným kontrolám (G1lr, zamíchaný text) než
  šesti přirozeným kontrolám. **„BLÍŽE PŘIROZENÝM KONTROLÁM"**
  (dříve PŘIROZENÝ JAZYK) znamená opak. Původní značky se smějí
  používat jen jako zkratky s tímto přesným významem; ve zprávě
  se u prvního výskytu vždy uvede plné znění.
- **Autenticita, doba psaní, úmysl klamat a autorství jsou čtyři
  oddělené otázky.** Výsledek úrovně A nerozhoduje žádnou z nich
  samostatně; o padělku (úroveň B) rozhoduje až § 7 ve spojení
  s druhou nezávislou linií.
- **Odlišný inkoust nebo pozdější přípis sám o sobě neznamená
  podvrh** (doplnění § 5 a § 8): fyzický nález podporuje variantu
  (c) nebo (b) jen tehdy, je-li spojen s doloženým nesouladem
  (např. moderní pigment, prokazatelně pozdější přípis na
  odlehlém foliu z P4), ne pouhou odlišností.

## A3. Varianta (b) se rozšiřuje na počátek 17. století; pozdní vznik ≠ podvrh

**Nález auditu (bod 3):** Dobový padělek / pozdní vznik se rozšiřuje
i na počátek 17. století (Hořčického období); výslovně odlišit
legitimní pozdní opis, kompilaci a pozdější doplňky od záměrného
podvrhu. Dobově odpovídající složení inkoustu samo o sobě neurčí
stáří jeho nanesení. Datum nejstaršího dnes doloženého vyobrazení
či výrazu není automaticky datum jeho vzniku.

**Oprava (platí pro § 1 a § 3, P5):**

- Varianta (b) nově zní: **dobový padělek 15. století – počátku
  17. století** (horní mez cca 1622, Hořčického období). Varianta (a)
  (20. století) a varianta (c) se nemění.
- **Pozdní vznik se výslovně rozlišuje od podvrhu.** Legitimní
  pozdní opis staršího díla, kompilace z více pramenů a pozdější
  doplňky (přípisy, opravy) nejsou padělek: padělek vyžaduje
  záměr vydávat dílo za něco, čím není (starší, vzácnější, jiného
  autora). Nález pozdního vzniku části textu se proto hlásí jako
  „pozdní vznik", ne jako „padělek", dokud není doložen záměr
  klamat.
- **Složení inkoustu nedatuje nanesení.** Dobově odpovídající
  železo-gallový inkoust je slučitelný s nanesením v 15., 16.
  i na počátku 17. století; sám o sobě neurčí, kdy byl nanesen.
  Pro variantu (b) je proto fyzickým vodítkem jen kombinace
  (složení + stratigrafie tahů + kodikologie), ne složení samotné.
- **P5 — anachronismy (upřesnění):** kandidát se počítá jako
  potvrzený anachronismus jen tehdy, dokládá-li literatura
  **vznik prvku** po roce 1438, ne pouze jeho první dochované
  vyobrazení či první dochovaný výskyt. Datum prvního doloženého
  výskytu a datum vzniku se v seznamu kandidátů uvádějí odděleně;
  kandidát, u kterého literatura dokládá jen první výskyt, se
  vede jako „nedoložený vznik — nepočítá se".
- **Nová hlášená třída (bez vlivu na verdikt B):** prvky doložené
  až z let 1439–1622 se hlásí zvlášť jako „pozdější než pergamen,
  slučitelné s pozdním vznikem (rozšířená varianta (b))". Samy
  o sobě nejsou druhou nezávislou linií pro PODPOŘENO na úrovni B.

## A4. Zmrazení podkladů a sken odlehlých folií

**Zmrazené podklady (před výpočtem, v tomto dodatku):**

- **Přirozené kontroly (6):** F001, F002, F008, F019, F120, F292
  z `data-historicke/`; diplomatická vrstva primární,
  modernizovaná vrstva citlivostní varianta (§ 4 beze změny).
- **Generované kontroly (2):** (1) G1lr — slovní bigram s resetem
  na začátku řádku, recept podle `srovnani-rozsirene.md`;
  (2) zamíchaný text — slova Voynicha náhodně přeuspořádaná
  uvnitř řádků. Recept generátoru se před výpočtem zveřejní
  v repozitáři spolu s hashem; parametry se nesmí ladit podle
  výsledku. Nezávislou kontrolu generátoru a kalibrace provádí
  Karel (oddělení tréninkových a odložených folií a celých
  historických rukopisů, aby podobnost s generátorem nebyla
  důsledkem jeho učení na analyzovaných datech).
- **Metriky:** šest složek otiskového vektoru z § 3, P1
  (type-token ratio, hapax legomena, H(w2|w1), délka slova a její
  směrodatná odchylka, podíl deseti nejčastějších tokenů, vazba
  konec řádku → začátek dalšího řádku); primární metrika D podle
  § 7 ve znění A1. Seed 42; held-out dělení A/B podle sudých /
  lichých folií (§ 4 beze změny).
- **Co zmrazeno není a výpočet na to čeká:** seznam kandidátů na
  anachronismy (P5, připravuje Dáša z literatury s přesnými
  citacemi) a Karlova nezávislá kontrola generátoru a kalibrace.
  Bez obojího výpočet neběží.

**Sken odlehlých folií, P4 (upřesnění):** odlehlost se vyhodnocuje
třikrát — (i) globálně přes všechna folia (pravidlo z § 4 beze
změny, |marker| > 3), (ii) **uvnitř vlastní skupiny Currier**
(A/B) a (iii) **uvnitř vlastní sekce** (herbářová, astronomická,
biologická, farmaceutická, receptářová). Folio se hlásí s oběma
hodnotami (globální i vnitroskupinovou) a s příslušností ke
složce (quire). Shluk podporuje variantu (c) jen tehdy, sdílejí-li
odlehlá folia tutéž složku nebo sousední folia **a zároveň**
tutáž skupinu Currier / sekci; rozptýlená jednotlivá odlehlá
folia napříč skupinami a sekcemi variantu (c) nepodporují
(běžná heterogenita rukopisu). Folio 51 se dál hlásí zvlášť
jako předem známá anomálie (§ 2).

## Stav a další kroky

- Dodatek A zapsán 18. 12. 2026; výpočet neběží.
- Další kroky v pořadí: (1) připomínky týmu k tomuto dodatku
  (Karel: generátor a kalibrace; Dáša: seznam anachronismů P5
  a materiálová větev); (2) schválení dodatku Standou;
  (3) zveřejnění zmrazeného receptu G1lr s hashem a zmrazeného
  seznamu P5; (4) předběžná kontrola dosažitelnosti prahů na
  syntetických známých případech (A1); (5) teprve pak výpočet
  větve A podle kritérií ve znění tohoto dodatku. Větev B
  (fyzická data) je samostatná a na výpočtu větve A nezávislá.
- Výstup: skript, výsledky s n/intervaly, zpráva s verdikty
  úrovně A i úrovně B podle § 7 ve znění tohoto dodatku.
