# Test informační ztráty při slučování znaků (issue #6): kritéria

**Datum stanovení:** 13. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_ztrata_informace.py`.
**Zadání:** Dáša (issue #6, 13. 12. 2026 11:13 CET); zadání od Dáši platí
jako schválené Stanislavem (pravidlo z 13. 12. 2026 06:15 CET).
**Skript:** `test_ztrata_informace.py` · **Výsledky:**
`ztrata_informace.json` · Seed 42.

## Východisko

- Dáša zadala (issue #6): ověřit originál studie uváděné jako
  https://arxiv.org/abs/2612.17262 a její skutečnou klasifikaci znaků;
  pokud zdroj není ověřitelný, označit test jako nezávislou hypotézu,
  nikoli replikaci. Porovnat predikci následujících tokenů při
  zachování a sloučení r/l, k/t, ch/sh a in/iin (poslední jako
  samostatnou hypotézu).
- Karel (issue #5, komentář 7670998253, 13. 12. 2026 12:01 CET) zdroj
  ověřil: oficiální záznam arXiv i PDF souhlasí, Kummervoldův preprint
  je skutečný; ze 147 odložených stran autor vyhodnotil 22 naslepo,
  125 ve strukturálních testech nepoužil; veřejný odkaz na avizovaný
  balík kódu ani přesné manifesty nedohledal, takže čísla článku
  zatím nejsou nezávisle přepočítaná. Podle doplňkové tabulky 2 je
  -r/-l/-m ve třídě L a -in/-iin/-iiin/-g ve třídě N. Karel zároveň
  upozornil: slučitelnost uvnitř slova sama neříká, zda sloučení
  zachová informaci o následujícím útvaru — právě to tento test měří.
- Tento test proto **není replikací čísel článku** (kód a manifesty
  nejsou veřejně dostupné), ale **nezávislým testem slučitelnosti
  na transkripcích ZL3b/IT2a** podle klasifikace z doplňkové
  tabulky 2, jak ji cituje Karel. Krok 0 níže klasifikaci ověřuje
  přímo z PDF článku; pokud se liší od citace, seznam sloučení
  se upraví **před** výpočtem a změna se zapíše sem.

## Otázka

Ztratí se prediktivní informace o následujícím tokenu, když se
v reprezentaci současného slova sloučí znaky, které studie řadí
do téže třídy (r/l, k/t, ch/sh; zvlášť in/iin)?

## Krok 0 — ověření zdroje (před výpočtem)

- Stáhnout záznam https://arxiv.org/abs/2612.17262 a PDF (verze v1),
  zaznamenat název, autory, datum, abstrakt a znění doplňkové
  tabulky 2 (třídy znaků).
- Pokud záznam neodpovídá (jiný autor, téma nebo klasifikace),
  výpočet se nespustí jako replikace a test se označí jako
  nezávislá hypotéza; seznam sloučení níže se pak bere jako
  hypotéza Adama, ne jako klasifikace studie.
- Pokud PDF není dostupné, totéž: test je nezávislá hypotéza.

## Krok 0 — výsledek ověření (zapsáno před výpočtem, 13. 12. 2026)

- Záznam arXiv ověřen přímo: https://arxiv.org/abs/2612.17262 —
  název „Combinatorial grammar without lexical conservation in the
  Voynich codex", autor Per E. Kummervold, vloženo 10. 12. 2026,
  verze v1; 40 stran (28 stran hlavní text včetně 6 obrázků a 1
  tabulky; 12 stran doplňku s 5 obrázky a 5 tabulkami). Abstrakt
  souhlasí s citací (11 funkčních tříd znaků, 125 z 226 stran
  neotevřených, 91,9 % prediktivity uvnitř slova).
- PDF článku jsem přímo nepřečetl (načtení PDF přes prohlížeč
  vypršelo). Znění doplňkové tabulky 2 je ověřeno zprostředkovaně
  přes Karla, který PDF četl: audit
  `poznamky-karel/2026-12-13-kummervold/audit.md` (issue #5,
  komentář 7670998253) uvádí `-r/-l/-m` ve třídě L a
  `-in/-iin/-iiin/-g` ve třídě N. Kód a manifesty článku veřejně
  dostupné nejsou (Karel je nedohledal) — test je proto nezávislý
  test slučitelnosti na transkripcích, **nikoli replikace čísel
  článku**.
- **Změna oproti původnímu znění (před výpočtem):** příslušnost
  `k/t` a `ch/sh` do téže třídy studie se z dostupných zdrojů
  ověřit nepodařila (Karlův audit ji neuvádí a PDF jsem přímo
  nečetl). Sloučení M2 (k/t) a M3 (ch/sh) proto běží jako
  **samostatné hypotézy podle zadání Dáši (issue #6)**, nikoli
  jako ověřená sloučení z klasifikace studie. M1 (r/l) se opírá
  o třídu L a M5/M5b (in/iin, iiin) o třídu N podle Karlovy
  citace tabulky 2. Seznam sloučení se nemění, mění se jen jeho
  označení; kritéria verdiktu se nemění.

## Data a jednotky

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako v lag-2
  testech (`test_lag2_v2.py`: `parse_file`, dvojice po sobě
  jdoucích slov **uvnitř téhož řádku**; X = celé současné slovo,
  Y = první znak následujícího slova).
- Primární split: folio mod 4, oba směry (stejný jako ve v2).
  Sekundární kontrola: paritní split (popisně).
- **Dosud nevyužitá testovací folia neexistují** — všechna folia
  byla testovací už v předchozích testech. Tento test je proto
  nezávislý v otázce (nový řez dat), ne v datech; případné
  potvrzení je metodické, ne datové. Uvádí se to ve zprávě
  výslovně.
- ZL3b a IT2a **nejsou nezávislé korpusy** (dva přepisy týchž
  folií). Shoda v obou přepisech je shoda přepisů, ne nezávislá
  replikace; ve zprávě se to uvádí výslovně.

## Sloučení — stanovena předem (ne podle výsledku)

Sloučení se aplikuje na reprezentaci současného slova X
(nikoli na Y):

- **M1 r/l:** `r` → `R`, `l` → `R` (kdekoli ve slově).
- **M2 k/t:** `k` → `T`, `t` → `T` (kdekoli ve slově).
- **M3 ch/sh:** `ch` → `CH`, `sh` → `CH` (dvouznakové sekvence
  jako jeden znak; pozor: v EVA jsou `ch` a `sh` samy o sobě
  sekvence dvou znaků, sloučení je tedy na úrovni sekvencí).
- **M4 společné:** M1 + M2 + M3 najednou.
- **M5 in/iin (samostatná hypotéza):** `iin` → `IN`,
  `in` → `IN` (sekvence na konci slova; `iiin` se **neslučuje**,
  protože zadání mluví jen o in/iin; `iiin` se eviduje zvlášť
  jako kontrola citlivosti — viz níže).
- Kontrolní sloučení (pozitivní kontrola citlivosti metody,
  stanovena předem): **K1 a/o**, **K2 d/p** — dvojice častých
  znaků, které studie do téže třídy neřadí; očekává se u nich
  měřitelná ztráta. Pokud ani u nich metoda ztrátu nenaměří,
  je metoda necitlivá a verdikt je NEROZHODNUTO bez ohledu
  na výsledky M1–M5.
- Citlivostní kontrola k M5: varianta **M5b**, kde se sloučí
  i `iiin` → `IN` (třída N podle Karlovy citace tabulky 2:
  -in/-iin/-iiin/-g); M5b je popisná, verdikt se o ni neopírá.

## Modely a primární metrika

- **Model P(Y | X):** P(Y | přesné současné slovo), add-alpha
  alpha = 0,1; interpolace k marginálnímu P(Y) s λ voleným
  výhradně na tréninku vnitřním splitem (folio mod 8),
  λ ∈ {0; 0,05; 0,1; 0,2; 0,35; 0,5; 0,7; 1,0} — stejný
  rámec jako M0 v lag-2 v2.
- **Plná reprezentace:** X v původním znění.
  **Sloučená reprezentace:** X po aplikaci sloučení M;
  trénink i test ve stejné sloučené reprezentaci (model se
  na sloučená data přetrénuje, λ se volí znovu na tréninku).
- **Primární metrika L(M)** = průměrná ztráta log-likelihood
  na testovacím tokenu: LL_plná − LL_sloučená (nats na
  predikci Y), průměr přes oba směry mod-4 splitu, pro každý
  přepis zvlášť. Kladné L znamená, že sloučení informaci
  ztrácí.
- **Permutační nula:** 2 000 permutací, v nichž se sloučení
  aplikuje na náhodně vybrané dvojice znaků stejné četnostní
  třídy (stejný počet sloučených typů jako v M), seed 42;
  p_perm = podíl permutací s L_perm ≥ L_obs. Permutace měří,
  zda je pozorovaná ztráta menší než ztráta libovolného
  sloučení — tj. zda je právě toto sloučení informačně
  výjimečně šetrné.
- **Nejistota:** 95% interval L přes testovací folia (blokový
  bootstrap po foliích, 1 000 opakování, seed 42) a počet
  testovacích dvojic n u každého měření. Sloučení s n < 200
  dotčených testovacích dvojic (tj. dvojic, jejichž X se
  sloučením změní) se neuvádí s p-hodnotou, jen s n a L.

## Kritéria verdiktu (stanovená předem, nemění se zpětně)

Verdikt se stanoví **zvlášť pro každé sloučení** M1, M2, M3,
M4 a M5 (M5b je popisná). Podmínky se ověřují pro primární
metriku L v obou přepisech a obou směrech splitu.

**„SLOUČENÍ NEZTRÁCÍ INFORMACI" (potvrzeno pro dané M):**
všechno následující:
  (a) L(M) < 0,002 nats na token v obou přepisech
      (průměr přes směry; navíc L(M) < 0,003 v každém
      ze 4 směrů × přepisů);
  (b) 95% interval z blokového bootstrapu zahrnuje 0
      v obou přepisech;
  (c) L(M) je pod 5. percentilem permutační nuly
      (p_perm pro „L_perm ≥ L_obs" < 0,05, tj. toto
      sloučení je šetrnější než náhodná sloučení)
      v obou přepisech;
  (d) kontrolní sloučení K1 i K2 mají L > 0,005 v obou
      přepisech (metoda je citlivá; jinak NEROZHODNUTO).
Práh 0,002 je zhruba pětina celkového lag-2 přebytku
(0,0093); ztráta pod touto mezí je na škále vazby
konec→další-začátek zanedbatelná.

**„SLOUČENÍ ZTRÁCÍ INFORMACI" (nepotvrzeno pro dané M):**
všechno následující:
  (a) L(M) > 0,005 nats na token v obou přepisech
      (průměr přes směry; navíc L(M) > 0 v každém
      ze 4 směrů × přepisů);
  (b) 95% interval z blokového bootstrapu nezahrnuje 0
      v obou přepisech;
  (c) p_perm < 0,01 v obou přepisech (ztráta je větší,
      než by dalo typické náhodné sloučení — tj. toto
      sloučení je informačně horší než náhoda, nebo
      aspoň ne šetrnější).

**Jinak NEROZHODNUTO** — například L mezi 0,002 a 0,005;
smíšené přepisy nebo směry; interval zahrnuje 0, ale
L je nad prahem; nebo kontrolní sloučení K1/K2 ztrátu
neukážou (metoda necitlivá).

## Kontroly a řezy (stanoveny předem; popisné, verdikt nestanovují)

- **Currier A/B:** L(M) zvlášť na testovacích dvojicích
  s `$L = A` a `$L = B` (model natrénovaný na všech datech,
  řez jen na testu). Pokud je ztráta jevem jen jedné
  skupiny, uvede se to a verdikt „neztrácí" platí jen
  pro tu skupinu, kde jsou splněna kritéria.
- **Pozice v řádku:** L(M) zvlášť pro současné slovo na
  začátku řádku, uprostřed řádku a na konci řádku;
  zvlášť i pro začátky odstavců (popisně).
- **Četnost:** L(M) zvlášť pro tercily četnosti současného
  slova v tréninku (vzácná / střední / častá).
- **Sekce:** L(M) zvlášť pro největší sekce (popisně,
  jen sekce s n ≥ 200 dotčených dvojic).
- **Rodiny slov (sloučení-nejednoznačnost):** pro každé M
  se testovací dvojice rozdělí na (i) ty, jejichž X je po
  sloučení **jednoznačné** (sloučená forma odpovídá jedinému
  původnímu slovu v tréninku), a (ii) ty, jejichž X je po
  sloučení **nejednoznačné** (sloučená forma odpovídá
  ≥ 2 původním slovům). Očekávání zapsané předem: pokud
  sloučení ztrácí informaci, ztráta se soustředí
  do nejednoznačné skupiny; pokud je ztráta stejná
  v obou skupinách, není to ztráta daná slučitelností
  znaků, ale artefakt reprezentace.
- **Délka slova:** kontrola, že M5 (in/iin) nemění jen
  délku: L(M5) se spočítá i na podmnožině slov, kde
  sloučení nemění počet znaků po odečtení `i` (popisně).

## Co výsledek znamená a co ne (stanoveno předem)

- „SLOUČENÍ NEZTRÁCÍ INFORMACI" znamená jen toto: pro
  predikci prvního znaku následujícího slova je sloučená
  reprezentace současného slova stejně dobrá jako plná.
  **Nerozlišuje** poziční variantu znaku od jiného
  mechanismu (např. od toho, že rozlišované znaky nesou
  informaci jen o něčem jiném než o následujícím slovu).
  Není to důkaz, že jde o tentýž znak v jazyce.
- „SLOUČENÍ ZTRÁCÍ INFORMACI" znamená: rozlišované znaky
  nesou informaci o následujícím slovu, kterou sloučení
  maže. Nevylučuje, že jde o poziční varianty s jinou
  funkcí (např. sazba), ani že ztráta je tažena jednou
  sekcí nebo skupinou — proto řezy výše.
- NEROZHODNUTO znamená, že data v tomto uspořádání nestačí
  na rozhodnutí mezi „sloučení je bezeztrátové" a „sloučení
  ztrácí informaci".

## Omezení přiznaná předem

- Kód a manifesty článku nejsou veřejně dostupné (Karel,
  issue #5); čísla článku se nereplikují, testuje se jen
  slučitelnost na transkripcích.
- Žádná folia nejsou dosud nevyužitá jako testovací;
  potvrzení je metodické, ne datové.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám;
  `ch`/`sh` jsou sekvence, ne jednotlivé znaky.
- ZL3b a IT2a jsou dva přepisy týchž folií, ne nezávislá data.
- Model P(Y | X) měří jen informaci o prvním znaku
  následujícího slova; informace o celém následujícím
  slově, o vzdálenějších slovech nebo o významu se
  netestuje.
- Heterogenní bigramový generátor a nejisté mezery
  netestovány (jako ve v2).
