# Lag-2 test — koncovky: nese reziduum konkrétní koncovka, nebo je plošné?

**Datum:** 12. 12. 2026 · **Kritéria předem:** `test-lag2-koncovky-kriteria.md`
**Skript:** `test_lag2_koncovky.py` · **Výsledky:** `lag2_koncovky.json` ·
Seed 42, 2 000 permutací

## Otázka

Přepracovaný test v2 (`test-lag2-v2.md`) našel malý, permutačně
robustní lag-2 přebytek (tilt E ≈ 0,0025 natu), nerozhodnuto podle
prahu 0,005. Otevřená otázka z v2: nese ten přebytek konkrétní
koncovka slova *i* (r/l a další kandidáti na kontextové operátory),
nebo je rozprostřen přes všechny koncovky?

## Metoda ve zkratce

- Stejná data a modely jako ve v2: trojice uvnitř řádku, X = poslední
  znak slova *i*, M = přesné prostřední slovo (brána ≥ 20 v tréninku),
  Y = první znak slova *i+2*; mod-4 split folií, oba směry; tilt model
  (primární), buněčný model (sekundární); primární metrika E = přebytek
  ΔLL nad permutační nulou (2 000 permutací X uvnitř vrstev M).
- **Rozklad podle koncovky (E_x):** pro pevnou podmnožinu testovacích
  trojic s danou koncovkou se počítá E_x stejnou permutační logikou
  (jedna permutační sada na směr slouží všem koncovkám). Příspěvek
  C_x = (n_x / n) · E_x; součet přes koncovky = celkové E.
- **Leave-ending-out:** E_rest(x) na trojicích s X ≠ x (testová strana;
  přetrénování pro top 3 koncovky jako kontrola — viz níže).
- **Úroveň 2:** X2 = poslední dva znaky slova *i*, jen tilt model
  (buněčný by byl příliš řídký; zapsáno předem).
- **Dosud nevyužitá testovací folia neexistují** — potvrzení by bylo
  metodické, ne datové (jako ve v2).

## 1. Celkové E se replikuje (kontrola metody)

| Metrika (průměr obou směrů) | ZL3b | IT2a | v2 pro srovnání |
|---|---|---|---|
| tilt, úroveň 1 (celkem) | 0,0023 | 0,0027 | 0,0023 / 0,0027 |
| cell, úroveň 1 (celkem) | 0,0032 | 0,0006 | 0,0033 / 0,0006 |
| tilt, úroveň 2 (celkem) | 0,0026 | 0,0033 | — |
| tilt, úroveň 1, paritní split | 0,0028 | 0,0030 | 0,0028 / 0,0030 |

Testovacích trojic pooled: ZL3b 14 632, IT2a 13 854. Rozklad
reprodukuje celkové E z v2 přesně (rozdíl u cell ZL3b 0,0001 je
jen Monte Carlo šum jiných permutací).

## 2. Úroveň 1 — poslední znak (tilt, primární model)

E_x = přebytek ΔLL na trojicích s danou koncovkou; p_perm = průměr
přes oba směry; E_B = totéž jen na trojicích z Currier B; LO =
leave-ending-out E_rest; podíl = příspěvek C_x k celkovému E.
n = pooled počet testovacích trojic s danou koncovkou.

| Koncovka | n (ZL3b / IT2a) | E_x ZL3b | E_x IT2a | p_perm | E_B | LO | Podíl na E |
|---|---|---|---|---|---|---|---|
| r | 2 431 / 2 328 | +0,0019 | +0,0008 | 0,080 / 0,340 | −0,0 / −0,0013 | 0,0023 / 0,0032 | 14 % / 5 % |
| l | 2 570 / 2 462 | +0,0027 | +0,0050 | 0,071 / 0,008 | 0,0041 / 0,0064 | 0,0022 / 0,0022 | 21 % / 33 % |
| y | 5 600 / 5 406 | +0,0029 | +0,0025 | 0,001 / 0,003 | 0,0031 / 0,0025 | 0,0019 / 0,0029 | 48 % / 36 % |
| s | 551 / 506 | +0,0024 | +0,0095 | 0,207 / 0,004 | 0,0021 / 0,0042 | 0,0022 / 0,0025 | 4 % / 13 % |
| o | 543 / 416 | −0,0004 | +0,0059 | 0,589 / 0,082 | −0,0146 / −0,0029 | 0,0024 / 0,0027 | −1 % / 7 % |
| n | 2 356 / 2 283 | +0,0009 | +0,0009 | 0,238 / 0,223 | 0,0054 / 0,0049 | 0,0026 / 0,0031 | 6 % / 5 % |
| m | 92 / 91 | +0,0023 | −0,0106 | — (n < 200) | — | 0,0022 / 0,0028 | 1 % / −3 % |
| d | 217 / 204 | +0,0075 | +0,0111 | 0,074 / 0,028 | 0,0009 / 0,0152 | 0,0022 / 0,0027 | 5 % / 6 % |

Poznámky k tabulce:
- **m je prakticky nezměřitelné:** v korpusu je 1 002 slov na `m`,
  ale 655 z nich (65 %) je posledním slovem řádku a jen 228 může
  být vůbec prvním slovem trojice. Permutační SD pro `m` je 0,008
  (ZL3b) — větší než celé celkové E. To je samo o sobě zjištění
  o struktuře rukopisu (m je koncovka konce řádku), ne chyba měření.
- **d má nejvyšší E_x v obou přepisech, ale n je malé** (217/204),
  p není významné ani v jednom přepisu (0,074 / 0,028) a E_B je
  mezi přepisy nekonzistentní (ZL3b 0,0009, IT2a 0,0152; ve směru 2
  ZL3b dokonce E_B −0,0056). Buněčný model (sekundární) vidí u `d`
  E = 0,0326 / 0,0175 (p 0,004 / 0,021) — popisný údaj, ne verdikt:
  buněčný model je pro tuto otázku necitlivý (MDE > 0,030 ve v2)
  a v IT2a po odstranění `d` jeho reziduum zmizí (LO 0,0003),
  zatímco v ZL3b ne (LO 0,0027). Nekonzistence mezi přepisy.
- **r a l se chovají různě:** `l` žije v Currier B (E_B 0,0041 /
  0,0064, vyšší než pooled), `r` v B vůbec ne (E_B −0,0 / −0,0013
  v obou přepisech, n_B 1 555 / 1 485). Slavný lag-1 pár r/l se
  tedy do lag-2 jako pár nepřenáší.
- **s a o se mezi přepisy neshodují:** `s` je v IT2a nejsilnější
  primární koncovka (0,0095, p 0,004), v ZL3b jen 0,0024 (p 0,21);
  `o` je v ZL3b nula (−0,0004), v IT2a 0,0059 (p 0,08).
- **y nese účetně nejvíc** (48 % / 36 % celkového E), ale to je
  zhruba úměrné jeho četnosti: `y` je 38 % testovacích trojic.
  Na jednu trojici je jeho E (0,0029 / 0,0025) malé a neliší se
  v řádu od ostatních koncovek. `y` + `l` dohromady nesou ~69 %
  celkového E v obou přepisech.

## 3. Úroveň 2 — poslední dva znaky (tilt)

| Koncovka | n (ZL3b / IT2a) | E_x ZL3b | E_x IT2a | p_perm | E_B | LO |
|---|---|---|---|---|---|---|
| dy | 2 534 / 2 486 | +0,0014 | −0,0001 | 0,142 / 0,525 | 0,0011 / 0,0 | 0,0029 / 0,0041 |
| ey | 1 611 / 1 541 | +0,0062 | +0,0073 | 0,000 / 0,000 | 0,0089 / 0,0097 | 0,0022 / 0,0029 |
| hy | 729 / 729 | +0,0057 | +0,0075 | 0,020 / 0,004 | 0,0008 / 0,0020 | 0,0024 / 0,0032 |
| in | 2 330 / 2 253 | +0,0018 | +0,0018 | 0,124 / 0,159 | 0,0043 / 0,0041 | 0,0028 / 0,0037 |
| or | 945 / 969 | +0,0037 | +0,0049 | 0,067 / 0,048 | −0,0002 / 0,0020 | 0,0026 / 0,0032 |
| ol | 1 583 / 1 586 | +0,0026 | +0,0034 | 0,075 / 0,045 | 0,0026 / 0,0040 | 0,0027 / 0,0033 |
| al | 801 / 769 | +0,0023 | +0,0042 | 0,177 / 0,048 | 0,0032 / 0,0055 | 0,0027 / 0,0033 |
| ar | 1 130 / 1 067 | +0,0033 | +0,0042 | 0,119 / 0,049 | 0,0038 / 0,0050 | 0,0026 / 0,0033 |
| ed | 89 / 89 | +0,0142 | +0,0138 | — (n < 300) | — (n < 300) | 0,0026 / 0,0033 |
| ty | 154 / 151 | −0,0116 | −0,0072 | — (n < 300) | — | 0,0028 / 0,0034 |
| ky | 252 / 242 | −0,0095 | −0,0036 | — (n < 300) | — | 0,0029 / 0,0034 |

Nejdůležitější řádky:
- **-dy reziduum lag-2 nenese vůbec** (0,0014 / −0,0001, p 0,14 /
  0,52), ačkoli je nejčastější y-koncovkou (6 712 slov v ZL3b)
  a nejsilnější koncovkou lag-1 vazby. Po odstranění `-dy`
  reziduum dokonce roste (LO 0,0029 / 0,0041 nad celkovým
  0,0026 / 0,0033) — `-dy` ho ředí, jako nejčastější kombinace ve v2.
- **-ey a -hy jsou nejsilnější dvouznakové koncovky** v obou
  přepisech (0,0062–0,0075), `-ey` významná ve všech 4 buňkách
  (p 0,0 / 0,0 / 0,0 / 0,0005). Ale: po odstranění `-ey` zůstává
  E_rest 0,0022 / 0,0029 (reziduum přežije) a její podíl je jen
  ~25 % celkového E. A `-hy` je stejně silná jako `-ey` — poměr
  E_ey k mediánu ostatních y-koncovek (dy, hy) je 1,75 (ZL3b)
  resp. 1,97 (IT2a), tedy pod předem danou mezí 2. Jde o jev
  **rodiny y-koncovek**, ne o specifickou koncovku `-ey`.
- **Uvnitř y-rodiny je ostrá heterogenita**, shodná ve znaménku
  v obou přepisech: ey/hy kladné, dy ≈ 0, ky/ty záporné
  (−0,0095 / −0,0036 a −0,0116 / −0,0072). Záporné E u ky/ty
  znamená, že sdílený tilt model pro ně predikuje hůře než
  permutovaná koncovka — tilt naučený převážně z dy/ey/hy je
  pro ky/ty špatně. Reziduum tedy není vlastností „y-koncovek"
  jako třídy; jednotlivé y-koncovky se chovají různě.
- `-ey` žije v Currier B (E_B 0,0089 / 0,0097, vyšší než pooled),
  `-hy` v B v podstatě ne (E_B 0,0008 / 0,0020 proti pooled
  0,0057 / 0,0075) — další nekonzistence uvnitř rodiny.
- `-ed` (n jen 89) má E 0,0142 / 0,0138 v obou přepisech, ale
  při n=89 a permutační SD 0,007 je to popisný údaj, ne
  verdikt (p-hodnota se pro n < 300 neuvádí). Slov na `d` je
  v korpusu 656, z toho `-ed` jen 167 a `-od` 148; vysoké E
  u `d` na úrovni 1 není jen `-ed`.

## 4. Kontroly

- **G1lr (5 simulací):** celkové E ≈ 0 (cell −0,0013 až +0,0010;
  tilt úroveň 1 −0,0001 až +0,0008; tilt úroveň 2 −0,0001 až
  +0,0003). Maxima E_x na G1lr pro časté koncovky: tilt úroveň 1
  r 0,0013, l 0,0007, y 0,0020, s 0,0014, o 0,0021, n 0,0027,
  d 0,0096, m 0,0033; tilt úroveň 2 dy 0,0010, ey 0,0008, hy 0,0,
  in 0,0014, or 0,0011, ol 0,0011, al 0,0012, ar 0,0001. Reálné
  E_x častých koncovek leží nad těmito mezemi (s výjimkou `r`
  v IT2a: 0,0008 < 0,0013, a `d` v ZL3b: 0,0075 < 0,0096).
  **Omezení:** pro vzácné koncovky (n < 100) jsou maxima G1lr
  obrovská (0,05–0,20), protože i v simulacích mají malé n —
  kontrola je tam neinformativní a kritérium (c) tam nic
  nerozhoduje. To se týká hlavně `m`, `e`, `t`, `a` a dalších
  řídkých koncovek.
- **Přetrénování leave-out (top 3: d, s, l):** E_rest z úplného
  přetrénování bez dané koncovky se liší od testové strany
  nejvýše o 0,0003 (např. `d` tilt 0,0021 / 0,0026 proti
  0,0022 / 0,0027; `l` 0,0019 / 0,0019 proti 0,0022 / 0,0022).
  Testová aproximace je tím validována; přetrénované hodnoty
  by verdikt nezměnily.
- **TOP-removed (nejsilnější koncovka `d`):** po odstranění
  TOP10 buněk (M, X, Y) s koncovkou `d` z testu je E 0,0017 /
  0,0029 (ZL3b) a 0,0017 / 0,0037 (IT2a), průměr 0,0023 / 0,0027
  — prakticky beze změny proti celkovému E. Ani `d`-reziduum
  nežije v nejčastějších kombinacích.
- **B-only:** celkové reziduum je jev Currier B (v2), ale
  per-koncovkově to neplatí jednotně: `l`, `n`, `-ey` v B ano;
  `r`, `-hy` v B ne; `o` má v B v ZL3b dokonce E_B −0,0146
  (n_B jen 239, popisně).

## Verdikt podle předem stanovených kritérií

**NEROZHODNUTO.**

Kontrola podmínek pro „NESENO KONCOVKOU X" (tilt model):
- `d` (úroveň 1): (a) E > 0,005 v obou přepisech ✓ (0,0075 /
  0,0111); (b) p_perm < 0,01 ✗ (0,074 / 0,028); (c) nad maximem
  G1lr ✗ (ZL3b 0,0075 < 0,0096); (d) LO ≤ 0,001 a podíl ≥ 50 % ✗
  (LO 0,0022 / 0,0027, podíl 5 % / 6 %).
- `-ey` (úroveň 2): (a) ✓ (0,0062 / 0,0073); (b) ✓ (p 0,0 /
  0,0003, E > 0 ve všech 4 buňkách); (c) ✓ (nad G1lr max 0,0008);
  (d) ✗ (LO 0,0022 / 0,0029, podíl ~25 %); (e) ✗ (poměr k mediánu
  rodiny 1,75 / 1,97 < 2).
- `-hy`: (a) ✓, ale (b) ✗ (p_mean ZL3b 0,020).
- `s`, `l`, `o`, `y`, `r`, `n`, `-dy`, `-in`, `-or`, `-ol`,
  `-al`, `-ar`: (a) ✗ (E ≤ 0,005 aspoň v jednom přepisu).
- Žádná koncovka tedy nesplňuje všechny podmínky (a)–(d).

Kontrola podmínek pro „PLOŠNÉ" (tilt model, úroveň 1):
- (a) žádná koncovka nesplňuje (a)–(d) pro „neseno" ✓.
- (b) aspoň polovina primárních koncovek s n ≥ 200 má E_x > 0
  v obou přepisech ✓ (5 ze 6: r, l, y, s, n; jen `o` v ZL3b
  záporné).
- (c) leave-out každé primární koncovky nechává E_rest ≥ 0,0015
  v obou přepisech ✓ (nejmenší LO: `y` 0,0019 ZL3b, `l` 0,0022 IT2a).
- (d) poměr nejsilnější a mediánové primární koncovky < 2
  v obou přepisech ✗: ZL3b 1,26 (s `m`) / 1,35 (bez `m`) ✓,
  ale IT2a **3,8** (s `m`) / **2,53** (bez `m`) — nejsilnější je
  `s` (0,0095), medián 0,0025 resp. 0,00375. Podmínka selhává
  v IT2a při obou čteních mediánu.

Protože není splněno ani „neseno koncovkou", ani „plošné",
verdikt je **nerozhodnuto**. Prahy se zpětně nemění.

## Interpretace (odděleně od faktů)

Fakt je jen toto: žádná jednotlivá koncovka lag-2 reziduum
nedominuje — odstranění kterékoli jedné koncovky nechává
reziduum v podstatě celé (LO 0,0019–0,0032 proti celkovému
0,0023–0,0027). Zároveň ale rozložení přes koncovky není
ploché: v IT2a je nejsilnější koncovka (`s`) 2,5× nad mediánem,
ve ZL3b jen 1,3×; nejsilnější koncovka se mezi přepisy liší
(ZL3b `d`, IT2a `s`); uvnitř y-rodiny je ostrá, v obou přepisech
stejně znaménková heterogenita (ey/hy kladné, dy ≈ 0, ky/ty
záporné); a `r`/`l` se v lag-2 chovají opačně než v lag-1
(`r` v B vůbec nic, `l` v B ano).

To znamená: data jsou mezi dvěma krajními obrazy. Nejde o jednu
dominantní koncovku-operátor — to by vyžadovalo, aby její
odstranění reziduum zlikvidovalo, a to se nestalo u žádné.
Ale nejde ani o dokonale rovnoměrné rozložení — některé koncovky
(ey/hy, v IT2a i s) nesou na jednu trojici 2–3× víc než medián
a jejich vzorec se mezi přepisy neshoduje. Nejpoctivější čtení:
reziduum je **heterogenní přes koncovky**, s nejsilnějším
replikovatelným vzorcem uvnitř y-rodiny (ey/hy proti dy/ky/ty)
a s nekonzistentními špičkami u `s`, `o` a `d`, které se mezi
přepisy nepotvrzují. Ani to nerozlišuje operátor od jazyka,
formulí ani heterogenního generátoru: i kdyby `-ey` nesla víc,
může to být korelát časté formule nebo tématu, ne operátor.

## Omezení

- Žádná folia nejsou dosud nevyužitá jako testovací; potvrzení
  by bylo metodické, ne datové.
- Brána ≥20 zužuje test na častá prostřední slova; výsledek
  platí pro ně (~62 % trojic).
- Per-koncovkové E_x má větší šum než celkové E (menší n);
  `m` je prakticky nezměřitelné (65 % slov na `m` je na konci
  řádku). Prahy pro „neseno" jsou záměrně přísné (dominance,
  ne jen významnost).
- Mnohonásobné testování: ~7 primárních koncovek úrovně 1
  a 10 úrovně 2; p-hodnoty se uvádějí nekorigované, ochranou
  je požadavek shody v obou přepisech a obou směrech.
- G1lr kontrola per-koncovky je neinformativní pro vzácné
  koncovky (maxima 0,05–0,20 při malém n).
- Buněčný model je sekundární a pro tuto otázku prakticky
  necitlivý (MDE > 0,030 ve v2); jeho hodnoty u `d` (0,0326 /
  0,0175) se nesmí číst jako důkaz ani vyvrácení.
- Heterogenní bigramový generátor a nejisté mezery netestovány
  (jako ve v2). Shoda trojic mezi přepisy je jen 60,6 % —
  transkripční artefakt nelze rozhodujícím testem vyloučit.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- Popisné kuriozity s malým n (jednopísmenné slovo „s",
  dvouznakové „ho"/„eo", `-ed` s n=89) nejsou předregistrované
  a verdikt se o ně neopírá.

## Další krok (stručně, nespouští se)

Pokud tým bude chtít pokračovat: (a) heterogenní bigramový
generátor (jiné přechody po sekcích / foliích) jako kontrola,
která dosud chybí — rozhodla by, zda heterogenita přes koncovky
je slučitelná s bigramovým generováním; (b) y-rodina podrobněji:
proč ey/hy kladné a dy/ky/ty nulové až záporné — je to dáno
konkrétními prostředními slovy, nebo samotnou koncovkou?
Obojí vyžaduje nová předem registrovaná kritéria.
