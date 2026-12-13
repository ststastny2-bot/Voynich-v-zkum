# Lag-2 held-out test — předem stanovená kritéria

**Datum stanovení:** 12. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_lag2_heldout.py`. Uživatel (Stanislav) schválil tento krok
12. 12. 2026 jako odpověď na nabídku v `test-lag2.md` § „Další krok“.

**Východisko:** primární lag-2 test (`test-lag2.md`,
`test-lag2-kriteria.md`) dal těsný nerozhodný výsledek: L2 přebytek
podmíněné MI 0,0093 natu (ZL3b) / 0,0089 (IT2a), p = 0 v obou
přepisech, nad rozsahem 10 simulací G1lr (−0,0029 až +0,0043), ale
**pod** předem stanoveným prahem 0,01 — L2 formálně splněno není
a práh se zpětně nemění. Exploratorní dodatek
(`test-lag2-dodatek-kriteria.md`): po vrstvení podle sekce přebytek
0,0060 / 0,0064, tedy mezi mezemi dodatku — nerozhodnuto. Tento
test je předem registrované potvrzení na held-out foliích: jestli
konec slova *i* předpovídá začátek slova *i+2* i na foliích,
které model nikdy neviděl.

## Otázka

Přidá konec slova *i* prediktivní informaci o prvním znaku slova
*i+2* nad rámec toho, co dává samotné prostřední slovo *i+1* —
na **held-out** foliích? U čistého slovního bigramu s resetem na
začátku řádku (G1lr) je odpověď z definice ne: vše, co slovo *i*
říká o slovu *i+2*, prochází přes přesnou identitu slova *i+1*,
takže model s koncem slova *i* navíc by na nových foliích neměl
získat nic.

## Data a jednotky

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako
  `test_lag2.py` (kopie `parse_voynich` z
  `test_alternativni_vysvetleni.py`), ověřeno shodou počtu
  trojic s `lag2.json` (ZL3b 28 703, IT2a 28 177).
- Trojice tří po sobě jdoucích slov **uvnitř téhož řádku**.
- X = poslední znak slova *i*, M = přesné prostřední slovo *i+1*,
  Y = první znak slova *i+2*.
- Sekce podle `section_of(fnum)` z `test_karel_rl.py`
  (Herbal, Astronomická, Biologická, Kosmologická,
  Farmaceutická, Recepty, jiná).
- Currier `$L` podle stránky: značka `$L=A` / `$L=B` z hlavičky
  stránky v datech (IVTFF); stránky bez značky (astronomická
  folia 67–73, 65r/v, 57v, 116v aj.) tvoří vlastní vrstvu `?`.
  Primární dělení A/B je tedy `$L` podle stránky, ne staré
  rozsahové dělení (viz `kontrola-dat.md` §3.5).

## Held-out dělení (stanoveno předem, nebylo použito k ladění)

- Jednotkou splitu je **číslo folia** (obě strany folia spolu).
- Směr 1: trénink na **sudých** foliích, test na **lichých**.
- Směr 2: trénink na **lichých** foliích, test na **sudých**.
- Žádné folio není v jednom směru zároveň v tréninku i v testu.
  Parita byla zvolena před výpočtem pro vyváženost a proto, že
  s lag-2 výsledkem nijak nesouvisí (lag-2 počítal na celém
  korpusu); nebyla vybírána podle výsledku.

## Modely a metrika (stanoveny předem)

- **M0 (základ):** P(Y | M) — rozdělení prvního znaku slova *i+2*
  dané jen prostředním slovem. Trénováno jen na tréninkových
  trojicích.
- **M1 (rozšířený):** P(Y | M, X) — totéž plus konec slova *i*.
- Vyhlazování add-alpha, **alpha = 0,1** (stejná hodnota jako
  held-out testy v `test_srovnani_voynich_cgm38.py` a
  `test_alternativni_vysvetleni.py`; bez ladění).
  K = počet různých hodnot Y v tréninku.
- **Brána četnosti prostředního slova:** do testu vstupují jen
  trojice, jejichž prostřední slovo se jako prostřední vyskytuje
  **aspoň 20× v tréninkových trojicích** (stejný práh jako L2
  v primárním testu, ale počítaný jen z tréninku — žádný únik
  informace z testu). Díky bráně je prostřední slovo v testu
  vždy viděné v tréninku.
- **Backoff:** pro dvojici (M, X) neviděnou v tréninku se
  P1(Y | M, X) = P0(Y | M) pro danou trojici (příspěvek
  k ΔLL je pak 0). Podíl takových testovacích trojic se uvádí.
- **Primární metrika:** ΔLL na testovací trojici =
  mean[ log P1(y) − log P0(y) ] v natech na trojici, počítáno
  v každém směru zvlášť; **hlavní číslo je průměr obou směrů**.
  Kladné ΔLL = konec slova *i* pomáhá předpovídat začátek
  slova *i+2* na foliích, které model neviděl.

## Kontroly a nejistota (stanoveny předem)

- **Permutační nula:** v testovací sadě se X permutuje uvnitř
  vrstev stejného prostředního slova M (200 permutací, seed 42);
  ΔLL se přepočítá s natrénovanými modely. Uvádí se permutační
  průměr a maximum pro každý směr.
- **G1lr kontrola:** stejná procedura (jen sdružené ΔLL, bez
  vrstev podle `$L` — simulované řádky nenesou hlavičky stránek)
  na 5 simulovaných korpusech G1lr (ZL3b, seedy 0–4,
  `gen_bigram_word_model(..., line_reset=True)` z
  `test_alternativni_vysvetleni.py`). Uvádí se rozsah průměrných
  ΔLL přes 5 simulací. G1lr data ze své definice lag-2 reziduum
  nemají; procedura na nich nemá dávat kladné ΔLL.
- **Nejistota:** pro každý směr se uvádí průměrné ΔLL na testovací
  folio, směrodatná chyba přes testovací folia a přibližný
  95% interval (průměr ± 1,96 × SE). Jde o popisnou nejistotu,
  ne o další práh.
- **Sekundární (popisné, bez vlastních prahů):** ΔLL podle sekce,
  podle `$L` (A / B / ?) a podle (sekce × `$L`) tam, kde je
  testovacích trojic aspoň 200; přesnost argmax predikce
  (M1 vs. M0) na testu. Tyto řezy jen ukazují, kde případný
  zisk žije; verdikt nestanovují.

## Kritéria verdiktu (stanovená předem, nemění se zpětně)

Hlavní číslo v každém přepisu = průměr ΔLL přes oba směry.

- **POTVRZENO:** hlavní číslo **> 0,0030** natu na trojici
  **v obou přepisech** (ZL3b i IT2a) **a** ΔLL > 0 v každém
  ze 4 směrů (2 směry × 2 přepisy) **a** pozorované ΔLL
  v každém směru je **nad permutačním maximem** daného směru
  **a** hlavní číslo je **nad maximem průměrných ΔLL
  z 5 simulací G1lr**.
- **NEPOTVRZENO:** hlavní číslo **≤ 0 v obou přepisech**
  (konec slova *i* na held-out foliích nic nepřidává).
- **Jinak NEROZHODNUTO** — například kladné, ale ≤ 0,0030;
  smíšené směry nebo přepisy; nebo hodnota uvnitř rozsahu
  simulací G1lr.

**Proč právě 0,0030:** u lag-1 vazby byl held-out zisk zhruba
polovina MI přebytku (MI 0,1266 → held-out ΔLL +0,065 celý
korpus). Stejný poměr aplikovaný na L2 přebytek 0,0093 dává
očekávaných ~0,0047, pokud je reziduum reálné a homogenní.
Práh 0,0030 je pod touto orientační hodnotou, ale jasně nad
nulou a nad permutačním šumem; není volen podle výsledku,
protože výsledek v době stanovení neexistuje.

## Co výsledek znamená a co ne (stanoveno předem)

- Potvrzení znamená jen toto: na neviděných foliích nese konec
  slova *i* prediktivní informaci o začátku slova *i+2* nad
  rámec přesného prostředního slova. **Nerozlišuje** jazyk od
  nejazyka: delší závislost umí i syntax, i ustálené formule
  délky ≥3, i téma/heterogenita (vrstvení podle sekce a `$L`
  ji zachycuje jen částečně — uvnitř sekce a `$L` může
  heterogenita folií zůstat).
- Nepotvrzení G1lr **nedokazuje**; jen tento test ho nevyvrací.
  (Stejně jako u primárního testu: absence rezidua ≠ důkaz
  bigramového mechanismu.)
- Nerozhodnuto znamená, že data v tomto uspořádání nestačí
  na rozhodnutí, a nesmí se dodatečně převádět na potvrzení
  ani vyvrácení posunem prahu.

## Omezení přiznaná předem

- Paritní split míchá sekce v obou polovinách (to je záměr
  pro vyváženost), ale složení sekcí se mezi sudými a lichými
  folii může mírně lišit; řezy podle sekce to ukazují.
- Stránky bez značky `$L` (~30 stran) tvoří vlastní vrstvu `?`,
  neřadí se tiše do A.
- Brána ≥20 zužuje test na častá prostřední slova (v primárním
  testu ~62 % trojic); výsledek platí pro ně.
- Alpha = 0,1 je převzatá konvence týmu, ne optimalizovaná
  hodnota; citlivost na alpha se v tomto testu neprověřuje.
- G1lr simulace jsou homogenní přes celý korpus; heterogenní
  bigramový generátor (jiné přechody po sekcích) testován není.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
