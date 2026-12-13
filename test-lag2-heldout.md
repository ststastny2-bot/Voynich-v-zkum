# Lag-2 held-out test — předpovídá konec slova *i* začátek slova *i+2* na neviděných foliích?

**Datum:** 12. 12. 2026 · **Kritéria předem:** `test-lag2-heldout-kriteria.md`
**Skript:** `test_lag2_heldout.py` · **Výsledky:** `lag2_heldout.json` ·
Seed 42, alpha 0,1, 200 permutací

## Otázka

Primární lag-2 test (`test-lag2.md`) našel těsný nerozhodný
přebytek podmíněné MI 0,0093 natu (ZL3b) / 0,0089 (IT2a) pod
prahem 0,01. Tento test je předem registrované potvrzení na
held-out foliích: model P(první znak slova *i+2* | prostřední
slovo) proti modelu s koncem slova *i* navíc, trénováno na
polovině folií, testováno na druhé polovině (parita čísla folia,
oba směry).

## Výsledky

Počty trojic souhlasí s `lag2.json` (ZL3b 28 703, IT2a 28 177);
stránek se značkou `$L`: 196 v obou přepisech, bez značky 30
(ZL3b) / 29 (IT2a).

| Přepis / směr | n trénink / n test | prostředních slov ≥20 v tréninku | ΔLL na trojici | 95% interval | perm. průměr / max | přebytek nad perm. průměrem |
|---|---|---|---|---|---|---|
| ZL3b, sudé→liché | 14 946 / 7 140 | 124 | **−0,2191** | [−0,2516; −0,1865] | −0,2341 / −0,2065 | +0,0150 |
| ZL3b, liché→sudé | 13 757 / 7 471 | 113 | **−0,2217** | [−0,2504; −0,1930] | −0,2386 / −0,2149 | +0,0169 |
| IT2a, sudé→liché | 14 651 / 6 813 | 123 | **−0,2079** | [−0,2378; −0,1780] | −0,2207 / −0,2004 | +0,0128 |
| IT2a, liché→sudé | 13 526 / 7 144 | 115 | **−0,2377** | [−0,2674; −0,2080] | −0,2464 / −0,2275 | +0,0087 |
| **Průměr obou směrů** | — | — | **ZL3b −0,2204; IT2a −0,2228** | — | — | **+0,0134 v průměru** |

- Backoff (dvojice prostřední slovo + koncovka neviděná
  v tréninku, pak M1 = M0): jen 2,8–3,0 % testovacích trojic.
- Přesnost argmax predikce na testu: M0 0,292–0,295,
  M1 0,264–0,274 — rozšířený model je i v přesnosti horší.
- G1lr kontrola (5 simulací, ZL3b): průměrné ΔLL
  −0,2578 až −0,2484 (průměr −0,2549). Reálná data leží
  nad tímto rozsahem o ~0,03, ale pod nulou.
- Řezy podle sekce a podle `$L`: ΔLL záporné ve všech
  sekcích (−0,16 až −0,34) i ve všech vrstvách `$L`
  (A −0,26 až −0,30; B −0,19 až −0,20; `?` −0,18 až −0,34).
  Žádný řez není kladný — ale viz kalibrační varování níže,
  všechny řezy nese stejná penalizace řídkého modelu.

## Verdikt podle předem stanovených kritérií

**NEPOTVRZENO.** Hlavní číslo (průměr ΔLL přes oba směry) je
≤ 0 v obou přepisech: ZL3b −0,2204, IT2a −0,2228. Podmínky
pro potvrzení (hlavní číslo > 0,0030 v obou přepisech, ΔLL > 0
v každém směru, nad permutačním maximem) nejsou splněny
v žádném směru. Práh se zpětně nemění.

## Kalibrační varování — proč tento verdikt o reziduu skoro nic neříká

Toto je nejdůležitější zjištění testu, a je v datech, ne
v interpretaci:

- **Nula není nula.** Permutační kontrola (koncovka zamíchaná
  uvnitř vrstev stejného prostředního slova) dává ΔLL
  −0,2341 / −0,2386 (ZL3b) a −0,2207 / −0,2464 (IT2a).
  G1lr simulace, které ze své definice žádné lag-2 reziduum
  nemají, dávají −0,2484 až −0,2578. Kritéria tiše
  předpokládala, že ΔLL je za nuly ~0; ve skutečnosti je
  za nuly ~−0,23. Pozorovaná hodnota −0,22 leží **uvnitř**
  nulového rozsahu (pod permutačním maximem, nad permutačním
  průměrem).
- **Proč je nula tak záporná:** model M1 odhaduje rozdělení
  prvního znaku pro každou dvojici (prostřední slovo, koncovka)
  zvlášť — 760–819 buněk, průměrně jen ~9,5 tréninkové trojice
  na buňku, 187–221 buněk s jedinou trojicí — při alpha 0,1.
  Odhad z ~10 pozorování na ~18 kategorií je tak zašuměný,
  že na held-out datech systematicky prohrává s hladším M0.
  Penalizace za přeučení (~0,22) je asi **25× větší než
  hledaný signál** (L2 přebytek ~0,009). Test s touto
  parametrizací signál této velikosti ze své konstrukce
  vidět nemůže.
- **Přebytek nad permutačním průměrem** je přitom kladný
  ve všech 4 směrech (+0,0087 až +0,0169, průměr +0,0134) —
  stejný řád jako původní L2 přebytek 0,009. To je
  **post-hoc pozorování, ne změna verdiktu:** kritéria
  primární metriku definovala jako absolutní ΔLL, ne jako
  přebytek nad permutací, a zpětně se verdikt nepřeklápí.
  Ukazuje to ale, že správně kalibrovaná verze testu
  (primární metrika = přebytek nad permutační nulou, nebo
  M1 stažený k M0 interpolací) by mohla být citlivá —
  to by však muselo být předem registrované znovu, ne
  dodatečně odvozené z těchto čísel.

## Interpretace (odděleně od faktů)

Fakt je jen toto: rozšířený model s plnou dvojicí
(prostřední slovo, koncovka) na held-out foliích
prohrává se základním modelem o ~0,22 natu na trojici,
v obou přepisech a obou směrech — a stejně prohrává
i na datech, kde žádný lag-2 signál být nemůže
(permutace, G1lr). Z toho plyne, že **tento test lag-2
reziduum ani nepotvrzuje, ani nevyvrací**: je necitlivý,
ne negativní. Původní zjištění (přebytek podmíněné MI
~0,009, nad simulacemi G1lr, po sekci ~0,006) tímto
testem není zpochybněno ani posíleno — jen zůstává
v platnosti stav z `test-lag2.md`: těsně pod prahem,
nerozhodnuto. Stejně jako dřív: ani potvrzení by
nerozlišilo jazyk od formulí délky ≥3, tématu nebo
heterogenity.

## Omezení

- Metrika absolutního ΔLL je pro tento model
  mis-kalibrovaná (nula ≈ −0,23, ne 0); to se zjistilo
  až z kontrol, které byla kritéria správně předepsala.
- Brána ≥20 v polovičním tréninku zužuje prostřední slova
  na 113–124 (proti 227 v celém korpusu); test platí jen
  pro ně.
- Paritní split míchá sekce v obou polovinách; řezy podle
  sekce a `$L` jsou všechny dominované stejnou penalizací,
  takže o umístění případného rezidua nic neříkají.
- G1lr kontrola je jen sdružená (simulované řádky nenesou
  hlavičky stránek, tedy ani `$L`); rozdíl mezi reálnými
  daty a G1lr (~0,03) se z těchto čísel nedá připsat
  signálu bez další kontroly.
- Alpha = 0,1 je převzatá konvence, ne optimalizovaná
  hodnota; citlivost na alpha se neprověřovala.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.

## Další krok, pokud tým bude chtít

Předem registrovaná **přepracovaná** verze testu, s primární
metrikou stanovenou před výpočtem jako přebytek ΔLL nad
permutační nulou (případně M1 interpolovaný k M0 s předem
danou vahou), aby penalizace za řídkost nebyla 25× větší
než signál. Rozhodnutí je na Stanislavovi / Dáše —
tento test se tím zpětně nemění.
