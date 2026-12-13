# Test Marlandova klíče — benátská italština

**Datum:** 9. 12. 2026
**Testovaná teze:** Marland (březen 2026): rukopis je středověká benátská italština, zašifrovaná třívrstvou homofonní substitucí (Onset–Root–Suffix). 173 potvrzených slov, 93,7 % pokrytí korpusu, 85,7 % na slepém testu, 12,3× nad náhodou.
**Zdroj teze:** Marland, T. (2026), *A Three-Layer Homophonic Cipher Encoding Medieval Italian in the Voynich Manuscript*, voynichresearch.com/research-paper.html (working paper, ne recenzovaný článek).

## Co jsem přesně testoval — a co ne

Testoval jsem **pouze publikovaný základní klíč z §3.1–3.3** papíru, tak jak je v něm vytištěn. Ne testoval jsem plný Marlandův pipeline se všemi 13 split pravidly, „generalised compound splitter (232 two-way splits)“, morfemovými splity a dalšími úpravami z §7.6, protože ta pravidla nejsou v papíru úplně vypsána — jsou jen jmenována a jejich efekt je popsán jako přírůstek pokrytí.

To je zásadní omezení tohoto testu, které uvádím předem:
- **Pokud plný pipeline opravdu dosahuje 93,7 %, můj test ho nevyvrací.** Můj test ukazuje, co dělá samotný základní klíč.
- **Pokud základní klíč sám o sobě nedává ani crib, ani pokrytí, pak je tvrzení o klíči v §3 neúplné nebo nekonzistentní** — a důkazní břemeno je na autorovi, aby plný pipeline zveřejnil reprodukovatelně.

## Metodika

Skript: `~/workspace/voynich/test_marland.py`
Data: ZL3b-n.txt (primární) a IT2a-n.txt (replikace), staženo z voynich.nu, formát IVTFF 2.0.
Seed náhodné kontroly: 7.

### Dekodér — implementace pouze z publikovaných tabulek

**Onset (§3.1, nejdelší shoda první):**
`cth→co, ckh→go, cph→vo, cfh→mo, pch→pe, dch→de, tsh→de, tch→de, lch→al, lk→al, ch→p, sh→p, qo→qu, ol→lo, ot→to, ok→no`

**Root (§3.2, zleva doprava, digraf `ai→o` první):**
`l→e, n→e, k→a, e→e, o→l, t→t, r→r, d→d, i→n, y→s, s→l, a→o`
+ `dy→le` jako root-initial digraf (Marlandův druhý crib, §4.1)
+ slovo-koncové `r→e` (Pravidlo 3)
+ suffix `-dy→le`, `-y→-a` pokud předchozí dekódovaný znak je souhláska, jinak vypuštění (Pravidlo 2)
+ elize: root `a/ai` po onsetu končícím samohláskou se vypouští (Pravidlo 1, zjednodušeně)

**Co jsem NEimplementoval:** 13 split pravidel, compound splitter, „vowel-sharing“, „m-suffix absorption“, „OE fusions“ apod. — nejsou v papíru specifikována jako úplný seznam.

**Slovník pro měření pokrytí:** Marlandův vlastní seznam 173 potvrzených slov z §6, přepsaný z tabulek papíru (lo, leone, pone, que, quale, pele/pelle, qua, done, sta, sale, … až po mola, oca, onne, pala, pera, por, sleale, so, stole, toro, vola, colla, colmo, colore, dose, fora, ha, nonne, palmo, paone, polme, polva, vos). To je **cirkulární kontrola** — slovník byl vytvořen ze stejných mapování. Proto jsem zároveň provedl náhodnou kontrolu se stejným slovníkem a stejným dekodérem.

**Předem daná kritéria (před spuštěním):**
1. Crib `alaiiin → leone` musí vyjít z publikovaných mapování bez dodatečných úprav.
2. Pokrytí na held-out foliích (f34r, f99r, f78r, f68r, f72r, f101r) musí být blízko Marlandovým číslům 87,4 %, 88,0 %, 86,5 %, 91,1 %, 75,5 %, 75,1 %.
3. Poměr reálné pokrytí / náhodný klíč musí být blízko 12,3×, ne jen 2×.
4. Počet tokenů v korpusu musí odpovídat Marlandovým 51 321.

## Výsledky

### 1. Počty tokenů se neshodují

- ZL3b (můj přepis, stejná metoda jako v předchozích analýzách): **38 817 tokenů** (v předchozí analýze 38 286 po přísnějším čištění; rozdíl je v zacházení s nejistými znaky)
- IT2a: **37 759 tokenů**
- Marland: **51 321 tokenů** (§7.6)

Rozdíl je **+12 504 tokenů (+32 %)** oproti ZL3b. Marland nikde v přečtených částech nevysvětluje, odkud se bere navíc 12,5 tisíce tokenů. V §7.6 uvádí, že morfemové splity produkují dodatečné tokeny „not included in this denominator“, takže split by měl pokrytí spíše snižovat, ne zvyšovat jmenovatele. Tuto neshodu jsem nedokázal vyřešit z papíru — uvádím ji jako otevřenou otázku, ne jako důkaz chyby.

### 2. Crib `alaiiin → leone` NEVYJDE z publikovaných mapování

Můj dekodér:
- `alaiiin → oeonne` (ZL3b, 1 výskyt, folio f72r)
- `dyaiin → leone` (ZL3b, 1 výskyt) — toto vyjde, díky `dy→le` + `aiin→one`

Problém v papíru samotném, §4.1:
> „// EVA: a - l - ai - ii - n // Root: a→ l→e ai→o // Suffix: -iin → -ne (variant of -one) Result: leone“

Segmentace nedává `leone`: `a→ ?`, `l→e` dává „e“, ne „le“. Písmeno `l` ve slově *leone* nemá v této segmentaci zdrojový znak, ledaže by `a→l`, což v root tabulce §3.2 není. V tabulce §6, řádek 2, je přitom uvedeno, že `alaiiin→leone` potvrzuje `l→e, ai→o, n→e, -aiin→-one` — to jsou tři mapování, která dohromady dají „eone“, ne „leone“.

Druhý crib `dyaiin→leone` je čistý, ale je to **jiné EVA slovo pro stejné italské slovo**, ne nezávislé potvrzení prvního cribu — pokud první crib nefunguje, druhý ho nemůže potvrdit.

**Výskyt cribu v korpusu:**
- `alaiiin`: ZL3b **1×**, pouze na **f72r**. IT2a **2×**: f33r a f72r.
- `dyaiin`: ZL3b **1×**, IT2a **1×**.
- f72r je podle literatury **Cancer** (Rak), ne Leo (Lev). Leo je f72v. Pokud by `alaiiin` byl štítek Lva, měl by být na f72v, ne na f72r. To je další nesrovnalost — crib stojí na jediném tokenu, na špatném foliu podle standardního dělení zvěrokruhu.

Ostatní klíčová slova z tabulky §6 můj dekodér reprodukuje správně:
- `daiin → done`, 849× v ZL3b (Marland uvádí 1 199×; poměr 849/38 817 = 2,19 % vs. Marland 1 199/51 321 = 2,34 % — poměrně blízko, absolutní číslo se liší kvůli jinému jmenovateli)
- `cheody → pelle`, 90×; `cheol → pele`, 169×; `qol → que`, 142×; `qokdy → quale`, 6×; `qoky → qua`, 147×
- `chedy → pele`, 507×; `shedy → pele`, 434×

### 3. Vowel-final rate — vyjde, ale je to vlastnost mapování, ne důkaz

- Raw EVA, koncové a/e/i/o: **4,4 %** (ZL3b), 3,6 % (IT2a)
- Raw EVA, koncové a/e/i/o/u/y: **44,7 %**
- Marland tvrdí raw ~35 % — bez definice, co počítá jako samohlásku v EVA, nelze ověřit. Moje dvě definice dávají 4,4 % a 44,7 %, ani jedna 35 %.
- Dekódováno mým core dekodérem: **90,4 %** (ZL3b), **91,2 %** (IT2a) — dokonce více než Marlandových 85,3 %, cíl italštiny 85–95 %.

To znamená: vowel-final test projde snadno, protože mapování jsou navržena tak, aby většina koncových znaků mapovala na samohlásky (`-dy→le`, `-y→a`, `r→e`, `n→e`, `l→e`). Je to **cirkulární** — pravidlo bylo vytvořeno, aby zvýšilo vowel-final rate, a pak se vowel-final rate používá jako důkaz správnosti pravidla.

Marland sám v §7.9 přiznává: dekódovaný korpus má **74,1 % slov končících na `-e`**, vs. italština ~25 %. A v §8.1: dekódovaný výstup má **26,1 % frekvenci pro 'e'** (očekáváno 12,8 %) a **0,0 % pro 'i'** (očekáváno 10,5 %). To jsou velké odchylky od italštiny, které papír vysvětluje benátským dialektem, ale číselně je to +13,3 procentního bodu pro 'e' a -10,5 pro 'i'.

Průměrná délka dekódovaného slova mým dekodérem: **4,11** (ZL3b), 4,20 (IT2a), vs. Marland §7.9: 4,62 vs. italština 4,67. I tady je rozdíl.

### 4. Pokrytí vs. Marlandův slovník — 31 %, ne 93,7 %

ZL3b, core dekodér:
- Úspěšně dekódováno (bez neznámého znaku): **85,9 %** tokenů, selhalo 14,1 % (5 476 tokenů)
- Pokrytí vs. Marland 173 list: **31,3 % všech tokenů**, 36,4 % dekódovaných tokenů
- IT2a: **30,6 %** všech tokenů, 35,9 % dekódovaných

TOP dekódovaných forem (ZL3b): `pele` 1 406, `ple` 1 106, `doe` 936, `oe` 917, `done` 880, `pe` 721, `le` 674, `quaoe` 674, `lo` 638, `toe` 596, `l` 557, `noe` 552, `one` 548, `e` 408, `pee` 369, `quaele` 350, `pa` 331…

Mnoho TOP forem (`ple`, `oe`, `quaoe`, `toe`, `l`, `noe`, `pee`, `quaeele`) **není v Marlandově slovníku** — jsou to italsky znějící, ale neslovníkové řetězce. Dekodér produkuje hodně „italsky vypadajícího“ textu, který není italština.

**Held-out folia (blind test, Marlandova čísla v závorce):**
- f34r: n=149, pokrytí **32,9 %** (Marland 87,4 %)
- f99r: n=194, **33,0 %** (88,0 %)
- f78r: n=295, **36,6 %** (86,5 %)
- f68r: n=251, **21,9 %** (91,1 %)
- f72r: n=379, **27,2 %** (75,5 %)
- f101r: n=226, **45,1 %** (75,1 %)
- f80r: n=446, **33,0 %** (Marland §7.4: 93,7 %)
- f44v: n=100, **38,0 %** (86,4 %)
- f75r: n=418, **38,5 %**

IT2a replikace dává stejné řády: f34r 30,6 %, f99r 31,5 %, f78r 37,8 %, f68r 23,0 %, f72r 28,3 %, f101r 41,8 %.

Rozdíl je **40–65 procentních bodů** na každém foliu. To nelze vysvětlit jen jiným čištěním přepisu.

**Možná vysvětlení (obě uvádím, nerozhoduji mezi nimi bez plného kódu):**
(a) Plný Marlandův pipeline se split pravidly opravdu zvedne pokrytí z 31 % na 93,7 % — pak je ale 62 procentních bodů pokrytí v pravidlech, která nejsou v papíru specifikována, a test není reprodukovatelný z papíru.
(b) Pokrytí 93,7 % je dosaženo tím, že se jeden EVA token rozseká na 2–3 italská slova a každé se počítá jako hit — pak jmenovatel 51 321 nedává smysl a pokrytí není srovnatelné s mým měřením „jeden token = jedno slovo“.

### 5. `pele` — 1 552, ne 3 856

Můj core dekodér: `pele/pelle` celkem **1 552 tokenů (4,0 %)** v ZL3b, 1 558 v IT2a.
Marlandova stránka Findings tvrdí: „*pele* (skin) appears 3,856 times“.

Rozdíl je 2,5×. Ani součet `cheody (90) + cheol (169) + chedy (507) + shedy (434) = 1 200` nedává 3 856. Aby se dosáhlo 3 856, musel by pipeline rozsekávat i jiná slova na `pele` jako součást, nebo počítat i `ple`, `pee` apod. jako `pele`. Z papíru to nelze ověřit.

### 6. Náhodná kontrola — 2,17×, ne 12,3×

100 náhodných klíčů, stejný dekodér, stejný Marlandův slovník, vzorek 5 000 tokenů na pokus:
- ZL3b: náhodný průměr **14,4 %**, max **28,2 %**, min 9,2 %
- Reálný klíč: **31,3 %**
- Poměr reálné / náhodné: **2,17×**
- IT2a: reálné 30,6 %, náhodné průměr 13,5 %, max 21,8 %, poměr **2,26×**

Marland §7.7 tvrdí: 139 typů, 7 251 tokenů (19,24 % token rate), náhodný průměr 353,4 tokenů, max 1 763, poměr 12,3× typů a 20,5× tokenů, p<0,001.

Pozor na vnitřní nesrovnalost v jeho vlastních číslech: 7 251 / 51 321 = **14,1 %**, ne 19,24 %. A 7 251 tokenů je daleko od 93,7 % pokrytí (to by bylo ~48 000 tokenů). To znamená, že randomizační test v §7.7 měří něco jiného než pokrytí v §7.6 — pravděpodobně jen 139 typů z Session 10, bez split pravidel. Pokud je to tak, pak 12,3× platí jen pro tu podmnožinu, ne pro plné 93,7 % pokrytí.

Můj náhodný test ukazuje, proč je náhodná baseline tak vysoká: Marlandův slovník obsahuje velmi krátká, frekventovaná italská slova (`e, lo, le, or, al, pe, po, no, la, se, sa, da, do, re, ta`…). Náhodný klíč, který mapuje EVA znaky na samohlásky a pár souhlásek, tato krátká slova trefí často i náhodou. Max náhodného klíče 28,2 % je jen o 3,1 procentního bodu pod reálným 31,3 %.

## Celkový závěr testu

**Marlandova teze v podobě, jak je publikována v §3, se mi nepodařilo reprodukovat.**

1. **Crib nefunguje:** `alaiiin → leone` nevyjde z publikovaných mapování (dává `oeonne`). Funguje jen druhý, alternativní zápis `dyaiin → leone`, a to na jediném tokenu.
2. **Pokrytí nefunguje:** core klíč dává 31 % místo 93,7 %, na held-out foliích 22–45 % místo 75–91 %.
3. **Náhodná kontrola nefunguje v udávané síle:** 2,17× místo 12,3×, náhodné maximum 28,2 % je blízko reálným 31,3 %.
4. **Počty tokenů se neshodují:** 38 817 vs. 51 321 (+32 %).
5. **`pele` se neshoduje:** 1 552 vs. 3 856.

**Co to neznamená:**
- Neznamená to, že Marlandův plný pipeline s split pravidly nemůže fungovat. Ten jsem netestoval, protože není v papíru reprodukovatelně specifikován. Pokud autor zveřejní úplný kód a úplný seznam split pravidel, test se dá zopakovat přesně.
- Neznamená to, že italština je vyloučena. Znamená to, že **tento konkrétní důkaz pro italštinu, jak je v papíru, není reprodukovatelný z papíru samotného**.

**Co to znamená pro další práci:**
- Pokud chceš v Marlandovi pokračovat, další krok je vyžádat / najít jeho úplný dekódovací kód a seznam split pravidel, ne jen papír. Bez toho je test neuzavřený.
- Silnější test než pokrytí proti vlastnímu slovníku by byl: dekódovat held-out folio core klíčem a nechat nezávislého italštináře posoudit, zda vzniklé věty dávají smysl — bez toho, aby věděl, že jde o Voyniche.
- Zvěrokruh jako kotva zůstává dobrý nápad, ale potřebuje všech 12 štítků, ne jeden token. Další krok: extrahovat všech 12 štítků z f70v–f73v z transkripce a otestovat je stejným klíčem.

## Omezení

1. Můj dekodér je zjednodušení. Neimplementoval jsem elizi v plném rozsahu, ani 7 pozičních pravidel v plném rozsahu (např. `ch→cc` vs. `ch→le` v rootu jsem zjednodušil na `cc`), ani split pravidla.
2. Marlandův slovník jsem přepsal ručně z tabulek papíru. Mohlo dojít k překlepu u 1–2 forem z 173, což by změnilo pokrytí maximálně o ~1 procentní bod, ne o 62 bodů.
3. Počty tokenů se liší podle čištění přepisu (38 286 vs. 38 817). To vysvětluje rozdíl ~1 %, ne 32 %.
4. Náhodná kontrola používá stejný slovník jako reálný test — to je záměrně, aby byla srovnatelná. Nezávislý italský slovník (TLIO) jsem neměl k dispozici offline.
5. Nevymýšlel jsem chybějící data. Kde papír neudává úplný seznam pravidel, uvádím to jako chybějící, ne jako číslo.

---
*Skript: ~/workspace/voynich/test_marland.py, výsledky: ~/workspace/voynich/marland_ZL3b.json, marland_IT2a.json*
