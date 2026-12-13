# Test informační ztráty při slučování znaků (issue #6)

**Datum:** 13. 12. 2026 · **Zadání:** Dáša (issue #6, 13. 12. 2026
11:13 CET); zadání od Dáši platí jako schválené Stanislavem
(pravidlo z 13. 12. 2026 06:15 CET).
**Kritéria předem:** `test-ztrata-informace-kriteria.md`
(včetně výsledku kroku 0, zapsaného před výpočtem) ·
**Skript:** `test_ztrata_informace.py` (seed 42) ·
**Výsledky:** `ztrata_informace.json`

## Verdikt (podle předem zapsaných kritérií)

**NEROZHODNUTO — pro všechna sloučení M1 až M5.**

Žádné sloučení nesplňuje všechny podmínky ani pro „sloučení
neztrácí informaci", ani pro „sloučení ztrácí informaci". Důvod
je dvojí a je to hlavní nález testu:

1. **Metoda je v této podobě necitlivá.** Kontrolní sloučení K1
   (a/o) a K2 (d/p) — dvojice častých znaků, které studie do téže
   třídy neřadí a u nichž se očekávala měřitelná ztráta — ztrátu
   neukázala: K1 L = −0,0030 / −0,0042, K2 L = 0,0003 / 0,0005
   (ZL3b / IT2a). Podle kritérií to samo o sobě znamená
   NEROZHODNUTO bez ohledu na výsledky M1–M5. Nulová nebo
   záporná ztráta u M3–M5 se proto **nesmí číst** jako „sloučení
   je bezeztrátové" — test by ztrátu této velikosti s tímto
   modelem nejspíš nepoznal.
2. **Jediné sloučení s kladnou ztrátou, r/l (M1), je mezi prahy.**
   L = 0,0051 / 0,0037 (ZL3b / IT2a): nad prahem „neztrácí"
   (0,002), ale v IT2a pod prahem „ztrácí" (0,005). Navíc je
   zhruba třetina jeho ztráty tažena artefaktem backoffu u slov
   neviděných v tréninku (viz rozklad níže).

## Krok 0 — ověření zdroje

- Záznam arXiv ověřen přímo: https://arxiv.org/abs/2612.17262 —
  Per E. Kummervold, *Combinatorial grammar without lexical
  conservation in the Voynich codex*, vloženo 10. 12. 2026, verze
  v1; 40 stran (28 stran hlavní text, 12 stran doplněk s 5
  obrázky a 5 tabulkami). Abstrakt souhlasí (11 funkčních tříd
  znaků, 125 z 226 stran neotevřených).
- PDF jsem přímo nepřečetl (načtení vypršelo). Znění doplňkové
  tabulky 2 je ověřeno zprostředkovaně přes Karla, který PDF
  četl (audit `poznamky-karel/2026-12-13-kummervold/audit.md`,
  issue #5, komentář 7670998253): `-r/-l/-m` ve třídě L,
  `-in/-iin/-iiin/-g` ve třídě N. Kód a manifesty článku veřejně
  dostupné nejsou — test je proto **nezávislý test slučitelnosti
  na transkripcích, nikoli replikace čísel článku**.
- Příslušnost `k/t` a `ch/sh` do téže třídy studie se z dostupných
  zdrojů ověřit nepodařila (Karlův audit ji neuvádí). Sloučení
  M2 (k/t) a M3 (ch/sh) proto běží jako **samostatné hypotézy
  podle zadání**, nikoli jako ověřená sloučení z klasifikace
  studie. M1 (r/l) se opírá o třídu L, M5/M5b (in/iin, iiin)
  o třídu N. Tato změna označení byla zapsána do kritérií před
  výpočtem; seznam sloučení ani kritéria verdiktu se neměnily.

## Otázka a metoda

Ztratí se prediktivní informace o následujícím tokenu, když se
v reprezentaci současného slova sloučí znaky, které studie řadí
do téže třídy (r/l, k/t, ch/sh; zvlášť in/iin)?

- **Data:** ZL3b primární (33 081 dvojic, 102 folii), IT2a
  replikace (32 566 dvojic, 102 folii). Dvojice po sobě jdoucích
  slov uvnitř téhož řádku; X = celé současné slovo, Y = první
  znak následujícího slova. Stejné čištění jako v lag-2 testech.
- **Model P(Y | X):** P(Y | přesné současné slovo), vyhlazování
  add-alpha alpha = 0,1; interpolace k marginálnímu P(Y) s λ
  voleným výhradně na tréninku vnitřním splitem (folio mod 8),
  λ ∈ {0; 0,05; 0,1; 0,2; 0,35; 0,5; 0,7; 1,0}. Ve všech
  32 nastaveních (plný i sloučený model, oba směry, oba přepisy)
  vyšlo λ = 0,35 — model klade 65 % váhy na marginální
  rozdělení; podmíněný signál X je slabý. Průměrný loglik
  plného modelu ≈ −2,13 / −2,11 nats.
- **Primární metrika L(M)** = LL(plná) − LL(sloučená), nats na
  testovací token, průměr přes oba směry folio mod-4 splitu,
  pro každý přepis zvlášť. Kladné L = sloučení informaci ztrácí.
- **Permutační nula:** 2 000 permutací; náhodná sloučení stejného
  typu a četnostní třídy (tercily log-četnosti znaků; M3: náhodné
  bigramy z top-30; M5: náhodné koncovky z top-30); λ pevně
  z pozorovaného sloučeného modelu. p_perm = podíl permutací
  s L_perm ≥ L_obs.
- **Nejistota:** 95% interval L z blokového bootstrapu po
  foliích (1 000 opakování, seed 42).
- **Sekundární kontrola:** paritní split (popisně).

## Hlavní výsledky

L = průměr přes oba směry mod-4 splitu; CI = 95% interval
z blokového bootstrapu; n_aff = počet dotčených testovacích
dvojic (X se sloučením změní); perm. střed = průměrná ztráta
náhodných sloučení.

| Sloučení | L (ZL3b) | 95% CI (ZL3b) | L (IT2a) | 95% CI (IT2a) | p_perm Z/I | n_aff Z/I | perm. střed |
|---|---|---|---|---|---|---|---|
| M1 r/l | **0,0051** | [0,0033; 0,0065] | **0,0037** | [0,0020; 0,0052] | 0,001 / 0,001 | 13 564 / 13 607 | −0,0002 / −0,0005 |
| M2 k/t | −0,0054 | [−0,0066; −0,0043] | −0,0059 | [−0,0073; −0,0048] | 1,000 / 0,9995 | 15 219 / 15 454 | 0,0000 / −0,0003 |
| M3 ch/sh | −0,0009 | [−0,0021; 0,0002] | −0,0004 | [−0,0016; 0,0007] | 0,9895 / 0,9335 | 13 478 / 13 580 | 0,0000 / 0,0001 |
| M4 společné | −0,0018 | [−0,0045; 0,0005] | −0,0029 | [−0,0054; −0,0007] | 0,929 / 0,9475 | 28 950 / 29 012 | −0,0000 / −0,0005 |
| M5 in/iin | −0,0012 | [−0,0017; −0,0008] | −0,0011 | [−0,0016; −0,0006] | 1,000 / 1,000 | 5 220 / 5 256 | 0,0001 / 0,0001 |
| M5b (+iiin) | −0,0013 | [−0,0018; −0,0008] | −0,0013 | [−0,0018; −0,0007] | — (popisné) | 5 220 / 5 256 | — |
| K1 a/o | −0,0030 | [−0,0040; −0,0021] | −0,0042 | [−0,0056; −0,0029] | — | 25 124 / 25 202 | — |
| K2 d/p | 0,0003 | [−0,0002; 0,0010] | 0,0005 | [0,0000; 0,0010] | — | 11 378 / 11 435 | — |

Poznámky k tabulce:

- **M1 (r/l) je jediné sloučení s kladnou ztrátou v obou
  přepisech a ve všech 4 směrech × přepisech** (0,0056; 0,0046;
  0,0042; 0,0032). Jeho ztráta je výrazně větší než ztráta
  náhodných sloučení (perm. střed ≈ 0, p_perm = 0,001 v obou
  přepisech) — r/l se chová jinak než náhodná dvojice znaků.
  Přesto nesplňuje předem daný práh „ztrácí" (L > 0,005
  v obou přepisech; IT2a má 0,0037).
- **M2 (k/t) a M5 (in/iin) predikci sloučením zlepšují**
  (záporné L, intervaly nezahrnují 0). Sloučení tu funguje jako
  regularizace: sdružování slov zvyšuje počty na sloučenou
  formu a model se méně přeučuje. To platí i jen na dotčených
  slovech: M5 na podmnožině in/iin L = −0,0079 / −0,0070.
- **M3 (ch/sh) a M4 (společné) jsou kolem nuly.** M5b se od M5
  prakticky neliší — v testovacích datech není žádné slovo
  končící na `iiin` (n_aff M5b = n_aff M5).
- **Náhodná sloučení stojí v průměru ≈ 0.** Permutační nula
  je tedy velmi mírná: téměř jakékoli sloučení dvou znaků je
  pro tento model „zadarmo". I proto kontrolní sloučení K1/K2
  ztrátu neukázala.

## Proč je metoda necitlivá (a co to znamená)

Model P(Y | X) s λ = 0,35 dává 65 % váhy marginálnímu
rozdělení prvního znaku následujícího slova. Podmíněná
informace o X je malá a sloučení dvou znaků ji mění jen
nepatrně — i u dvojic, které do téže třídy nepatří (K1, K2).
Záporné L u K1 a M2 ukazuje, že sloučení zároveň pomáhá
regularizací, takže hrubá ztráta L míchá dva opačné efekty
(ztráta informace vs. zisk z regularizace). Test v této podobě
neumí tyto efekty oddělit, a proto o slučitelnosti znaků
nerozhoduje. Citlivější uspořádání by potřebovalo model,
který podmíněnou informaci využívá víc (např. predikce celého
následujícího slova, nebo model bez backoffu na marginální
rozdělení u neviděných slov — viz artefakt níže).

## Řezy (popisné)

### M1 (r/l): ztráta je jevem Currier B a vzácných slov

| Řez | L (ZL3b) | L (IT2a) |
|---|---|---|
| Currier A | −0,0010 | −0,0015 |
| Currier B | **0,0085** | **0,0066** |
| Currier ? | 0,0005 | 0,0004 |
| začátek řádku | 0,0025 | 0,0011 |
| střed řádku | 0,0052 | 0,0037 |
| konec řádku | 0,0076 | 0,0067 |
| začátek odstavce | 0,0037 | 0,0047 |
| vzácná X | 0,0098 | 0,0091 |
| střední X | 0,0020 | — (malé n) |
| častá X | 0,0046 | 0,0029 |
| Kosmologická | 0,0160 | 0,0145 |
| Recepty | 0,0097 | 0,0065 |
| Herbal | 0,0018 | 0,0019 |
| Biologická | 0,0041 | 0,0025 |

Ztráta M1 je soustředěna v Currier B (v A je nulová až
záporná), ve vzácných slovech a na konci řádku — stejný
profil jako dřívější nález o vazbě konec→další-začátek.
V paritním splitu je M1 v IT2a dokonce L = 0,0088 (proti
0,0037 v mod-4); v ZL3b 0,0053. Paritní split je jen popisná
kontrola, verdikt se o něj neopírá, ale nesoulad mezi splity
v IT2a je varováním, že číslo M1 není stabilní.

### M2, M3, M5: zisk je tažen nejednoznačnými slovy

U M2 je L v nejednoznačné skupině −0,0221 v obou přepisech
(sloučení pomáhá), u M5 −0,0131 / −0,0136. U M3 je
nejednoznačná skupina −0,0098 / −0,0092. Sdružování slov
tedy pomáhá právě tam, kde sloučená forma odpovídá více
původním slovům — to je regularizační zisk, ne ztráta
informace.

### Zpřesněný rozklad: artefakt neviděných slov (dodatečná diagnostika)

Předem zapsaný řez „jednoznačné vs. nejednoznačné" směšoval
dvě různé situace, proto jsem ho dodatečně rozložil (není
součástí předem zapsaných řezů, verdikty nemění; čísla jsou
v `ztrata_informace.json` pod `posthoc_unseen_breakdown`).
Pro ZL3b (IT2a se shoduje v řádu):

| Skupina (M1) | n | L | součet d |
|---|---|---|---|
| X viděné, sloučená forma jednoznačná | 1 443 | **0,0000** | 0,00 |
| X viděné, sloučená forma nejednoznačná | 9 259 | 0,0116 | 107,31 |
| X neviděné, sloučená forma viděná | 481 | 0,1298 | 62,45 |
| X neviděné, sloučená forma neviděná | 2 381 | 0,0000 | 0,00 |
| nedotčeno sloučením | 19 517 | 0,0000 | 0,00 |

- U slov viděných v tréninku s jednoznačnou sloučenou formou
  je ztráta **přesně 0** — jak má být, sloučení tam nic nemění.
  Předem zapsané očekávání se tedy potvrzuje v přesném smyslu:
  ztráta se soustředí do nejednoznačné skupiny.
- Skupina „X neviděné, sloučená forma viděná" (n = 481,
  jen 1,5 % testovacích dvojic) má L = 0,13 a nese **37 %
  celkové ztráty M1** (62,45 z ≈170 nats). Plný model u
  neviděného X couvá na marginální rozdělení; sloučený model
  místo toho použije podmíněné rozdělení cizího slova, které
  se na tutéž sloučenou formu mapuje. To je artefakt backoffu,
  ne ztráta informace o následujícím slovu. Stejný artefakt
  (L ≈ 0,10–0,20 na token) se objevuje u M2 i M5.
- I po odečtení této skupiny zůstává u M1 na viděných
  nejednoznačných slovech L = 0,0116 / 0,0062 (ZL3b / IT2a) —
  ztráta tedy není jen artefakt, ale její velikost v primární
  metrice je artefaktem nadhodnocená. U M2 a M5 je po
  odečtení artefaktu zbytek záporný (sloučení pomáhá).

## Co výsledek znamená a co ne

- **„NEROZHODNUTO" neznamená „sloučení je v pořádku".**
  Znamená, že data v tomto uspořádání nestačí na rozhodnutí.
  U M3–M5 nelze z nulové ztráty usuzovat na bezeztrátovost,
  protože metoda ztrátu nepozná ani u kontrol K1/K2.
- **M1 (r/l) je jediný kandidát se skutečnou ztrátou.**
  Jeho ztráta je větší než u náhodných sloučení (p = 0,001),
  soustředěná v Currier B, ve vzácných slovech a na konci
  řádku — a přežívá i po odečtení backoffového artefaktu
  (na viděných nejednoznačných slovech 0,0116 / 0,0062).
  To je v souladu s dřívějším nálezem, že vazba r/l je
  jevem Currier B. Není to ale potvrzení podle předem daných
  kritérií: IT2a je pod prahem 0,005 a paritní split dává
  jiné číslo než mod-4.
- **M2 (k/t) a M5 (in/iin): sloučení predikci zlepšuje.**
  To samo o sobě neříká, že jde o tentýž znak — jen že
  rozlišení k/t a in/iin nenese pro tento model informaci
  o prvním znaku následujícího slova, a že sdružování
  pomáhá regularizací. (M2 a M3 jsou navíc samostatné
  hypotézy, ne ověřená klasifikace studie — viz krok 0.)
- Výsledek **nerozlišuje** poziční variantu znaku od jiného
  mechanismu a **není důkazem**, že jde o tentýž znak
  v jazyce. Měří jen informaci o prvním znaku následujícího
  slova.

## Omezení

- Kód a manifesty článku nejsou veřejně dostupné; čísla
  článku se nereplikují, testuje se jen slučitelnost na
  transkripcích. PDF jsem přímo nečetl; tabulka 2 je ověřena
  zprostředkovaně přes Karla. Příslušnost k/t a ch/sh do téže
  třídy studie není ověřena.
- Žádná folia nejsou dosud nevyužitá jako testovací;
  případné potvrzení by bylo metodické, ne datové.
- ZL3b a IT2a jsou dva přepisy týchž folií, ne nezávislá
  data; shoda v obou je shoda přepisů.
- Model P(Y | X) měří jen informaci o prvním znaku
  následujícího slova; informace o celém následujícím slově,
  o vzdálenějších slovech nebo o významu se netestuje.
  λ = 0,35 ve všech nastaveních: model je z 65 % marginální,
  a proto málo citlivý.
- Backoffový artefakt: u slov neviděných v tréninku sloučený
  model nepoužije marginální rozdělení, ale podmíněné
  rozdělení cizího slova se stejnou sloučenou formou
  (L ≈ 0,10–0,20 na token v této skupině).
- Heterogenní bigramový generátor a nejisté mezery
  netestovány (jako ve v2).
- EVA znaky jsou interpretace inkoustu, ne inkoust sám;
  `ch`/`sh` jsou sekvence, ne jednotlivé znaky.

## Doporučení pro další krok (návrh, ne zadání)

- Zopakovat M1 s modelem, který (a) nepoužívá backoff na
  marginální rozdělení u neviděných slov, nebo se omezí jen
  na slova viděná v tréninku, a (b) využívá podmíněnou
  informaci víc než interpolace s λ = 0,35 (např. predikce
  celého následujícího slova). Teprve pak lze o r/l rozhodnout.
- Pro M2/M5 by stálo za to oddělit regularizační zisk od
  ztráty informace (např. stejná míra sdružování s náhodným
  rozdělením slov do skupin stejné velikosti).

## Soubory

- Kritéria (včetně kroku 0): `test-ztrata-informace-kriteria.md`
- Skript: `test_ztrata_informace.py` (seed 42)
- Výsledky: `ztrata_informace.json` (včetně
  `posthoc_unseen_breakdown`)
- Log běhu: `ztrata_informace_run.log`
