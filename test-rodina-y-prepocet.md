# Opravený přepočet testu #7 — rodina koncovek y: nesou -ey/-hy víc než -dy?

**Datum:** 13. 12. 2026 · **Zadání:** Dáša, issue
[#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7),
komentář 7675778193; Standa schválil pokračování po kontrole
výsledku #7. Zadání od Dáši platí jako schválené Stanislavem
(13. 12. 2026).
**Kritéria (předem):** `test-rodina-y-dodatek-kriteria.md` ·
**Původní kritéria:** `test-rodina-y-kriteria.md` ·
**Skript:** `test_rodina_y_prepocet.py` ·
**Výsledky:** `rodina_y_prepocet.json` · Seed 42.
**Opravený parser + testy:** `test_parser_oprava.py` (5
jednotkových testů, všechny prošly před hlavním výpočtem) ·
**Post-hoc diagnostika γ:** `test_gamma_diagnostika.py` (není
součástí verdiktu).
**Původní zpráva:** `test-rodina-y.md` — její čísla se nemění,
je označena „čeká na ověření".
**Související:** `test-lag2-koncovky.md` (NEROZHODNUTO),
`test-lag2-v2.md`, issue
[#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8)
(Karel — heterogenní generátor), issue
[#9](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/9)
(Dáša — znak m a hranice).

## Verdikt: NEROZHODNUTO

Opravený přepočet rozdíl -ey/-hy vs. -dy **nepotvrzuje ani
nevyvrací**. Rozhodly o tom dvě na sobě nezávislé věci:

1. **V ZL3b selhává podmínka (b) i (a):** ve směru
   trénink folia mod 2/3 → test mod 0/1 vybral vnitřní
   split γ = 0 (vnitřní ΔLL pro γ = 0,25 je −0,0002 proti
   0,0), takže celý směr je přesně 0 a společné D klesne
   na 0,0031 (ey−dy) / 0,0027 (hy−dy), pod práh 0,004.
   V IT2a přitom všechny podmínky (a)–(f) pro oba kontrasty
   platí — ale verdikt vyžaduje oba přepisy.
2. **Kalibrace MDE:** minimální detekovatelný efekt
   společného D je 0,030 pro ey−dy (8/10 detekcí až na
   úrovni 0,030) a nad 0,030 pro hy−dy (7/10 na úrovni
   0,030) — tedy vysoko nad prahem 0,004. Podle dodatku je
   pak test pro práh 0,004 nedostatečně citlivý a verdikt
   je NEROZHODNUTO bez ohledu na pozorovaná D.

NEROZHODNUTO se nesmí dodatečně převádět na potvrzení ani
vyvrácení posunem prahu. Rozdíl v IT2a je pořád kladný a
přežívá všechny kontroly robustnosti; v ZL3b ho ale
v tomto uspořádání nelze prohlásit za prokázaný — a hlavní
důvod není oprava čištění, ale křehkost volby γ (viz níže).

### Podmínky verdiktu (tilt model, společné D a p_spolecne)

| Kontrast | Přepis | D_joint | p_spolecne | (a) D>0,004 | (b) p<0,01 a D>0 ve 4 buňkách | (c) nad G1lr | (d) sharedM>0,002 | (e) shoda>0,002 | (f) TOP10>0,002 |
|---|---|---|---|---|---|---|---|---|---|
| ey−dy | ZL3b | **0,0031** | 0,0090 | ✗ | ✗ (buňka B = 0) | ✓ (max 0,0000) | ✗ (0,0016) | ✓ (0,0038) | ✓ (0,0036) |
| ey−dy | IT2a | **0,0071** | 0,0000 | ✓ | ✓ | ✓ | ✓ (0,0054) | ✓ (0,0072) | ✓ (0,0074) |
| hy−dy | ZL3b | **0,0027** | 0,0725 | ✗ | ✗ (p i buňka B) | ✓ (max 0,0002) | ✗ (−0,0026) | ✓ (0,0024) | ✓ (0,0029) |
| hy−dy | IT2a | **0,0079** | 0,0005 | ✓ | ✓ | ✓ | ✓ (0,0060) | ✓ (0,0065) | ✓ (0,0074) |

„STEJNÉ CHOVÁNÍ" rovněž neplatí: |D_joint| je v IT2a 0,0071 /
0,0079 (nad 0,0015) a p_spolecne je tam pod 0,05. MDE pro oba
kontrasty je nad 0,004, takže ani „stejné chování" nelze
vyhlásit na základě citlivosti testu.

## Hlavní čísla — staré vs. nové čištění

Společné D = vážený průměr D přes oba směry mod-4 splitu
(váhy = počty testovacích trojic s X2 v {A,B} v daném směru);
p_spolecne z váženého průměru permutací (2 000 na směr).
Staré čištění je přepočítáno stejnou společnou statistikou,
aby bylo srovnání poctivé (není to prostý průměr z původní
zprávy — ten byl 0,0049 / 0,0044 pro ZL3b a 0,0074 / 0,0075
pro IT2a).

| Kontrast | Přepis | D_joint nové | D_joint staré | p_spolecne nové | p_spolecne staré | D po směrech nové | D po směrech staré | n_A / n_B nové | n_A / n_B staré |
|---|---|---|---|---|---|---|---|---|---|
| ey−dy | ZL3b | 0,0031 | 0,0048 | 0,0090 | 0,0005 | 0,0060 / −0,0000 | 0,0051 / 0,0044 | 1 221 / 2 136 | 1 611 / 2 534 |
| ey−dy | IT2a | 0,0071 | 0,0074 | 0,0000 | 0,0000 | 0,0080 / 0,0062 | 0,0083 / 0,0064 | 1 530 / 2 481 | 1 541 / 2 486 |
| hy−dy | ZL3b | 0,0027 | 0,0044 | 0,0725 | 0,0190 | 0,0053 / −0,0000 | 0,0052 / 0,0035 | 534 / 2 136 | 729 / 2 534 |
| hy−dy | IT2a | 0,0079 | 0,0077 | 0,0005 | 0,0000 | 0,0077 / 0,0081 | 0,0076 / 0,0078 | 723 / 2 481 | 729 / 2 486 |

95% intervaly společného D (blokový bootstrap po foliích):
ZL3b ey−dy [−0,0006; 0,0067], hy−dy [−0,0011; 0,0065];
IT2a ey−dy [0,0037; 0,0106], hy−dy [0,0042; 0,0116].

E podle koncovky (společný průměr přes směry, tilt):
ZL3b dy 0,0001 (n 2 136), ey 0,0030 (n 1 221), hy 0,0027
(n 534), ky −0,0023 (n 195), ty −0,0032 (n 118);
IT2a dy 0,0000 (n 2 481), ey 0,0071 (n 1 530), hy 0,0078
(n 723), ky −0,0034 (n 242), ty −0,0083 (n 149).
(ZL3b E_ey/E_hy jsou průměrem přes směry, z nichž jeden je
vynulovaný volbou γ = 0 — viz níže.)

### Co oprava čištění udělala s daty

| | ZL3b | IT2a |
|---|---|---|
| Řádků celkem | 5 451 | 5 440 |
| Řádků popisků (@L v lokusu) | 406 | 397 |
| Tokenů v popiscích | 423 | 443 |
| Bariérových slotů | 3 965 | 160 |
| z toho `{...}` (ligatura) | 427 | 0 |
| z toho `[...]` (nejisté čtení) | 776 | 0 |
| z toho token s `?` | 226 | 160 |
| z toho ostatní (apostrofy) | 24 | 0 |
| Čárkových bariér (nejistá mezera) | 2 697 | 0 |
| Duplicitních lokusů | 0 | 0 |
| Trojic staré čištění → nové čištění | 28 703 → 22 532 (−21,5 %) | 28 177 → 28 012 (−0,6 %) |

Zaniklých trojic (staré čištění je vytvořilo, nové ne):

| | ZL3b | IT2a |
|---|---|---|
| Zaniklo celkem | 6 171 | 165 |
| přes bariérový slot | 4 021 | 158 |
| z toho přes čárku | 3 882 | 0 |
| z toho přes `{...}` | 27 | 0 |
| z toho přes `[...]` | 55 | 0 |
| z toho přes `?` | 89 | 158 |
| z toho přes apostrofový úsek | 20 | 0 |
| z popisků | 12 | 7 |
| nezarovnatelné (staré čištění slova sloučilo) | 2 138 | 0 |
| Nových trojic, které staré čištění nemělo | 0 | 0 |

Poznámky k tabulce: jedna trojice může překročit víc druhů
bariér najednou (proto součet podle druhů 4 073 > 4 021).
„Nezarovnatelné" jsou hlavně úseky, u nichž staré čištění
smazalo závorkový obsah a zbytek vzalo jako slovo
(např. `[cth:oto]res` → staré `res`, nové celý úsek
bariéra; `ok[a:o]in` → staré `okin`). Opravené trojice jsou
ostrou podmnožinou starých — žádná trojice nevznikla nově.

Dva rozdíly mezi přepisy, které oprava odhalila: IT2a v textu
vůbec nepoužívá čárky, `{...}` ani `[...]` (nejisté mezery
a čtení v něm nejsou vyznačeny), takže se ho oprava téměř
nedotkla (−0,6 % trojic, jen `?` a popisky). ZL3b naopak
nese všechna vyznačení nejistoty, a proto ztratilo 21,5 %
trojic — většinou přes čárky (3 882). Shoda trojic mezi
přepisy stoupla z 60,6 % (16 710 / 27 566 lokusů) na 64,5 %
(13 399 / 20 779 lokusů): trojice přes nejistá místa, kde se
přepisy nejvíc rozcházejí, vypadly.

## Proč je v ZL3b jeden směr nulový: křehkost volby γ

Toto je hlavní metodický nález přepočtu, nezávislý na verdiktu:

- Vnitřní split (folio mod 8, jen na tréninku) vybírá γ
  z {0; 0,25; 0,5; 0,75; 1,0; 1,5; 2,0}. Pro ZL3b, směr
  trénink mod 2/3 → test mod 0/1, je vnitřní ΔLL:
  γ=0: 0,0000; **γ=0,25: −0,0002**; γ=0,5: −0,0037;
  γ≥0,75 záporné. Vítězí tedy γ = 0 a celý směr je přesně 0.
- Se starým čištěním byl vnitřní ΔLL pro γ=0,25 ještě
  +0,0006 — volba γ byla na hraně už v původním testu
  a oprava čištění ji převrátila. Ztráta trojic je přitom
  rovnoměrná ve všech mod-4 třídách (20,6–22,8 %) i sekcích
  (17,9–29,1 %), takže nejde o chybu parseru v konkrétních
  foliích, ale o šum ve slabém vnitřním signálu.
- **Post-hoc diagnostika** (není součástí verdiktu,
  `test_gamma_diagnostika.py`): stejný směr s pevně daným
  γ = 0,25 dává D(ey,dy) = 0,0068 (p_perm 0,0000,
  E_ey 0,0071, E_dy 0,0003) a D(hy,dy) = 0,0039
  (p_perm 0,114). Signál je tedy v testovacích datech toho
  směru přítomen; vynulovala ho volba γ, ne absence signálu.
  Kdyby oba směry měly γ = 0,25, bylo by společné D pro
  ZL3b ey−dy ≈ 0,0064, tedy nad prahem — ale to je
  diagnostika, ne výsledek testu: kritéria volbu γ předem
  fixují a zpětně se nemění.
- Znaménková shoda po M ve směru B je v ZL3b převrácená
  (podíl 0,16 místo 0,69 ve směru A), protože při γ = 0
  jsou všechny ΔLL přesně 0 a porovnání znamének je
  degenerované. To je artefakt nulového směru, ne nález.

Důsledek pro tým: jakákoli další práce s tilt modelem by
měla volbu γ stabilizovat (např. pevné γ, nebo volba podle
většího vnitřního vzorku), jinak se výsledky budou
převracet jedním krokem. To je ale změna metodiky — patří
do #8 / do nového dodatku kritérií, ne do tohoto přepočtu.

## Řezy 1–8 (společné D, popisně; verdikt nestanovují)

| Řez | ey−dy ZL3b | ey−dy IT2a | hy−dy ZL3b | hy−dy IT2a |
|---|---|---|---|---|
| Sdílená M (d) | 0,0016 (p 0,147) | 0,0054 (p 0,0005) | −0,0026 (p 0,847) | 0,0060 (p 0,0325) |
| Shodné trojice (e) | 0,0038 (p 0,005) | 0,0072 (p 0,0000) | 0,0024 (p 0,145) | 0,0065 (p 0,0145) |
| TOP10 buněk odstraněno (f) | 0,0036 (p 0,0045) | 0,0074 (p 0,0000) | 0,0029 (p 0,0785) | 0,0074 (p 0,001) |
| První polovina řádku | 0,0028 | 0,0074 | 0,0014 | 0,0046 |
| Druhá polovina řádku | 0,0035 | 0,0065 | 0,0055 | 0,0154 |
| Jen Currier B | 0,0046 (p 0,0000) | 0,0096 (p 0,0000) | −0,0015 (p 0,7525) | 0,0019 (p 0,2565) |
| Mimo největší sekci | −0,0002 | 0,0072 | 0,0044 | 0,0053 |
| Tercil četnosti M 1 / 2 / 3 | 0,0042 / 0,0035 / 0,0016 | 0,0085 / 0,0072 / 0,0055 | −0,0006 / 0,0056 / 0,0041 | 0,0043 / 0,0108 / 0,0087 |
| Předchozí token končí na y | 0,0051 | 0,0084 | 0,0046 | 0,0093 |
| Předchozí token jiný | 0,0011 | 0,0062 | 0,0025 | 0,0065 |
| Začátek řádku (bez i−1) | 0,0034 | 0,0063 | 0,0002 | 0,0087 |
| TOP20 M odstraněno | 0,0050 (p 0,0035) | 0,0092 (p 0,0000) | 0,0004 (p 0,455) | 0,0053 (p 0,0305) |

Znaménková shoda po M (podíl M, kde A > B; jen směr A,
protože směr B je v ZL3b degenerovaný γ = 0): ZL3b ey−dy
41/59 (0,69; p_binom 0,0019), hy−dy 21/37 (0,57);
IT2a ey−dy 50/67 (0,75; p 0,0000) a 40/65 (0,62),
hy−dy 30/49 (0,61) a 28/44 (0,64).

Sekundární kontrasty (společné D, popisně; ky/ty n < 300):
ZL3b ey−ky 0,0054 (p 0,0295), ey−ty 0,0063 (p 0,0405),
hy−ky 0,0051 (p 0,0555), hy−ty 0,0061 (p 0,057),
ey−hy 0,0004 (p 0,429); IT2a ey−ky 0,0105 (p 0,002),
ey−ty 0,0154 (p 0,0015), hy−ky 0,0112 (p 0,0025),
hy−ty 0,0161 (p 0,001), ey−hy −0,0007 (p 0,601).
Ey a hy se mezi sebou neliší ani v jednom přepisu.

Paritní split (sekundární kontrola, společné D):
ZL3b ey−dy 0,0050 (p 0,0015), hy−dy 0,0024 (p 0,155);
IT2a ey−dy 0,0048 (p 0,001), hy−dy 0,0039 (p 0,0275).

## G1lr kontrola (z opraveného textu, společné D)

5 simulací bigramového generátoru s resetem na řádku (G1lr),
seedy 0–4, korpus postavený z opraveně vyčištěného ZL3b
(popisky vyřazeny, páry jen mezi sousedními slovními sloty).
Maximum společného D přes 5 simulací:

| Kontrast | max společného D (G1lr) | Pozorované D ZL3b / IT2a |
|---|---|---|
| ey−dy | 0,0000 | 0,0031 / 0,0071 |
| hy−dy | 0,0002 | 0,0027 / 0,0079 |

Podmínka (c) platí pro oba kontrasty v obou přepisech.
(Původní test: maximum průměrného D 0,0 pro oba kontrasty.)

## Kalibrace — falešná pozitivita a MDE

**Falešná pozitivita:** na nulové úrovni (populační D = 0)
je míra detekcí 0/10 pro oba kontrasty (detekce =
D_joint > 0,004 a p_spolecne < 0,01). Permutační nulové
rozdělení je kalibrované konstrukcí; G1lr kontrola viz výše.

**MDE (minimální detekovatelný efekt společného D):**
vložená lag-2 vazba známé síly metodou z v2
(`test_lag2_v2_kalibrace.py`), aplikovaná na společné D.
Vazba je vložena jen pro -ey a -hy (každá ke svému cílovému
počátečnímu znaku), -dy bez vazby; 10 replikátů na úroveň,
500 permutací, celá procedura (vnitřní volba γ, mod-4 split
oba směry, společné D). Populační D je spočítáno přesně
(KL mezi tiltovaným a netiltovaným rozdělením Y).

| Populační D(ey,dy) | beta | Dosažené D(hy,dy) | Detekce ey−dy | Detekce hy−dy |
|---|---|---|---|---|
| 0,000 | 0,0000 | 0,0000 | 0/10 | 0/10 |
| 0,002 | 0,1505 | 0,0020 | 0/10 | 0/10 |
| 0,004 | 0,2108 | 0,0040 | 0/10 | 0/10 |
| 0,008 | 0,2944 | 0,0079 | 1/10 | 1/10 |
| 0,015 | 0,3974 | 0,0148 | 1/10 | 3/10 |
| 0,030 | 0,5509 | 0,0296 | **8/10** | 7/10 |

**MDE ey−dy = 0,030; MDE hy−dy > 0,030** (ani na úrovni
0,030 nedosáhlo 8/10 detekcí). Obě hodnoty jsou vysoko nad
prahem 0,004 — test v tomto uspořádání není dost citlivý
na to, aby rozdíl o velikosti prahu spolehlivě zachytil.

Dvě poznámky k MDE, které je potřeba přiznat:

- **Cílová písmena.** Kalibrace cílí na nejčastější
  počáteční znaky (ey → `o`, hy → `c`). Náhodná mapa ze
  seed 7 z metody v2 dává pro ey/hy vzácná cílová písmena
  (`g`, `v`; P(Y|M) ≈ 0,00008), u nichž vyhlazování
  tilt-odhadu (add-1) vloženou vazbu téměř vymaže —
  v rychlé zkoušce s mapou seed 7 nebyla při populačním
  D = 0,008 zachycena žádná detekce. MDE s nejčastějšími
  cíli je proto ta příznivější (nižší) varianta; se
  vzácnými cíli by vyšla ještě vyšší.
- **Křehkost γ se promítá i do MDE.** I při populačním
  D = 0,030 je detekce jen 8/10 (ey) a 7/10 (hy), přestože
  procedura vloženou vazbu v jednotlivých směrech zachytí
  (diagnostika na jednom syntetickém korpusu: směr A
  E_ey = 0,0078 při populaci 0,008). Ztráta detekcí jde
  zčásti na vrub volby γ = 0 ve směru B, která se
  v syntetických replikátech opakuje. MDE tedy měří
  citlivost testu tak, jak je zapsán — včetně této
  křehkosti — a ta je nízká.

Společná kalibrace s Karlem (#8, heterogenní generátor)
proběhne po sjednocení vstupu; do té doby je verdikt
podmíněný kontrolou G1lr, jak stanoví dodatek.

## Co výsledek znamená a co ne

- **Přežil rozdíl opravu čištění?** V IT2a ano beze zbytku
  (D 0,0071 / 0,0079, všechny podmínky (a)–(f) platí).
  V ZL3b je pozorovaný rozdíl po opravě menší (0,0031 /
  0,0027) — ale ne proto, že by oprava odstranila signál:
  ve směru A je D(ey,dy) 0,0060 a D(hy,dy) 0,0053, tedy
  na úrovni původního testu; pád společného D je dán
  nulovým směrem B (volba γ). Samotné čištění tedy rozdíl
  nezničilo; zničila ho nestabilita jednoho kroku procedury.
- **NEROZHODNUTO není „žádný rozdíl".** Nesplnění prahu
  není důkaz stejného chování — zvlášť když MDE ukazuje,
  že test by rozdíl o velikosti prahu stejně většinou
  nezachytil.
- **NEROZHODNUTO není ani „rozdíl".** Podmínky (a), (b)
  a (d) v ZL3b neplatí a MDE je nad prahem; nelze proto
  tvrdit, že -ey/-hy nesou víc než -dy.
- Rozdíl dál vypadá jako jev Currier B v IT2a (řez jen B:
  ey−dy 0,0096), ale v ZL3b je řez jen B pro hy−dy záporný
  (−0,0015) — nejednotné.
- Nic z toho nerozlišuje operátor od jazyka, formulí ani
  heterogenního generátoru; to rozhodne až #8.

## Omezení

Převzatá z dodatku a z původních kritérií, plus nová:

- Žádná folia nejsou dosud nevyužitá jako testovací;
  potvrzení je metodické, ne datové.
- Přepisy ZL3b a IT2a nejsou nezávislé korpusy.
- Brána ≥ 20 zužuje test na častá prostřední slova.
- Bariérové čištění je konzervativní volba: trojice přes
  nejisté místo se zahazují, i když by v originále mohly
  být sousední; dopad je vyčíslen srovnáním se starým
  čištěním, ne odhadem.
- Shoda trojic mezi přepisy je po opravě 64,5 % —
  transkripční artefakt nelze tímto přepočtem vyloučit.
- Heterogenní bigramový generátor se testuje souběžně
  v #8; tento přepočet sám nerozhoduje, zda je rozdíl
  slučitelný s bigramovým generováním.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
- **Nové: volba γ vnitřním splitem je křehká** (viz výše);
  jeden krok může vynulovat celý směr. MDE to zahrnuje.
- **Nové: řádky folií `fRos`** (161 řádků v ZL3b, z toho
  116 popisků) přeskočí starý i nový parser stejně
  (regulární výraz vyžaduje `f` + číslo), protože nemají
  číselné folio ani sekci. Jejich tokeny do žádného testu
  nevstupují — v obou variantách stejně.
- **Nové: úseky s apostrofem** (25 v ZL3b, 0 v IT2a,
  např. `qo'ky`) dodatek explicitně neřeší; jsou brány
  konzervativně jako bariérové sloty, aby se přes ně
  nespojovala sousední slova.
- **Nové: úsek se závorkou připojenou k písmenům**
  (např. `[cth:oto]res`, `ok[a:o]in`, `{ck}eo`; 1 146
  v ZL3b) je celý jeden bariérový slot — konzervativní
  výklad dodatku („token obsahující ?" analogicky).
- **Nové: kalibrace MDE cílí na nejčastější počáteční
  znaky** (viz výše); s náhodnou mapou seed 7 by MDE
  vyšlo ještě vyšší.
- **Nové: společná statistika** váží směry počty
  testovacích trojic s X2 v {A,B} (pro každou masku
  zvlášť); p_spolecne páruje permutace podle indexu k.
  Párování je přípustné, protože testovací množiny směrů
  jsou disjunktní a permutace se losují nezávisle.

## Soubory a reprodukovatelnost

- `test_parser_oprava.py` — opravený parser + 5
  jednotkových testů (všechny prošly před hlavním výpočtem).
- `test_rodina_y_prepocet.py` — celý přepočet, spustitelný
  bez ručních zásahů (`--quick` pro kouřový test).
- `rodina_y_prepocet.json` — výsledky pro každý přepis
  a směr zvlášť i společné agregace, srovnání staré/nové,
  G1lr, kalibrace MDE, mechanická kontrola verdiktu.
- `test_gamma_diagnostika.py` — post-hoc diagnostika
  (nucené γ = 0,25 ve směru B ZL3b), není součástí verdiktu.
- `test-rodina-y.md` — původní zpráva, označena „čeká na
  ověření"; čísla nezměněna.
- Opravený parser, přesná definice trojic, metriky a verze
  kódu se předají Karlovi do #8 (hash commitu po uložení).
- Nic z tohoto přepočtu nebylo nahráno na GitHub.
