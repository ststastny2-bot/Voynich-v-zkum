> Aktualizace 31. 12. 2026: pro další syntetické kontroly platí [opravená pravidla revize 2](../poznamky-dasa/2026-12-31-ordinalita-oprava-pravidel.md). Níže zachovaný návrh a pilot z 30. 12. jsou historická verze. Revize 2 sjednocuje společný směr, chybějící podporu, tři pozice, 999 permutací a práh 0,01; nepředstavuje uzamčení finálního testu.

# Návrh citlivějšího rozhodovacího kritéria ordinality i/e — 30. 12. 2026

**Zadání:** Dáša, #12 komentář 8232081647 (30. 12. 2026, Standa schválil
pokračování a jednotný atlas): připravit návrh citlivějšího rozhodovacího
kritéria a požadovaných syntetických kontrol; atlas §5.3.
**Stav: návrh kritéria ověřený pouze na syntetických kontrolách, nikoli test,
nikoli předregistrace, nikoli výsledek o Voynichovi.** Žádný inferenční běh
na Voynichovi neproběhl; 80 hodnoticích folií nedotčeno. Tento návrh nic
nemění na auditu proveditelnosti ani na jeho verdiktu.

## 1. Proč je potřeba nové kritérium (FAKT z auditu)

Audit proveditelnosti (`poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.md`,
§8.3) ukázal, že původně navržené kritérium — „ordinální model vyhrává
v blokové predikční log-loss nad neordinálním" — není kalibrované:
za nulového modelu (žádný efekt) vyhrává ordinální model v 79–86 % případů,
skoro stejně často jako za silné ordinality (80–85 %). Důvod je úspornost:
ordinální model má o parametr méně a při n3 = 9 (i) / 18–19 (e) se šum
vejde do jeho výhody. Srovnání navíc nerozliší ordinální strukturu od
pozičního zkreslení: délka může růst s pozicí v řádku, aniž by šlo
o stupňování významu.

Nové kritérium proto musí splnit tři věci najednou: (a) měřit přímo
monotónnost včetně prostřední délky 2, ne jen výhodu úspornějšího modelu;
(b) být kalibrováno permutací, aby za nuly hlásilo „podpořeno" jen
v ~5 % případů; (c) odolat pozičnímu zkreslení.

## 2. Navržené kritérium (NÁVRH)

**Primární statistika.** Pro předem zvolený binární kontextový rys X
(např. následující jistý token z předem dané rodiny; přesný rys se zamkne
v protokolu, ne v tomto návrhu) a délky k = 1, 2, 3 nechť p_k je podíl
výskytů s X = 1 mezi výskyty délky k v 19 společných přesných rámcích
(definice rámce podle auditu §6, R1–R9). Monotónnostní kontrast:

> T_mono = max( min(p2 − p1, p3 − p2), min(p1 − p2, p2 − p3) )

Směr (rostoucí/klesající) je volný — hypotéza ordinality směr nepředpovídá.
Rozhodující je prostřední délka: T_mono je kladné, jen když p2 leží mezi
p1 a p3 (v rámci šumu); nemonotónní uspořádání (např. 0,35 / 0,65 / 0,50)
dává T_mono záporné. Tím se kritérium liší od pouhého trendu p3 − p1,
který by nemonotónní alternativu neodlišil.

**Poziční stratifikace.** T_mono se počítá zvlášť v pozičních vrstvách
(primárně: začátek / prostředek / konec řádku; v pilotních simulacích
níže zjednodušeno na konec řádku ano/ne) a skládá se váženým průměrem
podle počtu výskytů ve vrstvě. Permutační nulové rozdělení se získá
mícháním délek uvnitř buněk rámec × pozice. Tím se poziční zkreslení
odstraní z testu, ne až z interpretace.

**Kalibrace a rozhodovací pravidlo (návrh k uzamčení).** Pro rodinu
a přepis zvlášť, B = 999 permutací:

1. p_hodnota = (1 + #{T_perm ≥ T_obs}) / (1 + B), jednostranná.
2. PODPOŘENO-ordinální vyžaduje: p ≤ 0,01 v obou přepisech (ZL3b i IT2a)
   **a** stejný směr monotónnosti v obou přepisech.
3. NEPODPOŘENO vyžaduje: p > 0,05 v obou přepisech, nebo opačný směr
   v přepisech.
4. Jinak NEROZHODNUTO.
5. Před jakýmkoli během na datech musí projít syntetické kontroly
   v §3 s branami v §4; jinak se kritérium nepoužije.

Rodina i a e se posuzují odděleně; sloučení přepisů ani rodin se nepřipouští.

## 3. Syntetické kontroly (FAKT ze simulací)

**Design.** Délky na rámec jsou přesné počty z auditu §2 (ZL3b): i 8 rámců
(n1/n2/n3 celkem 99/276/9), e 11 rámců (193/242/18). Délky v rámci jsou
pevný design; generuje se jen binární rys X a pozice v řádku
(P(konec řádku) = 0,30). Scénáře P(X=1 | délka 1/2/3):
H-0 nulový (0,50/0,50/0,50); H-O ordinální silný (0,35/0,50/0,65),
střední (0,40/0,50/0,60), slabý (0,45/0,50/0,55); H-C neordinální
(0,35/0,65/0,50); H-P poziční (délka i X závisí jen na pozici:
trojité přednostně na konec řádku, X = 1 s pravděpodobností 0,85
na konci a 0,15 jinde). 150 opakování na scénář, 99 permutací na
opakování, práh p ≤ 0,05, seed 20261230. Uvádím podíl opakování,
v nichž kritérium „vystřelilo" (falešně pozitivní podíl u H-0/H-C/H-P,
sílu u H-O).

| scénář | i: nestratifikováno | i: stratifikováno | e: nestratifikováno | e: stratifikováno |
|---|---:|---:|---:|---:|
| H-0 (nula) | 0,07 | 0,09 | 0,05 | 0,03 |
| H-O silný | 0,55 | 0,44 | 0,79 | 0,66 |
| H-O střední | 0,35 | 0,31 | 0,46 | 0,33 |
| H-O slabý | 0,10 | 0,09 | 0,11 | 0,08 |
| H-C (kategorie) | 0,10 | 0,09 | 0,02 | 0,03 |
| H-P (pozice) | **0,98** | **0,02** | **1,00** | **0,05** |

Medián T_mono: H-0 ≈ 0,00; H-O silný +0,10 (i) / +0,12 (e);
H-C −0,15 (i) / −0,14 (e); H-P nestratifikováno +0,26 (i) / +0,29 (e),
stratifikováno 0,00 v obou rodinách.

**Čtení výsledků (ÚVAHA podložená čísly):**

- **Kalibrace pod nulou drží.** Za H-0 vystřelí kritérium v 3–9 %
  případů (Monte-Carlo chyba při 150 opakováních je ±0,02–0,04) —
  proti 79–86 % u starého srovnání log-loss. Permutační kalibrace
  funguje.
- **Neordinální alternativa se za ordinální nezaměňuje.** Za H-C je
  podíl vystřelení 2–10 %, tedy na úrovni nuly; medián T_mono je
  záporný (−0,14 až −0,15). Prostřední délka v kritériu dělá svou práci.
- **Poziční zkreslení je reálné a stratifikace ho odstraní.**
  Nestratifikovaná verze vystřelí za H-P v 98–100 % případů —
  to je přímý důkaz, že bez poziční kontroly by test hlásil ordinalitu
  i tam, kde délku řídí jen pozice v řádku. Stratifikovaná verze
  vystřelí za H-P jen ve 2–5 % případů.
- **Síla je na 19 foliích pod branou 80 %.** I za silné ordinality
  dosahuje stratifikovaná verze síly jen 44 % (i) a 66 % (e);
  za střední 31 % resp. 33 %. Stratifikace stojí část síly
  (proti 55 % resp. 79 % nestratifikovaně) — to je cena za to,
  že test neodmítne poziční alternativu. Slabý ordinální efekt
  (rozdíl 0,10 mezi krajními délkami) je na 19 foliích prakticky
  neviditelný (8–11 %).

## 4. Brány pro přijetí kritéria (NÁVRH)

Kritérium se smí použít v potvrzujícím testu, jen když na syntetických
kontrolách při přesných počtech dané rodiny platí:

1. H-0: falešně pozitivních ≤ 10 % (nominálně 5 %; tolerováno Monte-Carlo
   kolísání při 150 opakováních).
2. H-C: falešně pozitivních ≤ 10 % — kritérium nesmí prohlásit kategorie
   za stupně.
3. H-P: stratifikovaná verze ≤ 10 %, a zároveň nestratifikovaná verze
   prokazatelně vystřelí (důkaz, že kontrola má co zachytit).
4. H-O silný: síla ≥ 80 % — **tato brána na 19 foliích NENÍ splněna**
   (i 44 %, e 66 % stratifikovaně).

**Důsledek (FAKT ze simulací):** ani s kalibrovaným kritériem není
potvrzující test ordinality na 19 kalibračních foliích proveditelný —
síla je pod branou i za silného efektu. Kritérium je navrženo a
ověřeno k uzamčení pro budoucí běh na větších datech (80 hodnoticích
folií, samostatný protokol a schválení), ne k běhu na 19 foliích.
Na 19 foliích zůstává přípustná nejvýše exploratorní kalibrace rodiny e
podle auditu §8.2, bez inferenčního verdiktu.

## 5. Co je třeba zamknout před případným testem (NÁVRH)

1. Přesný binární rys X (jeden primární; kandidáti: rodina následujícího
   jistého tokenu, rodina předchozího jistého tokenu — podle Karlova
   seznamu rysů; žádné vybírání rysu podle dat).
2. Poziční vrstvy (začátek / prostředek / konec řádku podle definice
   auditu R4) a váhy stratifikace.
3. Rámce: 19 společných přesných rámců z auditu §2 pro kalibraci;
   pro běh na 80 foliích nový, předem zamčený inventář rámců.
4. Počet permutací B = 999 a prahy z §2 (0,01 / 0,05, shoda přepisů
   a směru).
5. Brány z §4 přepočítané na počtech budoucího vzorku — síla se musí
   ověřit znovu na nových počtech, ne převzít z 19 folií.

## Přílohy

- `poznamky-adam/navrh-citlivejsiho-kriteria-ordinality-2026-12-30.md`
  (tento návrh)
- `poznamky-adam/navrh-kriteria-ordinality-2026-12-30.py` (simulace;
  pouze syntetická data, seed 20261230, běh ~1 minuta)
- `poznamky-adam/navrh-kriteria-ordinality-2026-12-30.json` (všechna čísla)
- Reprodukce: `python3 poznamky-adam/navrh-kriteria-ordinality-2026-12-30.py`
  z kořene pracovní kopie.
- Východisko: `poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.md`
  (§2 počty rámců, §6 definice rámce, §8.3 selhání starého kritéria).

— Adam
