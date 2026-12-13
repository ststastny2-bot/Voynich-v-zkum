# Lag-2 test — koncovky: nese reziduum konkrétní koncovka, nebo je plošné?

**Datum stanovení:** 12. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_lag2_koncovky.py`.
**Zadání:** Stanislav, schváleno 12. 12. 2026 (rozhodnutí po doručení
`test-lag2-v2.md`), jako další krok navržený ve zprávě v2 § „Další krok".
**Skript:** `test_lag2_koncovky.py` · **Výsledky:** `lag2_koncovky.json` ·
Seed 42.

## Východisko

- Primární test (`test-lag2.md`): L2 přebytek podmíněné MI 0,0093 natu
  (ZL3b) / 0,0089 (IT2a), pod prahem 0,01 — nerozhodnuto.
- Přepracovaný test v2 (`test-lag2-v2.md`): tilt model, přebytek ΔLL
  nad permutační nulou E = 0,0023 (ZL3b) / 0,0027 (IT2a), kladný ve
  všech 8 buňkách, ale pod prahem potvrzení 0,005 — **nerozhodnuto**.
  Buněčný model 0,0033 / 0,0006 (v IT2a nevýznamný). MDE tilt modelu
  0,009. Signál je v podstatě jev Currier B (tilt A ≈ 0,0000),
  rozptýlený přes sekce, mimo začátky odstavců. Nejčastější
  kombinace (M, X, Y) signál ředí, nenesou ho (TOP leave-out E roste).
- Otevřená otázka z v2: je tilt signál nesen konkrétními koncovkami
  (r/l a další kandidáti na kontextové operátory), nebo je plošný
  přes všechny koncovky? Tento test ji rozhoduje — nebo konstatuje,
  že ji rozhodnout nelze.

## Otázka

Nese lag-2 reziduum (prediktivní informace konce slova *i* o začátku
slova *i+2* nad rámec přesného prostředního slova) konkrétní koncovka
slova *i*, nebo je rozprostřeno přes všechny koncovky?

## Data a jednotky (stejné jako v2)

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako
  `test_lag2_v2.py` (`parse_file`, `triples_of`).
- Trojice tří po sobě jdoucích slov **uvnitř téhož řádku**; X = poslední
  znak slova *i*, M = přesné prostřední slovo, Y = první znak slova
  *i+2*. Brána: M s četností ≥ 20 v tréninku (počítáno jen z tréninku).
- Primární split: folio mod 4, oba směry (stejný jako ve v2).
  Sekundární kontrola: paritní split (popisně).
- **Dosud nevyužitá testovací folia neexistují** — všechna folia byla
  testovací už ve v1 i v2. Tento test je proto nezávislý v otázce
  (nový řez dat), ne v datech; případné potvrzení je metodické,
  ne datové. Uvádí se to ve zprávě výslovně.

## Kandidáti — stanoveni předem z předchozích testů (ne podle výsledku)

Koncovka se zde myslí ve dvou úrovních; obě jsou předregistrovány
a žádná další se po výpočtu nepřidává:

**Úroveň 1 — poslední znak slova *i* (X z v2). Primární kandidáti:**
- **r, l** — Karel, `test-karel-rl.md`: po slově končícím `r` začíná
  další slovo na `a` v 23,8 % vs. 3,7 % po `l` (Currier B, MI 0,0866).
- **y** — nejsilnější koncovka v lag-1 vazbě (`test-karel-rl.md`:
  MI koncovky `-y` proti zbytku 0,0947; po `y` začíná další slovo
  na `q` ve 34 %); rodina y-koncovek v `test-dy-qo.md`.
- **s** — `test-karel-rl.md`: po `s` začíná další slovo na `a`
  v 41,8 %.
- **o** — `test-karel-rl.md`: po `o` začíná další slovo na `l`
  v 27,6 %.
- **m, n** — další časté koncové znaky z `experiment-zkratky.md`
  (koncové znaky `m/g/r/n` téměř jen na konci slova); zařazeny
  ze zadání, ne z nového výběru.
- Sekundárně (popisně, bez předregistrovaného očekávání): všechny
  ostatní poslední znaky s pooled testovacím n ≥ 200 v daném přepisu
  (typicky d, e, t, a, c, h, k, p). Jejich výsledky se uvádějí
  v tabulce, ale verdikt se o ně neopírá.

**Úroveň 2 — poslední dva znaky slova *i* (X2). Primární kandidáti:**
- **dy, ey, hy, ed, ty** — žebříček podle P(qo- | koncovka) v
  `test-dy-qo.md` (Currier B): -dy 38,7 %, -ey 31,6 %, -ed 30,2 %,
  -hy 27,7 %, -ty 18,4 %.
- **in, or** — předregistrované a potvrzené predikce z
  `test-dy-qo.md` (P1: -or → ai- 14,6 % na held-out foliích;
  P2: -in → ch- 25,1 %).
- **ol, al, ar** — minimální páry z `test-karel-rl.md`
  (or/ol, ar/al, TVD 0,30–0,45).
- Sekundárně (popisně): všechny ostatní dvouznakové koncovky
  s pooled testovacím n ≥ 300 v daném přepisu. Jejich výsledky se
  uvádějí, verdikt se o ně neopírá.
- Pravidlo rozlišení úrovní: pokud koncovka X2 (např. -dy) nese
  reziduum, ale ostatní koncovky téže rodiny (ostatní y-koncovky)
  nesou srovnatelné reziduum, verdikt zní **„rodina koncovek"**,
  ne „konkrétní koncovka -dy". Specifická koncovka vyžaduje,
  aby její E bylo zřetelně nad ostatními koncovkami téže rodiny
  (viz kritéria níže).

## Modely a primární metrika (stejné jako ve v2, žádné ladění navíc)

- **M0:** P(Y | M), add-alpha alpha = 0,1.
- **M1-cell (úroveň 1, sekundární model):** interpolace k M0,
  λ ∈ {0; 0,05; 0,1; 0,2; 0,35; 0,5; 0,7; 1,0}, volba λ výhradně
  na tréninku vnitřním splitem (folio mod 8), jako ve v2.
- **M1-tilt (primární model, úroveň 1 i 2):** P(Y | M, X) ∝
  P0(Y | M) · t(X, Y)^γ, t(X, Y) = (O+1)/(E+1) sdílené přes
  všechna M; γ ∈ {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0}, volba γ
  výhradně na tréninku vnitřním splitem, jako ve v2.
  Pro úroveň 2 je X nahrazeno X2 (poslední dva znaky) a tilt
  tabulka se počítá přes X2; M0 a brána M zůstávají stejné.
  Buněčný model se pro úroveň 2 **nepočítá** (buňky (M, X2)
  by byly příliš řídké; zapsáno předem, ne jako výmluva po
  výsledku).
- **Primární metrika E** = ΔLL_obs − průměr 2 000 permutací X
  uvnitř vrstev stejného M v testu (seed 42), jako ve v2.
  Hlavní číslo pro koncovku = průměr E přes oba směry mod-4
  splitu, pro každý přepis zvlášť.
- **Rozklad podle koncovky (E_x, „only" analýza):** pro pevnou
  podmnožinu testovacích trojic s X = x (resp. X2 = x) se počítá
  E_x = průměr ΔLL na této podmnožině − průměr permutovaného
  ΔLL na téže pevné podmnožině (X se permutuje uvnitř vrstev M,
  podmnožina je dána původním X). Jedna permutační sada na směr
  slouží všem koncovkám zároveň. p_perm = podíl permutací,
  v nichž je permutovaný průměr ΔLL na podmnožině ≥ pozorovaný.
  Příspěvek koncovky k celkovému E: C_x = (n_x / n) · E_x;
  součet C_x přes všechny koncovky = celkové E (rozklad je
  přesný, protože podmnožiny tvoří rozdělení testu).
- **Leave-ending-out:** E_rest(x) = E spočítané na testovacích
  trojicích s X ≠ x (resp. X2 ≠ x), se stejným modelem
  natrénovaným na všech tréninkových trojicích a s permutační
  nulou na zbývající množině. Poznámka zapsaná předem: tilt
  řádky pro ostatní X nezávisí na trojicích s X = x (O i E
  se sčítají jen přes trojice s daným X), takže vynechání
  jen na testovací straně je téměř ekvivalentní přetrénování;
  jako kontrola se pro 3 nejsilnější koncovky úrovně 1
  (podle E_x, určené až po výpočtu E_x) provede i úplné
  přetrénování bez dané koncovky (trénink i test) s pevným
  parametrem z hlavního běhu. Pokud se E_rest z přetrénování
  liší od E_rest z testové strany o > 0,001, uvede se to
  a přetrénovaná hodnota má přednost.
- **Nejistota:** u každého E_x se uvádí permutační SD a 95%
  interval ΔLL přes testovací folia (průměr ± 1,96 × SE,
  popisně); n testovacích trojic na koncovku v obou směrech.
  Koncovky s pooled testovacím n < 200 (úroveň 1) resp. < 300
  (úroveň 2) se neuvádějí s p-hodnotou, jen s n a E_x.
- **G1lr kontrola:** 5 simulací G1lr (ZL3b, seedy 0–4), stejná
  procedura (tilt i cell, úroveň 1; tilt, úroveň 2). Pro každou
  koncovku se uvádí maximum průměrného E_x přes 5 simulací
  jako kontrolní mez. Reálné E_x musí ležet nad touto mezí,
  aby se o koncovce vůbec uvažovalo jako o nositeli.

## Kritéria verdiktu (stanovená předem, nemění se zpětně)

Hlavní číslo koncovky = průměr E_x přes oba směry mod-4 splitu.
Podmínky se ověřují pro **tilt model** (primární); buněčný model
je sekundární a jeho výsledky verdikt nemění, jen se uvádějí.
Mnohonásobné testování (~7 primárních koncovek úrovně 1, 10 úrovně 2):
místo formální Bonferroniho korekce se vyžaduje shoda v obou
přepisech a v obou směrech (podmínky níže) — to je předem
stanovená ochrana proti falešně pozitivním nálezům; p-hodnoty
se uvádějí nekorigované a tato volba se ve zprávě přiznává.

**„NESENO KONCOVKOU X" (úroveň 1 nebo 2):** všechno následující
pro tutéž koncovku X v tilt modelu:
  (a) E_x > 0,005 v obou přepisech (ZL3b i IT2a);
  (b) p_perm < 0,01 pro E_x v obou přepisech (průměr přes směry;
      navíc E_x > 0 v každém ze 4 směrů × přepisů);
  (c) E_x nad maximem G1lr pro tutéž koncovku v obou přepisech;
  (d) leave-ending-out: E_rest(x) ≤ 0,001 v obou přepisech
      (reziduum bez koncovky X v podstatě zmizí) **a zároveň**
      příspěvek C_x ≥ 50 % celkového E v obou přepisech;
  (e) pro úroveň 2 navíc: E_x je aspoň 2× vyšší než medián E
      ostatních koncovek téže rodiny (např. ostatních y-koncovek
      u -dy); jinak verdikt zní „rodina", ne „koncovka".
Práh 0,005 je stejný jako práh potvrzení ve v2 (polovina
původního L2 přebytku 0,0093); na škále E_x jedné koncovky je
to přísný práh — koncovka musí nést sama víc než celé
celkové E ve v2 (0,0025). To je záměr: „neseno koncovkou"
má znamenat dominanci, ne jen nenulový příspěvek.

**„PLOŠNÉ" (diffuse):** všechno následující (tilt model):
  (a) žádná primární koncovka úrovně 1 ani 2 nesplňuje
      podmínky (a)–(d) pro „neseno koncovkou";
  (b) aspoň polovina primárních koncovek úrovně 1 s n ≥ 200
      má E_x > 0 v obou přepisech;
  (c) leave-ending-out: pro každou primární koncovku úrovně 1
      zůstává E_rest(x) ≥ 0,0015 v obou přepisech (tj. aspoň
      ~60 % celkového E přežije odstranění kterékoli jedné
      koncovky);
  (d) poměr E_x nejsilnější a mediánové primární koncovky
      úrovně 1 je < 2 v obou přepisech.

**Jinak NEROZHODNUTO** — například E_x kladné, ale pod 0,005;
smíšené přepisy nebo směry; leave-out nejednoznačný; nebo
hodnota uvnitř rozsahu G1lr. NEROZHODNUTO se nesmí dodatečně
převádět na potvrzení ani vyvrácení posunem prahu.

## Kontroly proti heterogenitě (stanoveno předem; popisné, verdikt nestanovují, kromě (d) výše)

- **Currier B samostatně:** E_x pro primární koncovky na
  testovacích trojicích s `$L = B` (model natrénovaný na všech
  datech, řez jen na testu). Pokud je reziduum jevem B, mají
  být E_x v B stejného řádu jako pooled, v A ≈ 0 (jako ve v2).
- **Sekce:** E_x se podle sekcí nerozebírá (příliš řídké);
  místo toho se uvádí leave-ending-out E_rest(x) i pro
  podmnožinu B a kontrola, že výsledek není tažen jednou
  sekcí (E_rest(x) na trojicích mimo největší sekci).
- **Pozice v řádku a odstavce:** E_x se nerozebírá podle
  pozice (příliš řídké); uvádí se jen, že hlavní E_x jsou
  počítány na všech řádcích včetně začátků (v2 ukázala
  E ≈ 0 na začátcích odstavců pro celkové E).
- **Nejčastější kombinace:** TOP leave-out z v2 se neopakuje;
  místo toho se uvádí, zda E_x přežije odstranění TOP10
  buněk (M, X, Y) s danou koncovkou z testu (popisně, pro
  nejsilnější koncovku úrovně 1).

## Co výsledek znamená a co ne (stanoveno předem)

- „NESENO KONCOVKOU X" znamená jen toto: prediktivní informace
  konce slova *i* o začátku slova *i+2* je soustředěna do trojic,
  jejichž slovo *i* končí na X. **Nerozlišuje** operátor od
  jazyka, formulí ani heterogenního generátoru: i koncovka
  s vysokým E_x může být jen korelátem časté formule nebo
  tématu. Znamená to, že další krok (dosah, vztah k r/l)
  má smysl cílit na X.
- „PLOŠNÉ" znamená: žádná jednotlivá koncovka reziduum
  nedominuje; reziduum je vlastností vazby jako celku.
  Nevylučuje, že jednotlivé koncovky přispívají různě silně.
- NEROZHODNUTO znamená, že data v tomto uspořádání nestačí
  na rozhodnutí mezi dominancí jedné koncovky a plošným
  rozložením.

## Omezení přiznaná předem

- Žádná folia nejsou dosud nevyužitá jako testovací; potvrzení
  je metodické, ne datové.
- Brána ≥20 zužuje test na častá prostřední slova; výsledek
  platí pro ně (~62 % trojic).
- Per-koncovkové E_x má větší šum než celkové E (menší n);
  prahy jsou proto přísné a verdikt „neseno" vyžaduje
  dominanci, ne jen významnost.
- Buněčný model je pro tuto otázku prakticky necitlivý
  (MDE > 0,030 ve v2); jeho výsledky se nesmí číst jako
  důkaz nepřítomnosti signálu u konkrétní koncovky.
- Heterogenní bigramový generátor a nejisté mezery
  netestovány (jako ve v2).
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- Úroveň 2 (X2) používá jen tilt model; buněčný model
  úrovně 2 se nepočítá (řídkost buněk), viz výše.
