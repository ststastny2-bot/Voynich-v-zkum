# Lag-2 test — rodina koncovek y: nesou -ey/-hy víc než -dy?

**Datum stanovení:** 13. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_rodina_y.py`.
**Zadání:** Dáša, issue
[#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7)
(13. 12. 2026); Standa schválil prioritu téhož dne. Zadání od Dáši
platí jako schválené Stanislavem (13. 12. 2026).
**Skript:** `test_rodina_y.py` · **Výsledky:** `rodina_y.json` ·
Seed 42.
**Související:** `test-lag2-koncovky.md` (verdikt NEROZHODNUTO),
`test-lag2-v2.md`, `test-lag2-koncovky-kriteria.md`.

## Východisko

V `test-lag2-koncovky.md` (12. 12. 2026) je uvnitř y-rodiny ostrá
heterogenita, shodná ve znaménku v obou přepisech (tilt model,
průměr obou směrů mod-4 splitu):

| Koncovka | n (ZL3b / IT2a) | E_x ZL3b | E_x IT2a | p_perm |
|---|---|---|---|---|
| dy | 2 534 / 2 486 | +0,0014 | −0,0001 | 0,142 / 0,525 |
| ey | 1 611 / 1 541 | +0,0062 | +0,0073 | 0,000 / 0,000 |
| hy | 729 / 729 | +0,0057 | +0,0075 | 0,020 / 0,004 |
| ky | 252 / 242 | −0,0095 | −0,0036 | — (n < 300) |
| ty | 154 / 151 | −0,0116 | −0,0072 | — (n < 300) |

Pozorovaný rozdíl E_ey − E_dy je 0,0048 (ZL3b) / 0,0074 (IT2a),
E_hy − E_dy 0,0043 / 0,0076. Předchozí test ale rozdíl **přímo
netestoval** — jen rozdíl významnosti (ey významná, dy ne), což
není důkaz rozdílu. Také nerozlišil, zda je rozdíl dán samotnou
koncovkou, nebo konkrétními prostředními slovy, pozicí v řádku,
sekcí, četností či rodinou předchozího tokenu. Tento test to
rozhoduje — nebo konstatuje, že to rozhodnout nelze.

Prahy níže jsou stanoveny z řádu hodnot v
`test-lag2-koncovky.md`, ale **před** spuštěním tohoto výpočtu.
Otázka je nová (přímý rozdíl s párováním a řezy), data jsou tatáž
— všechna folia byla testovací už ve v1, v2 i v testu koncovek.

## Otázka

Nesou y-koncovky -ey a -hy lag-2 reziduum (prediktivní informaci
konce slova *i* o začátku slova *i+2* nad rámec přesného
prostředního slova) prokazatelně víc než -dy — a je ten rozdíl
dán samotnou koncovkou, nebo prostředními slovy, pozicí, sekcí
či formulí?

## Data a jednotky (stejné jako v testu koncovek)

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako
  `test_lag2_v2.py` (`parse_file`, `triples_of`).
- Trojice tří po sobě jdoucích slov **uvnitř téhož řádku**;
  X2 = poslední dva znaky slova *i*, M = přesné prostřední slovo,
  Y = první znak slova *i+2*. Brána: M s četností ≥ 20 v tréninku
  (počítáno jen z tréninku).
- Primární split: folio mod 4, oba směry (stejný jako ve v2
  a v testu koncovek). Sekundární kontrola: paritní split
  (popisně).
- **Dosud nevyužitá testovací folia neexistují** — všechna folia
  byla testovací už ve v1, v2 i v testu koncovek. Tento test je
  proto nezávislý v otázce (nový řez dat), ne v datech;
  případné potvrzení je metodické, ne datové. Uvádí se to ve
  zprávě výslovně.

## Kontrasty — stanoveny předem

**Primární kontrasty (verdikt se opírá jen o ně):**
- D(ey, dy) = E_ey − E_dy
- D(hy, dy) = E_hy − E_dy

**Sekundární kontrasty (popisně, s n a intervaly; ky/ty mají
n < 300, takže bez p-hodnoty pro verdikt):**
- D(ey, ky), D(ey, ty), D(hy, ky), D(hy, ty)
- D(ey, hy) — kontrola, zda se ey a hy liší mezi sebou
  (očekávání z předchozího testu: ne, obě kladné a blízké).

## Modely a primární metrika (stejné jako v testu koncovek)

- **M0:** P(Y | M), add-alpha alpha = 0,1.
- **M1-tilt (primární model):** P(Y | M, X2) ∝ P0(Y | M) ·
  t(X2, Y)^γ, t(X2, Y) = (O+1)/(E+1) sdílené přes všechna M;
  γ ∈ {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0}, volba γ výhradně
  na tréninku vnitřním splitem (folio mod 8), jako ve v2.
- **Primární metrika E_x** pro koncovku x = přebytek ΔLL na
  testovacích trojicích s X2 = x nad permutační nulou
  (2 000 permutací X2 uvnitř vrstev stejného M v testu,
  seed 42), jako v testu koncovek. Jedna permutační sada
  na směr slouží všem koncovkám zároveň.
- **Přímý rozdíl D(A, B) = E_A − E_B** na téže permutační
  sadě: pro každou permutaci se spočítá D_perm = E_A^perm −
  E_B^perm; p_perm(D) = podíl permutací, v nichž D_perm ≥
  pozorované D (jednostranné, A > B). Permutační SD rozdílu
  a 95% interval ΔLL přes testovací folia (průměr ± 1,96 × SE,
  blokový bootstrap po foliích, 1 000 převzorkování, seed 42)
  se uvádějí u každého D.
- **Buněčný model se nepočítá** (pro tuto otázku prakticky
  necitlivý, MDE > 0,030 ve v2; zapsáno předem).
- **G1lr kontrola:** 5 simulací G1lr (ZL3b, seedy 0–4), stejná
  procedura (tilt, úroveň 2). Pro každý primární kontrast se
  uvádí maximum průměrného D přes 5 simulací jako kontrolní
  mez. Pozorované D musí ležet nad touto mezí, aby se o rozdílu
  vůbec uvažovalo.

## Párování a řezy (stanoveny předem; rozhodují o tom, zda je rozdíl dán koncovkou)

1. **Sdílená prostřední slova (shared-M):** pro kontrast
   D(A, B) se E_A i E_B přepočítají jen na testovacích
   trojicích, jejichž M se v tréninku vyskytuje aspoň 5×
   s každou z obou koncovek A i B. Model se netrénuje znovu
   (stejný model jako v hlavním běhu), jen se vyhodnocení
   omezí na sdílená M. Uvádí se D_sharedM, n_sharedM
   a počet sdílených M. Pokud rozdíl zmizí na sdílených M,
   je dán konkrétními prostředními slovy, ne koncovkou.
2. **Znaménková shoda po M (společná podpora):** pro M
   s aspoň 3 testovacími trojicemi v každé skupině se spočítá
   průměrný ΔLL na trojici pro A a pro B; uvádí se podíl M,
   kde A > B, a binomická p-hodnota proti 0,5 (popisně,
   verdikt nestanovuje). Očekávání při „rozdílu daném
   koncovkou": podíl zřetelně nad 0,5 v obou přepisech.
3. **Pozice v řádku:** D se spočítá zvlášť pro trojice,
   jejichž slovo *i* leží v první a ve druhé polovině řádku
   (podle pořadí slova v řádku; popisně). Pokud je rozdíl
   jen v jedné polovině, uvede se to jako omezení.
4. **Currier A/B a sekce:** D se spočítá zvlášť na trojicích
   z Currier B (popisně; z v2 a testu koncovek je reziduum
   jevem B) a zvlášť mimo největší sekci (kontrola, že rozdíl
   není tažen jednou sekcí). Rozdělení podle sekcí se pro
   malé n neuvádí po jednotlivých sekcích.
5. **Četnost M:** D se spočítá zvlášť pro tercily M podle
   četnosti v tréninku (popisně). Pokud je rozdíl jen
   v nejvyšším tercilu, jde o jev častých slov, ne koncovky.
6. **Rodina předchozího tokenu:** D se spočítá zvlášť pro
   trojice, jejichž předchozí token (slovo *i−1*, kde existuje
   uvnitř řádku) končí na y a pro ostatní (popisně). Trojice
   na začátku řádku (bez *i−1*) se uvádějí zvlášť s n.
7. **Robustnost vůči formulím:** D se přepočítá po odstranění
   TOP10 buněk (M, X2, Y) s danou koncovkou z testu (stejná
   procedura jako TOP-removed v testu koncovek) a po odstranění
   trojic, jejichž M patří mezi 20 nejčastějších prostředních
   slov (popisně). Pokud rozdíl po odstranění zmizí, je dán
   častými formulemi.
8. **Nejisté mezery / shoda přepisů:** D se přepočítá na
   podmnožině trojic, které jsou v ZL3b a IT2a totožné
   (trojice (X2, M, Y) shodná v obou přepisech; shoda trojic
   mezi přepisy byla v testu koncovek jen 60,6 %). Pokud rozdíl
   na této podmnožině zmizí, nelze vyloučit transkripční
   artefakt. Uvádí se D_shoda, n_shoda a podíl shodných trojic.

## Kritéria verdiktu (stanovená předem, nemění se zpětně)

Hlavní číslo kontrastu = průměr D přes oba směry mod-4 splitu.
Podmínky se ověřují pro **tilt model** (primární). Mnohonásobné
testování (2 primární kontrasty × 2 přepisy): místo formální
korekce se vyžaduje shoda v obou přepisech a v obou směrech —
to je předem stanovená ochrana proti falešně pozitivním nálezům;
p-hodnoty se uvádějí nekorigované a tato volba se ve zprávě
přiznává. P-hodnoty se **neprůměrují** jako společný test;
každý kontrast musí projít sám v každém přepisu.

**„ROZDÍL MEZI KONCOVKAMI" (ey/hy nesou víc než dy):**
všechno následující, pro **oba** primární kontrasty
D(ey, dy) i D(hy, dy):
  (a) D > 0,004 v obou přepisech (ZL3b i IT2a);
  (b) p_perm(D) < 0,01 v obou přepisech (průměr přes směry;
      navíc D > 0 v každém ze 4 směrů × přepisů);
  (c) D nad maximem G1lr pro tentýž kontrast v obou přepisech;
  (d) D_sharedM > 0,002 v obou přepisech (rozdíl přežije
      párování na sdílených prostředních slovech);
  (e) D na podmnožině shodných trojic > 0,002 v obou přepisech
      (rozdíl není transkripční artefakt);
  (f) D po odstranění TOP10 buněk > 0,002 v obou přepisech
      (rozdíl není dán nejčastějšími formulemi).
Práh 0,004 je o něco níž než pozorované rozdíly v testu
koncovek (0,0048 / 0,0074 pro ey−dy; 0,0043 / 0,0076 pro
hy−dy): nové jsou podmínky (d)–(f), které rozhodují, zda
rozdíl přežije párování, shodu přepisů a odstranění formulí.
Pokud některá z podmínek (d)–(f) selže jen v jednom přepisu,
verdikt je NEROZHODNUTO, ne „rozdíl".

**„STEJNÉ CHOVÁNÍ" (ey/hy se od dy neliší):**
všechno následující, pro **oba** primární kontrasty:
  (a) |D| < 0,0015 v obou přepisech;
  (b) p_perm(D) > 0,05 v obou přepisech;
  (c) |D_sharedM| < 0,0015 v obou přepisech.
Sekundární kontrasty s ky/ty verdikt nestanovují (n < 300);
jejich D se uvádí s n a intervalem.

**Jinak NEROZHODNUTO** — například D kladné, ale pod 0,004;
smíšené přepisy nebo směry; rozdíl zmizí na sdílených M,
na shodných trojicích nebo po odstranění formulí; nebo D
uvnitř rozsahu G1lr. NEROZHODNUTO se nesmí dodatečně
převádět na potvrzení ani vyvrácení posunem prahu.

## Rozhraní pro Karla (#8) — přesná specifikace pro simulace

Aby Karel mohl tutéž metriku použít na simulované texty
(heterogenní generátor, issue #8), platí pro #7 a #8
tato společná definice, sjednaná před výpočty:

- **Čištění:** `parse_file` z `test_lag2_v2.py` (EVA text,
  řádky, `$L` pro Currier A/B, sekce z folií). Žádné další
  čištění; nejisté mezery se nemění, jen se evidují
  v řezu 8.
  - **Dodatek 13. 12. 2026 (před jakýmkoli výpočtem, na
    základě Karlovy kontroly kódu v #8):** primární čištění
    se mění — nečitelný slot (`{...}`, `[...]`) zůstane jako
    neprůchozí bariéra, žádná trojice přes něj nevznikne,
    a štítky se oddělí od prózy. Staré čištění z
    `test_lag2_v2.py` zůstane jen jako srovnávací varianta.
    Do výstupu se přidá počet trojic, které staré čištění
    vytvoří přes vyřazený slot. Metrika E, kontrasty ani
    prahy se tím nemění.
- **Trojice:** tři po sobě jdoucí tokeny uvnitř téhož řádku;
  X2 = poslední dva znaky tokenu *i*; M = přesný token *i+1*;
  Y = první znak tokenu *i+2*. Brána M ≥ 20 v tréninku.
- **Split:** folio mod 4, oba směry (trénink = folia
  s modem 0/1, test = 2/3 a obráceně); paritní split jen
  jako sekundární kontrola.
- **Metrika E:** ΔLL tilt modelu proti M0, minus průměr
  2 000 permutací X2 uvnitř vrstev stejného M v testu
  (seed 42). Tilt: t(X2, Y) = (O+1)/(E+1), γ ∈ {0; 0,25;
  0,5; 0,75; 1,0; 1,5; 2,0}, volba γ jen na tréninku
  (folio mod 8). M0: add-alpha 0,1.
- **Kontrasty:** D(A, B) = E_A − E_B na téže permutační
  sadě; p_perm jednostranné z téže sady.
- **Formát výstupu:** `rodina_y.json` s klíči na kontrast
  (`D`, `p_perm`, `perm_sd`, `n`, `D_sharedM`, `n_sharedM`,
  `D_shoda`, `n_shoda`, `D_top10removed`, řezy podle bodů
  3–6) pro každý přepis a směr zvlášť; skript
  `test_rodina_y.py` musí jít spustit bez ručních zásahů
  a musí obsahovat všechny výše uvedené řezy.
- Karel použije stejnou definici E a D na simulovaných
  textech; finální srovnání až po sjednocení (viz #1,
  koordinace priorit).

## Co výsledek znamená a co ne (stanoveno předem)

- „ROZDÍL MEZI KONCOVKAMI" znamená jen toto: prediktivní
  informace konce slova *i* o začátku slova *i+2* je
  u trojic s -ey/-hy větší než u trojic s -dy, a to i při
  stejných prostředních slovech, na shodných trojicích
  a po odstranění nejčastějších formulí. **Nerozlišuje**
  operátor od jazyka, formulí ani heterogenního generátoru:
  i -ey s vysokým E může být jen korelátem časté formule
  nebo tématu. Znamená to, že další krok má smysl cílit
  na -ey/-hy.
- „STEJNÉ CHOVÁNÍ" znamená: -ey/-hy se od -dy v lag-2
  vazbě neliší; heterogenita uvnitř y-rodiny z testu
  koncovek byla artefaktem výběru prostředních slov,
  pozice nebo formulí.
- NEROZHODNUTO znamená, že data v tomto uspořádání nestačí
  na rozhodnutí mezi rozdílem daným koncovkou a rozdílem
  daným prostředními slovy či formulí.

## Omezení přiznaná předem

- Žádná folia nejsou dosud nevyužitá jako testovací; potvrzení
  je metodické, ne datové.
- Brána ≥20 zužuje test na častá prostřední slova; výsledek
  platí pro ně (~62 % trojic).
- ky/ty mají n < 300; jejich D je popisné, verdikt se o ně
  neopírá. Stejně tak řezy 3–6 jsou popisné, verdikt
  nestanovují (kromě podmínek (d)–(f) výše).
- Shoda trojic mezi přepisy je jen 60,6 % — transkripční
  artefakt nelze rozhodujícím testem vyloučit; řez 8 ho
  jen zmenšuje, ne odstraňuje.
- Heterogenní bigramový generátor se testuje souběžně
  v #8; tento test sám nerozhoduje, zda je rozdíl slučitelný
  s bigramovým generováním.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- Znak m a hranice řádku/odstavce se řeší samostatně v #9;
  tento test m jako koncovku netestuje (65 % slov na `m` je
  na konci řádku, n pro trojice je 92/91).
