# Lag-2 test v2 (přepracovaný) — citlivá metoda, kalibrace a held-out výsledek

**Datum:** 12. 12. 2026 · **Kritéria předem:** `test-lag2-v2-kriteria.md`
**Skripty:** `test_lag2_v2.py`, `test_lag2_v2_kalibrace.py` ·
**Výsledky:** `lag2_v2.json`, `lag2_v2_kalibrace.json` ·
Seed 42, 2 000 permutací (reálná data), 500 permutací (kalibrační replikáty)

## Otázka

Primární test (`test-lag2.md`) našel L2 přebytek podmíněné MI
0,0093 natu (ZL3b) / 0,0089 (IT2a) — těsně pod prahem 0,01,
nerozhodnuto. Held-out v1 (`test-lag2-heldout.md`) pak selhal
na kalibraci: absolutní ΔLL −0,22, ale permutační nula i G1lr
≈ −0,23 až −0,25, penalizace za přeučení ~0,22 (25× signál).
V2 podle zadání Dáši (12. 12. 2026) proto: (1) kalibruje metodu
na syntetických datech s injektovanou vazbou a stanoví MDE,
(2) odstraňuje přeučení interpolací a druhým, úspornějším
modelem, s primární metrikou = přebytek ΔLL nad permutační
nulou, (3) rozebírá strukturu rukopisu, (4) testuje
alternativní vysvětlení, (5) ověřuje na held-out foliích
v obou přepisech.

## Metoda ve zkratce

- Trojice tří po sobě jdoucích slov uvnitř řádku; X = poslední
  znak slova *i*, M = přesné prostřední slovo, Y = první znak
  slova *i+2*. Brána: M s četností ≥ 20 v tréninku.
  ZL3b: 28 703 trojic, IT2a: 28 177; testovacích (eligible)
  na směr ~6 800–7 500.
- **M0:** P(Y | M). **M1-cell:** P(Y | M, X) interpolovaná
  k M0 s λ ∈ {0; 0,05; 0,1; 0,2; 0,35; 0,5; 0,7; 1,0}.
  **M1-tilt:** P(Y | M, X) ∝ P0(Y | M) · t(X,Y)^γ, kde
  t(X,Y) je poměr pozorovaného a M0-očekávaného počtu
  (X, Y) v tréninku, sdílený přes všechna M;
  γ ∈ {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0}. Parametr se
  volí výhradně na tréninku (vnitřní split podle
  folio mod 8, oba směry).
- **Primární split:** folio mod 4 (trénink 0,1 / test 2,3
  a naopak). Sekundární: parita (jako ve v1, nová metrika).
- **Primární metrika E** = ΔLL_obs − průměr 2 000 permutací
  X uvnitř vrstev stejného M v testu. Hlavní číslo = průměr
  E přes oba směry mod-4 splitu, pro každý přepis a model.
- **Dosud nevyužitá testovací folia neexistují** — všechna
  folia byla testovací už ve v1. V2 je proto nezávislá
  v metodice (nový split, nová metrika), ne v datech;
  to je v kritériích uvedeno výslovně.

## 1. Kalibrace a citlivost

Syntetické trojice z P(M)·P(X|M)·P_β(Y|M,X), kde
P_β(Y|M,X) ∝ P(Y|M)·exp(β·1[Y = cíl(X)]), cíl(X) pevné
zobrazení (seed 7, viz `lag2_v2_kalibrace.json`). Populační
CMI spočítána přesně z rozdělení na prostředních slovech
≥ 20. Metadata (folio, sekce, `$L`) převzorkována
z reálných trojic. 10 replikátů na úroveň, celá procedura v2.

| Injektovaná CMI | β | detekce cell | detekce tilt | detekce kombinovaně | tilt E (průměr 10 rep.) |
|---|---|---|---|---|---|
| 0,000 (nula) | 0,00 | 0/10 | 0/10 | **0/10** | −0,0001 |
| 0,003 | 1,33 | 0/10 | 0/10 | **0/10** | 0,0016 |
| 0,006 | 1,76 | 0/10 | 0/10 | **0/10** | 0,0038 |
| 0,009 | 2,07 | 0/10 | 8/10 | **8/10** | 0,0060 |
| 0,015 | 2,53 | 0/10 | 10/10 | **10/10** | 0,0113 |
| 0,030 | 3,34 | 2/10 | 10/10 | **10/10** | 0,0318 |

- **MDE (kombinované pravidlo): 0,009** (první úroveň
  s ≥ 8/10 detekcemi; předchozí 0,006: 0/10).
  **MDE tilt: 0,009. MDE cell: > 0,030** — buněčný model
  nedosáhne 8/10 detekcí ani při injektované CMI 0,030
  (jeho E je tam jen ~0,004). Buněčný model je pro tuto
  otázku prakticky necitlivý a jeho výsledky se nesmí číst
  jako důkaz nepřítomnosti signálu.
- **Falešně pozitivní míra** kombinovaného pravidla na
  nulových datech: **0/10**.
- Tilt E je zhruba 0,6–1,0× injektovaná CMI (0,003 → 0,0016;
  0,006 → 0,0038; 0,009 → 0,0060; 0,015 → 0,0113;
  0,030 → 0,0318). Orientační převod pro reálná data
  (post-hoc, ne verdikt): tilt E ≈ 0,0025 odpovídá
  injektované CMI ≈ 0,004.
- Omezení kalibrace: MDE platí pro tento tvar injekce
  (jeden preferovaný Y na X, náhodné zobrazení). Skutečná
  vazba jiného tvaru může být snáze či hůře detekovatelná;
  β potřebné pro danou CMI závisí na tom, jak časté jsou
  cílové znaky zobrazení.

## 2. Hlavní výsledek (held-out, mod-4 split)

E = přebytek ΔLL nad permutační nulou, v natech na trojici.
p_perm z 2 000 permutací.

| Přepis / model | směr 1 (trén. 0,1 → test 2,3) | směr 2 (trén. 2,3 → test 0,1) | **hlavní číslo (průměr E)** |
|---|---|---|---|
| ZL3b cell (λ 0,2 / 0,1) | E 0,0044, p 0,0005, n 7 513 | E 0,0021, p 0,0035, n 7 119 | **0,0033** |
| ZL3b tilt (γ 0,25 / 0,5) | E 0,0017, p 0,0000, n 7 513 | E 0,0029, p 0,0000, n 7 119 | **0,0023** |
| IT2a cell (λ 0,1 / 0,1) | E 0,0008, p 0,1440, n 7 090 | E 0,0003, p 0,3585, n 6 764 | **0,0006** |
| IT2a tilt (γ 0,25 / 0,5) | E 0,0017, p 0,0000, n 7 090 | E 0,0038, p 0,0000, n 6 764 | **0,0027** |

- Sekundární paritní split (nová metrika, stará partition):
  cell 0,0014 (ZL3b) / 0,0007 (IT2a); tilt 0,0028 / 0,0030.
  Stejný obrázek jako primární split.
- Absolutní ΔLL (popisně): cell 0,0055 / 0,0044 (ZL3b),
  0,0036 / 0,0034 (IT2a); tilt 0,0029 / 0,0053 (ZL3b),
  0,0035 / 0,0045 (IT2a). 95% intervaly ΔLL přes folia
  neobsahují nulu ani v jednom směru (např. ZL3b cell
  [0,0016; 0,0094] a [0,0008; 0,0080]).
- Přesnost argmax predikce: M0 vs. M1 se prakticky neliší
  (ZL3b cell 0,295 / 0,294; tilt 0,295 / 0,296 a 0,296 / 0,294;
  IT2a obdobně). Prediktivní zisk je v log-likelihood,
  ne v přesnosti prvního tipu.
- Backoff (dvojice (M, X) neviděná v tréninku): 2,9–3,2 %
  testovacích trojic.
- **G1lr kontrola** (5 simulací, stejná procedura):
  cell E_průměr −0,0013 až +0,0010 (průměr 0,0001);
  tilt −0,0001 až +0,0009 (průměr 0,0003). Reálná data
  leží nad maximem G1lr u obou modelů (cell ZL3b 0,0033
  > 0,0010; tilt 0,0023 / 0,0027 > 0,0009).

## Verdikt podle předem stanovených kritérií

**NEROZHODNUTO.**

- POTVRZENO by vyžadovalo hlavní číslo > 0,005 v obou
  přepisech pro aspoň jeden model, E > 0 a p_perm < 0,01
  ve všech 4 buňkách, nad maximem G1lr a MDE ≤ 0,009.
  Tilt splňuje vše kromě prahu 0,005 (0,0023 / 0,0027);
  cell nesplňuje práh ani významnost v IT2a (p 0,14 / 0,36).
  Práh se zpětně nemění.
- NEPOTVRZENO by vyžadovalo hlavní číslo ≤ 0 v obou
  přepisech pro oba modely. E je kladné ve všech
  8 buňkách (2 směry × 2 přepisy × 2 modely, tj.
  4 buňky na model) — podmínka splněna není.
- Stav se tedy proti `test-lag2.md` posunul takto:
  malý přebytek je nyní **statisticky robustní**
  (tilt: p < 0,0005 ve všech 4 buňkách, shodný
  v obou přepisech i obou splitech, nad G1lr),
  ale **pod předem stanoveným prahem potvrzení**.
  Původní „těsně pod prahem, nerozhodnuto" zůstává
  v platnosti — jen je teď podloženo kalibrovanou
  metodou, která signál velikosti 0,009 zachytit umí
  (MDE 0,009) a přesto ho v této velikosti nenašla.

## 3. Struktura rukopisu

Vše E na pooled testovacích trojicích primárního splitu
(popisné, verdikt nestanovují).

- **Currier A / B samostatně** (trénink i test jen
  z dané vrstvy, mod-4): tilt A ≈ 0,0000 v obou přepisech
  (ZL3b: −0,0000 / −0,0003, γ zvoleno 0,0; IT2a: −0,0000 /
  0,0000) vs. tilt B 0,0011 (ZL3b) / 0,0020 (IT2a).
  Cell A: ZL3b 0,0011 (směry −0,0017 / +0,0040, p 0,75 /
  0,13), IT2a −0,0009; cell B: 0,0025 / 0,0017.
  Malý tilt signál je v podstatě **jev Currier B**;
  v A ho tilt model vůbec nenachází.
- **Sekce** (tilt, ZL3b / IT2a): Herbal 0,0007 / 0,0007,
  Astronomická 0,0015 / 0,0022, Biologická 0,0019 / 0,0020,
  Kosmologická 0,0016 / −0,0002, Farmaceutická 0,0008 / 0,0030,
  Recepty 0,0012 / 0,0016. Žádná sekce nedominuje; signál
  je rozptýlený. Cell v IT2a je v Herbalu, Astronomické
  a Receptech záporný — další známka necitlivosti
  buněčného modelu.
- **Přísnější permutační nula uvnitř (M, sekce)** mění E
  jen v třetím desetinném místě (např. ZL3b tilt Herbal
  0,0007 → 0,0007; Biologická 0,0019 → 0,0019) — sekční
  heterogenita reziduum nevysvětluje.
- **Pozice slova *i* v řádku** (cell ZL3b): pos 0: 0,0052
  (n 2 146), pos 1: 0,0036, pos 2: 0,0024, pos ≥3: 0,0027.
  Tilt je plošší (0,0022 / 0,0017 / 0,0002 / 0,0022).
  Žádný dramatický gradient; mírně vyšší hodnota na
  začátku řádku u cell modelu je popisná.
- **Hranice odstavců:** trojice z řádků začínajících
  odstavec (`@P0`, n ≈ 505–526) mají E ≈ 0 nebo záporné
  (cell ZL3b 0,0009, IT2a −0,0044; tilt −0,0014 / −0,0004),
  zatímco ostatní řádky 0,0033 / 0,0007 (cell) a
  0,0024 / 0,0027 (tilt). Reziduum nežije na začátcích
  odstavců, ale v běžných řádcích.
- **Koncentrace:** TOP 1 % testovacích trojic podle
  příspěvku k ΔLL nese 22 % kladné části u cell
  (ZL3b 0,2225; IT2a 0,2243) a 10 % u tilt (0,1023 /
  0,0997). Stejná čísla na G1lr: cell 0,22–0,24,
  tilt 0,12–0,17. Koncentrace je tedy **obecný těžký
  chvost ΔLL, ne specifická vlastnost** reálných dat.
  (Podíl z celkového součtu je nestabilní — u G1lr
  vychází i 10,5 nebo −12,0, protože celkový součet
  je tam ≈ 0; proto se hodnotí podíl z kladné části
  se srovnáním s G1lr.)

## 4. Alternativní vysvětlení

- **Mechanické opisování (homogenní bigramový generátor
  G1lr):** nevysvětluje. E na G1lr je ≈ 0 u obou modelů
  (rozsah −0,0013 až +0,0010 cell; −0,0001 až +0,0009
  tilt), reálná data jsou nad tím. Heterogenní bigramový
  generátor (jiné přechody po sekcích) **netestován** —
  není k dispozici implementace; zůstává otevřený.
  (Přísná permutace uvnitř (M, sekce) ale sekční
  heterogenitu jako vysvětlení nepodpořila.)
- **Ustálené tříslovné formule:** TOP leave-out
  (odstranění TOP10 / TOP20 buněk (M, X, Y) z tréninku
  i testu, model přetrénován, parametr zvolen znovu):
  E po odstranění **roste**, ne klesá — cell ZL3b
  0,0033 → 0,0094 (TOP10) → 0,0174 (TOP20); IT2a cell
  0,0006 → 0,0069 → 0,0102; tilt ZL3b 0,0023 → 0,0030 →
  0,0048; IT2a tilt 0,0027 → 0,0033 → 0,0042. Vše
  v obou směrech a obou přepisech, monotónně. Nejčastější
  buňky tedy signál **ředí, nenesou ho** — reziduum
  nežije v nejčastějších kombinacích. (Kontrola:
  odstranění TOP10 přesných trojic (a, b, c) odstraní
  jen 0–2 testovací trojice a E se nemění — přesné
  trojice jsou příliš řídké, než aby formule tohoto
  typu šly takto testovat.)
- **Tematická příbuznost / sekční heterogenita:**
  viz §3 — řezy podle sekce jsou plošné a přísná
  permutace uvnitř (M, sekce) E prakticky nemění.
  Jako vysvětlení rezidua **nepodpořeno**.
- **Nejisté mezery a rozdíly mezi transkripcemi:**
  shoda trojic na týchž lokusech je jen **60,6 %**
  (16 710 z 27 566 společných lokusů) — pod hranicí
  90 % z kritérií, takže test na shodných trojicích je
  jen **popisný**, ne rozhodující. Na shodných trojicích:
  cell E 0,0015 (ZL3b) / 0,0006 (IT2a), tilt E 0,0016 /
  0,0016 — stejný řád jako na všech datech, ale s p
  u cell 0,20–0,28 (nevýznamné) a u tilt 0,000–0,003.
  Transkripční artefakt jako jediné vysvětlení to
  nepodporuje, ale ani nevylučuje — shoda je příliš
  nízká na rozhodující test. Samostatný test nejistých
  mezer **neproveden** (značky nejistoty se při čištění
  odstraňují stejně v obou přepisech).
- **Lokální opakování slov:** po odstranění trojic
  s opakovaným slovem (a = b, b = c, a = c; 411–442
  testovacích trojic) E prakticky nezměněno — cell
  0,0029 / 0,0009, tilt 0,0022 / 0,0028 (proti
  0,0033 / 0,0006 a 0,0023 / 0,0027). Lokální opakování
  reziduum nevysvětluje.

## Interpretace (odděleně od faktů)

Fakt je jen toto: na held-out foliích nese konec slova *i*
malou, ale permutačně robustní a v obou přepisech shodnou
prediktivní informaci o začátku slova *i+2* nad rámec
přesného prostředního slova, když se informace sdílí přes
prostřední slova (tilt model, E ≈ 0,0025 natu); buněčný
model tutéž informaci pro řídkost buněk vidět neumí
(MDE > 0,030). Signál je v podstatě jevem Currier B,
rozptýleným přes sekce, mimo začátky odstavců, a nežije
v nejčastějších kombinacích — jejich odstranění ho
zesiluje. Kalibrační převod (orientační) odpovídá
podmíněné MI ≈ 0,004, tedy asi polovině původního
L2 přebytku 0,0093; zbytek původního přebytku je
buď specifický pro prostřední slovo (tilt ho nezachytí),
nebo heterogenita, kterou permutace uvnitř M neodstraní.

To G1lr jako *úplný* mechanismus mírně oslabuje (G1lr
dává E ≈ 0, reálná data 0,0025), ale podle vlastních
předem daných kritérií ho to nevyvrací — práh 0,005
nebyl splněn. A stejně jako dřív: ani potvrzení by
nerozlišilo jazyk od formulí v dlouhém chvostu, tématu
nebo heterogenního generátoru.

## Omezení

- Žádná folia nejsou dosud nevyužitá jako testovací;
  potvrzení by bylo metodické, ne datové.
- Brána ≥20 zužuje test na častá prostřední slova
  (227 / 224 slov, ~62 % trojic v celém korpusu);
  výsledek platí pro ně.
- MDE platí pro jeden tvar injekce (jeden preferovaný
  Y na X, náhodné zobrazení); skutečná vazba jiného
  tvaru může mít jinou detekovatelnost.
- Kalibrační replikáty používají 500 permutací
  (odhad síly), reálná data 2 000 (p-hodnota).
- Heterogenní bigramový generátor a nejisté mezery
  netestovány (viz §4).
- Shoda transkripcí je jen 60,6 % trojic na společných
  lokusech — transkripční artefakt nelze rozhodujícím
  testem vyloučit.
- Práh 0,005 byl stanoven podle škály post-hoc přebytku
  v1 (+0,0134 u nemodelovaného modelu); na škále
  interpolovaných modelů je přísnější, než se při
  stanovení předpokládalo. To je konstatování, ne
  dodatečná změna — práh se neměnil.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- Technická poznámka: surové trojice se do
  `lag2_v2.json` neukládají (velikost souboru);
  čísla tím nejsou dotčena. Skript byl po běhu
  opraven, aby je neukládal ani při opakování.

## Další krok (stručně, nespouští se)

Pokud tým bude chtít pokračovat: (a) dosah rezidua —
je tilt signál nesen konkrétními koncovkami (r/l a další
kandidáti na kontextové operátory), nebo je plošný přes
všechny koncovky? (b) heterogenní bigramový generátor
(jiné přechody po sekcích / foliích) jako kontrola, která
dosud chybí. Obojí vyžaduje nová předem registrovaná
kritéria.
