# Lag-2 test v2 (přepracovaný) — předem stanovená kritéria

**Datum stanovení:** 12. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_lag2_v2.py` a `test_lag2_v2_kalibrace.py`.
**Zadání:** Dáša, předáno Stanislavem 12. 12. 2026, jako reakce na
`test-lag2-heldout.md`.
**Skripty:** `test_lag2_v2.py`, `test_lag2_v2_kalibrace.py` ·
**Výsledky:** `lag2_v2.json`, `lag2_v2_kalibrace.json` · Seed 42.

## Východisko

- Primární test (`test-lag2.md`): L2 přebytek podmíněné MI
  0,0093 natu (ZL3b) / 0,0089 (IT2a), p = 0 v obou přepisech,
  nad rozsahem 10 simulací G1lr (−0,0029 až +0,0043), ale **pod**
  předem stanoveným prahem 0,01 — nerozhodnuto. Po vrstvení podle
  sekce 0,0060 / 0,0064.
- Held-out v1 (`test-lag2-heldout.md`): absolutní ΔLL −0,2204 /
  −0,2228, verdikt podle tehdejších kritérií NEPOTVRZENO, ale test
  byl **miskalibrovaný**: permutační nula i G1lr ≈ −0,23 až −0,25,
  penalizace za přeučení ~0,22 (asi 25× hledaný signál). Přebytek
  nad permutačním průměrem byl přitom kladný ve všech 4 směrech
  (+0,0087 až +0,0169, průměr +0,0134) — post-hoc stopa, ne verdikt.
- Cíl v2 (Dáša): ne potvrdit vazbu za každou cenu, ale vytvořit
  dostatečně citlivou metodu, která o její existenci umožní
  rozhodnout. Proto je v2 navržena tak, aby verdikt
  NEPOTVRZENO byl možný jen tehdy, když kalibrace prokáže, že
  metoda signál velikosti ~0,009 natu vidět umí.

## Otázka

Přidá konec slova *i* prediktivní informaci o prvním znaku slova
*i+2* nad rámec přesného prostředního slova *i+1* na held-out
foliích, měřeno citlivou, kalibrovanou metrikou?

## Data a jednotky

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako
  `test_lag2.py` / `test_lag2_heldout.py`.
- Trojice tří po sobě jdoucích slov **uvnitř téhož řádku**,
  navíc s metadaty: pozice slova *i* v řádku (0-based),
  příznak, že řádek začíná odstavec (`@P0` v hlavičce řádku),
  sekce podle `section_of(fnum)`, Currier `$L` podle stránky
  (A / B / `?`).
- X = poslední znak slova *i*, M = přesné prostřední slovo *i+1*,
  Y = první znak slova *i+2*.
- Brána četnosti prostředního slova: jen trojice, jejichž
  prostřední slovo se jako prostřední vyskytuje **aspoň 20×
  v tréninkových trojicích** (stejný práh jako dřív, počítaný
  jen z tréninku — žádný únik informace z testu).

## Held-out dělení — a poctivé konstatování o „nových" foliích

- **Primární split v2: modulo 4 čísla folia.** Směr 1: trénink
  folia ≡ 0, 1 (mod 4), test folia ≡ 2, 3 (mod 4). Směr 2:
  naopak. Jednotkou splitu je číslo folia (obě strany spolu).
  Split byl zvolen před výpočtem pro vyváženost napříč sekcemi
  (počty trojic na čtvrtinu: ZL3b 7 573 / 6 023 / 7 373 / 7 734)
  a proto, že se liší od paritního splitu v1.
- **Sekundární split: parita (jako ve v1), nová metrika** —
  jen jako kontrola konzistence, ne jako nezávislé potvrzení.
- **Dosud nevyužitá testovací folia neexistují.** Všechna
  folia (102 s trojicemi) byla ve v1 v jednom směru testovací
  a v primárním testu byla analyzována všechna. Proto v2
  **nelze označit za plně nezávislé potvrzení**: nové je
  rozdělení folií a nová je metrika, data jsou táž. Ve zprávě
  se to uvádí výslovně a verdikt POTVRZENO se čte jako
  „potvrzeno novou metodikou na týchž datech", ne jako
  potvrzení na dosud neviděných datech.

## Modely a primární metrika (stanoveny předem)

- **M0 (základ):** P(Y | M), add-alpha vyhlazování alpha = 0,1.
- **M1_raw:** P(Y | M, X), add-alpha alpha = 0,1.
- **M1_λ (buněčný rozšířený model):** interpolace
  P1_λ(Y | M, X) = (1 − λ)·P0(Y | M) + λ·P1_raw(Y | M, X);
  pro dvojici (M, X) neviděnou v tréninku je P1_λ = P0
  (příspěvek k ΔLL je 0; podíl backoffu se uvádí).
- **M1g_γ (tilt model, úspornější):** P1g(Y | M, X) ∝
  P0(Y | M) · t(X, Y)^γ, kde t(X, Y) = (O(X,Y) + 1) /
  (E(X,Y) + 1) je poměr pozorovaného počtu trojic
  s daným (X, Y) k počtu očekávanému podle M0 v tréninku
  (sečteno přes všechna M — sdílený parametr přes
  prostřední slova, proto mnohem méně parametrů než
  buněčný model). γ ∈ {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0}.
  Pro Y neviděné v tréninku je příspěvek tilt modelu 0
  (vzácné, < 1 % trojic). Oba modely se vyhodnocují
  stejnou metrikou E a stejnými prahy; tilt model byl
  přidán před hlavním během na základě kalibrace
  (syntetická data, nezávisle na reálném výsledku):
  buněčný model s λ ≈ 0,1 tlumí signál přibližně
  faktorem (2λ − λ²), takže injektovaná CMI 0,009 dává
  jen E ≈ 0,0017 a metoda by signál této velikosti
  nemohla zachytit.
- **Volba λ a γ výhradně na tréninkových datech:** mřížka
  λ ∈ {0; 0,05; 0,1; 0,2; 0,35; 0,5; 0,7; 1,0} pro buněčný
  model, γ ∈ {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0} pro tilt
  model. Uvnitř tréninkových folií se provede vnitřní split
  podle (číslo folia mod 8) < 4 vs. ≥ 4 (oba směry); pro každý
  parametr se spočítá ΔLL na vnitřním testu a zvolí se
  parametr s nejvyšším vnitřním ΔLL (průměr obou vnitřních
  směrů). Testovací data se při volbě nepoužijí. Zvolené
  hodnoty se uvádí pro každý směr a model.
- **Primární metrika E (přebytek ΔLL nad permutační nulou):**
  ΔLL_obs = mean[log P1_λ(y) − log P0(y)] na testovacích
  trojicích; permutační nula: X se permutuje uvnitř vrstev
  stejného prostředního slova M v testovací sadě,
  **2 000 permutací**, seed 42, modely natrénované (λ pevné);
  E = ΔLL_obs − průměr permutovaných ΔLL.
  **Hlavní číslo** = průměr E přes oba směry primárního
  (mod-4) splitu, pro každý přepis zvlášť.
- **Významnost:** p_perm = podíl permutací s ΔLL_perm ≥ ΔLL_obs
  (na směr; rozlišení 1/2000 = 0,0005). Dále se uvádí
  směrodatná odchylka permutačního rozdělení a 95% interval
  ΔLL přes testovací folia (průměr ± 1,96 × SE, popisně).
- Sekundárně se uvádí i absolutní ΔLL_obs a přesnost argmax
  predikce M0 vs. M1_λ (popisně, bez prahů).

## Kalibrace a citlivost (stanovena předem)

Kalibrační skript `test_lag2_v2_kalibrace.py` běží **nezávisle
na reálném výsledku v2** (používá jen odhady rozdělení
P(M), P(X|M), P(Y|M) ze ZL3b a syntetická data):

- **Nulová simulace (β = 0):** trojice generované z P(M)·P(X|M)·
  P(Y|M) — žádná lag-2 vazba z konstrukce. 10 replikátů.
  Očekává se E ≈ 0 a míra falešně pozitivních verdiktů
  podle kritérií níže ≈ nominální.
- **Injekce vazby:** P_β(Y | M, X) ∝ P(Y|M)·exp(β·1[Y = cíl(X)]),
  kde cíl(X) je předem pevně dané zobrazení koncovky na
  preferovaný počáteční znak (stejné pro všechny replikáty).
  Populační podmíněná MI I(X;Y|M) této konstrukce se spočítá
  přesně z rozdělení (bez výběrové chyby) **na prostředních
  slovech s četností ≥ 20** (tam, kde platí brána testu)
  a β se volí tak, aby cílové hodnoty byly **0,003 / 0,006 /
  0,009 / 0,015 / 0,030 natu**. Generování vzorkuje M z plného
  rozdělení (včetně řídkých prostředních slov), aby brána ≥20
  v tréninku působila stejně jako u reálných dat a velikosti
  testovacích sad odpovídaly. Syntetickým trojicím se přiřadí
  metadata (folio, sekce, `$L`) převzorkovaná z reálných
  trojic, aby split a velikosti odpovídaly reálným. 10
  replikátů na úroveň, na každém běží celá procedura v2
  (vnitřní volba λ/γ, mod-4 split, 500 permutací na replikát
  — méně než u reálných dat, protože jde o odhad síly, ne
  o p-hodnotu; uvádí se to).
- **MDE (minimální detekovatelný efekt):** nejmenší injektovaná
  úroveň, na které aspoň **8 z 10 replikátů** splní
  detekční podmínku replikátu (E_průměr > 0,005 **a**
  p_perm < 0,01 v obou směrech; p_perm z 500 permutací,
  rozlišení 0,002). Detekce replikátu se počítá
  **kombinovaně**: replikát je detekován, pokud podmínku
  splní buněčný **nebo** tilt model. Uvádí se i MDE
  pro každý model zvlášť a míra falešně pozitivních
  verdiktů kombinovaného pravidla na nulové úrovni (β = 0).
  MDE se uvádí jako interval mezi poslední
  nedetekovanou a první detekovanou úrovní, pokud 0,009 není
  detekována, MDE > 0,009.
- **G1lr kontrola:** stejná procedura v2 (vnitřní volba λ/γ,
  mod-4 split, 2 000 permutací) na 5 simulovaných korpusech
  G1lr (ZL3b, seedy 0–4, `gen_bigram_word_model(...,
  line_reset=True)`). G1lr data ze své definice lag-2 reziduum
  nemají; E má být ≈ 0. Uvádí se rozsah E_průměr přes 5 simulací,
  pro každý model zvlášť.

## Kritéria verdiktu (stanovená předem, nemění se zpětně)

Hlavní číslo v každém přepisu a modelu = průměr E přes oba
směry primárního mod-4 splitu. Podmínky se ověřují pro každý
model zvlášť; **POTVRZENO** stačí splnit pro **jeden** z modelů
(buněčný nebo tilt), protože modely jsou dvě parametrizace
téže otázky a kalibrace měří míru falešně pozitivních
verdiktů pro toto kombinované pravidlo na nulových datech.

- **POTVRZENO** (pro daný model): hlavní číslo **> 0,005**
  natu **v obou přepisech** (ZL3b i IT2a) **a** E > 0 v každém
  ze 4 buněk (2 směry × 2 přepisy) **a** p_perm < 0,01
  v každé buňce **a** hlavní číslo je **nad maximem E_průměr
  z 5 simulací G1lr** (pro tentýž model) **a** kalibrace
  prokazuje **MDE ≤ 0,009** pro kombinované pravidlo
  (metoda signál velikosti 0,009 zachytí s ≥80% silou).
- **NEPOTVRZENO:** hlavní číslo **≤ 0 v obou přepisech**
  **pro oba modely** **a zároveň** MDE ≤ 0,009
  (metoda by signál velikosti 0,009 viděla, ale nevidí ho)
  **a** hlavní číslo není nad maximem G1lr ani u jednoho
  modelu. To je jediná cesta k NEPOTVRZENO — metoda musí
  nejdřív prokázat citlivost.
- **Jinak NEROZHODNUTO** — například hlavní číslo kladné,
  ale ≤ 0,005; smíšené směry nebo přepisy; MDE > 0,009
  (metoda je necitlivá, takže ani E ≈ 0 nic nerozhoduje);
  nebo hodnota uvnitř rozsahu G1lr.

**Proč právě 0,005:** post-hoc přebytek v1 byl +0,0134
(průměr 4 směrů, nemodelovaná metrika) a původní L2 přebytek
0,0093. Práh 0,005 je zhruba polovina post-hoc signálu a
řádově nad permutačním šumem (ověří se z permutační SD);
není volen podle výsledku v2, protože ten v době stanovení
neexistuje.

## Struktura rukopisu (stanoveno předem; popisné, verdikt nestanovují)

Pro každý řez se uvádí n testovacích trojic, E, p_perm
(2 000 permutací, kde n ≥ 200; u menších n jen E a n,
bez p-hodnoty) a zvolené λ (z hlavního modelu, nepřevybírá
se na řezu, pokud není uvedeno jinak):

- **Currier A / B samostatně:** procedura v2 omezená na
  trojice s `$L = A`, resp. `$L = B` (trénink i test jen
  z dané vrstvy, mod-4 split uvnitř vrstvy).
- **Sekce samostatně:** E podle sekce (Herbal, Astronomická,
  Biologická, Kosmologická, Farmaceutická, Recepty) na
  testovacích trojicích hlavního modelu; dále kontrola:
  permutace X uvnitř vrstev (M, sekce) — pokud E při této
  přísnější nule zmizí, je reziduum slučitelné
  s heterogenitou sekcí.
- **Pozice v řádku:** E podle pozice slova *i* (0, 1, 2, ≥3).
- **Hranice odstavců:** E pro trojice z řádků začínajících
  odstavec (`@P0`) vs. ostatní řádky.
- **Koncentrace do TOP kombinací:** (i) E po odstranění
  TOP10 a TOP20 nejčastějších buněk (M, X, Y) — tedy
  kombinací prostřední slovo + koncovka + počáteční znak —
  z tréninku i testu (model se přetrénuje, λ se zvolí znovu
  uvnitř tréninku); uvádí se podíl odstraněných testovacích
  trojic. (Poznámka zapsaná před hlavním výpočtem: původně
  navržené TOP10/TOP20 přesných trojic (a, b, c) se ve smoke
  testu ukázaly jako prázdné — nejčastější přesná trojice
  má jen ~10–20 výskytů v celém korpusu, takže z ~7 000
  testovacích trojic odstranily 0–6; test by nic
  nerozhodoval. Proto se TOP počítá z buněk (M, X, Y),
  které mají stovky výskytů. Pro kontrolu se navíc uvádí
  i odstranění přesných TOP trojic jako popisný údaj.)
  (ii) Koncentrace příspěvků: podíl celkového E
  nesený 1 % a 5 % testovacích trojic s největším
  příspěvkem k ΔLL, a navíc podíl z kladné části
  (součet příspěvků TOP trojic / součet všech kladných
  příspěvků). Předem: pokud 1 % trojic nese > 50 %
  celkového E, označí se vazba jako **koncentrovaná**,
  ne jako plošná. Protože celkový součet může být malý
  a poměr pak nestabilní (> 1), počítá se stejná
  koncentrace i na simulacích G1lr jako srovnání:
  koncentrace nad úrovní G1lr je teprve známkou
  specifické koncentrace, ne těžkého chvostu ΔLL
  jako takového.
- **Lokální opakování slov:** E po odstranění trojic,
  v nichž se některé slovo opakuje (a = b, b = c, a = c).

## Alternativní vysvětlení (stanoveno předem)

Každé se buď otestuje níže, nebo se poctivě označí
jako neotestované s důvodem:

- **Mechanické opisování (bigramový generátor):** G1lr
  kontrola (viz Kalibrace). Pokud E_reálné > max G1lr,
  čistý homogenní bigramový generátor reziduum nevysvětluje.
  Heterogenní bigramový generátor (jiné přechody po sekcích)
  se netestuje — není k dispozici jeho implementace;
  označí se jako neotestovaný.
- **Ustálené tříslovné formule:** TOP10/TOP20 leave-out
  a koncentrace příspěvků (viz Struktura). Pokud E po
  odstranění TOP20 klesne na ≤ 0, je reziduum slučitelné
  s několika ustálenými formulemi.
- **Tematická příbuznost slov:** řezy podle sekce a
  přísnější permutační nula uvnitř (M, sekce). Pokud E
  zmizí při permutaci uvnitř (M, sekce), je reziduum
  slučitelné s tematickou/sekční heterogenitou.
- **Nejisté mezery a rozdíly mezi transkripcemi:**
  srovnání ZL3b vs. IT2a na týchž lokusech — podíl trojic
  shodných v obou přepisech a E spočítané jen na shodných
  trojicích (lokus = stránka + pořadí řádku na stránce +
  pozice; shoda vyžaduje stejná všechna tři slova).
  Rozhodující interpretace tohoto testu vyžaduje shodu
  lokusů ≥ 90 %; pokud je shoda nižší (což naznačují
  dřívější údaje o shodě řádků ~46 %), uvádí se E na
  shodných trojicích jen jako **popisná** podmnožinová
  analýza a test se neoznačuje za provedený ve smyslu
  rozhodujícího testu transkripčního artefaktu.
  Samostatný test nejistých mezer (EVA značky nejistoty)
  se neprovádí — čištění je v obou přepisech stejné
  a značky nejistoty se při čištění odstraňují; označí
  se jako neotestované.
- **Lokální opakování slov:** viz Struktura (odstranění
  trojic s opakováním).

## Co výsledek znamená a co ne (stanoveno předem)

- POTVRZENO znamená jen toto: na held-out foliích nese konec
  slova *i* prediktivní informaci o začátku slova *i+2* nad
  rámec přesného prostředního slova, měřeno citlivou
  kalibrovanou metrikou. **Nerozlišuje** jazyk od nejazyka:
  delší závislost umí i syntax, i ustálené formule délky ≥3,
  i téma/heterogenita (řezy ji zachycují jen částečně).
- NEPOTVRZENO (podle výše uvedených podmínek včetně MDE)
  znamená: signál velikosti ~0,009 natu v datech není, nebo
  je menší než MDE. G1lr to **nedokazuje**; jen tento test
  ho nevyvrací.
- NEROZHODNUTO znamená, že data v tomto uspořádání nestačí
  na rozhodnutí, a nesmí se dodatečně převádět na potvrzení
  ani vyvrácení posunem prahu.

## Omezení přiznaná předem

- Žádná folia nejsou dosud nevyužitá jako testovací (viz
  výše); potvrzení je metodické, ne datové.
- Brána ≥20 zužuje test na častá prostřední slova; výsledek
  platí pro ně (v celém korpusu 227 / 224 slov, ~62 % trojic).
- Kalibrační injekce je syntetická konstrukce s jedním
  preferovaným Y na X; skutečná vazba může mít jiný tvar
  (např. rozprostřenou přes více Y), takže MDE je odhad
  citlivosti pro tento tvar, ne univerzální mez.
- Kalibrační replikáty používají 500 permutací (odhad síly),
  reálná data 2 000 (p-hodnota).
- Heterogenní bigramový generátor a nejisté mezery
  netestovány (viz Alternativy).
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
