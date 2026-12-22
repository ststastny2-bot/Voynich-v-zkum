# Tematický katalog opakovaných skupin — v1 (22. 12. 2026)

**Stav: popisný inventář, nikoli potvrzený výklad.** Navazuje na [#12, tematickou sondu](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/12#issuecomment-7954005870), pravidla katalogu byla zapsána [před sestavením](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/12#issuecomment-7954220031).

- [Úplný katalog jednotlivých výskytů (TSV)](katalog-opakovanych-skupin-v1.tsv): 5594 datových řádků; jeden řádek = jeden maximální běh v příslušném přepisu a způsobu členění. Jde o dvě vrstvy nad dvěma přepisy téhož rukopisu, nikoli 5594 nezávislých výskytů.
- [Reprodukční skript (Node.js)](katalog-opakovanych-skupin-v1.cjs): `node poznamky-dasa/katalog-opakovanych-skupin-v1.cjs` obnoví TSV a vypíše souhrnná čísla do standardního výstupu.
- [ZL3b](../data/ZL3b-n.txt) blob `2a4533ab9bdfa85db9bad602d590978953055df1`, [IT2a](../data/IT2a-n.txt) blob `4d6d3f2537b1f507a257529b49c94af7d6e03446`.
- Pouze 19 kalibračních folií: 3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108. H = herbář; B = lázně (82/84); S58 = hvězdičky 58; R = závěrečné texty, pracovně recepty (106/108). Jde o konvenční tematické označení, nikoli překlad. Farmaceutický a astronomický/kosmologický oddíl nejsou zastoupeny. 80 hodnoticích folií není součástí výpočtu.
- `A` = doslovné jednotlivé znaky EVA; `B` = alternativní grafická segmentace (přednostně c[ktpf]h, ch, sh, potom samostatné znaky). B je pracovní segmentace, nikoli jisté paleografické čtení.

## Metoda a čtení katalogu

Vstupní prozaické řádky P0, Pt, P; odstranit `<%>` a `<$>` před dělením na tečce, `<->` a `<~>`. Přijmout pouze celé segmenty odpovídající [a-z]+; ostatní jsou bariéry. Reprodukováno: ZL3b 753 řádků, 5412 jistých tokenů, 552 vyřazených segmentů; IT2a 752 řádků, 6292 tokenů, 6 vyřazených segmentů. Jde o přísnou popisnou sondu, **ne** auditovaný parser pro potvrzující test #18.

Maximální skupina délky ≥2 je uložena včetně počtu jednotek, offsetu (0 = začátek v EVA kódu) a levého / pravého zbytku L/R. Složené chch má délku 2 ve vrstvě B. Položka LR vznikne prostým odečtením celé opakované skupiny; četnosti L, R a LR jsou počty přesných samostatných tokenů ve slovníku daného přepisu těchto 19 folií. Prázdný zbytek má prázdnou četnost; 0 znamená, že neprázdný zbytek se jako celý token nenašel. L/R jsou grafické části, ne prokázané morfémy.

Předchozí a následující token musí být jistý a ve stejném řádku, oddělen přímo tečkou. Přes mezeru s ilustrací, `<~>`, nečitelný segment, nejistý oddělovač ani konec řádku se nedoplňuje. Prázdné pole = nedostupný jistý soused. Sousedé jsou pouze kontext k budoucímu posouzení, nikoli statistický test. Pozice segmentu je pořadí všech segmentů v řádku včetně vyřazených (od 1). Stav originálu je u všech záznamů NEOVERENO; čtení originálů se provede samostatně.

## Tematické rozložení

Počet jistých tokenů v oddílech:

| Přepis | H | B | S58 | R | Celkem |
|---|---:|---:|---:|---:|---:|
| ZL3b | 2146 | 1011 | 607 | 1648 | 5412 |
| IT2a | 2470 | 1166 | 729 | 1927 | 6292 |

### ZL3b
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ii | A | 279 (130.01) | 74 (73.19) | 58 (95.55) | 194 (117.72) | 605 | 605 | 185 |
| ii | B | 279 (130.01) | 74 (73.19) | 58 (95.55) | 194 (117.72) | 605 | 605 | 185 |
| iii | A | 7 (3.26) | 2 (1.98) | 0 (0.00) | 3 (1.82) | 12 | 12 | 11 |
| iii | B | 7 (3.26) | 2 (1.98) | 0 (0.00) | 3 (1.82) | 12 | 12 | 11 |
| ee | A | 121 (56.38) | 143 (141.44) | 36 (59.31) | 332 (201.46) | 632 | 634 | 222 |
| ee | B | 121 (56.38) | 143 (141.44) | 36 (59.31) | 332 (201.46) | 632 | 634 | 222 |
| eee | A | 14 (6.52) | 5 (4.95) | 2 (3.29) | 25 (15.17) | 46 | 46 | 38 |
| eee | B | 14 (6.52) | 5 (4.95) | 2 (3.29) | 25 (15.17) | 46 | 46 | 38 |
| eeee | A | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| eeee | B | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| oo | A | 6 (2.80) | 0 (0.00) | 0 (0.00) | 5 (3.03) | 11 | 11 | 11 |
| oo | B | 6 (2.80) | 0 (0.00) | 0 (0.00) | 5 (3.03) | 11 | 11 | 11 |
| ll | A | 1 (0.47) | 1 (0.99) | 0 (0.00) | 2 (1.21) | 4 | 4 | 3 |
| ll | B | 1 (0.47) | 1 (0.99) | 0 (0.00) | 2 (1.21) | 4 | 4 | 3 |
| chch | B | 2 (0.93) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 2 | 2 | 2 |
| ss | A | 3 (1.40) | 1 (0.99) | 1 (1.65) | 2 (1.21) | 7 | 7 | 7 |
| ss | B | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| hh | A | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| aa | A | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (0.61) | 1 | 1 | 1 |
| aa | B | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (0.61) | 1 | 1 | 1 |

### IT2a
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ii | A | 311 (125.91) | 81 (69.47) | 70 (96.02) | 227 (117.80) | 689 | 689 | 199 |
| ii | B | 311 (125.91) | 81 (69.47) | 70 (96.02) | 227 (117.80) | 689 | 689 | 199 |
| iii | A | 9 (3.64) | 4 (3.43) | 0 (0.00) | 3 (1.56) | 16 | 16 | 15 |
| iii | B | 9 (3.64) | 4 (3.43) | 0 (0.00) | 3 (1.56) | 16 | 16 | 15 |
| ee | A | 131 (53.04) | 154 (132.08) | 40 (54.87) | 358 (185.78) | 683 | 684 | 242 |
| ee | B | 131 (53.04) | 154 (132.08) | 40 (54.87) | 358 (185.78) | 683 | 684 | 242 |
| eee | A | 17 (6.88) | 8 (6.86) | 4 (5.49) | 30 (15.57) | 59 | 59 | 48 |
| eee | B | 17 (6.88) | 8 (6.86) | 4 (5.49) | 30 (15.57) | 59 | 59 | 48 |
| eeee | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| eeee | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| oo | A | 7 (2.83) | 0 (0.00) | 0 (0.00) | 4 (2.08) | 11 | 11 | 11 |
| oo | B | 7 (2.83) | 0 (0.00) | 0 (0.00) | 4 (2.08) | 11 | 11 | 11 |
| ll | A | 1 (0.40) | 1 (0.86) | 0 (0.00) | 3 (1.56) | 5 | 5 | 4 |
| ll | B | 1 (0.40) | 1 (0.86) | 0 (0.00) | 3 (1.56) | 5 | 5 | 4 |
| chch | B | 2 (0.81) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 2 | 2 | 2 |
| ss | A | 2 (0.81) | 1 (0.86) | 0 (0.00) | 2 (1.04) | 5 | 5 | 5 |
| ss | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| hh | A | 9 (3.64) | 2 (1.72) | 2 (2.74) | 0 (0.00) | 13 | 13 | 11 |
| mm | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| mm | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| dd | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| dd | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |

## Samostatnost krajních částí a shoda přepisů (vrstva B)
Počet jednotlivých běhů, u nichž má neprázdný fragment samostatný přesný token (čitatel/jmenovatel). Sloupec shoda = počet různých dvojic řádek × celý tvar se stejnou skupinou v obou přepisech z celkového počtu dvojic v daném přepisu. Nejde o nezávislou replikaci. Poslední dva sloupce ukazují, zda bezpečný soused vůbec existuje.

| Přepis | Skupina | L | R | LR | Shodné řádky × tvary | Levý soused | Pravý soused |
|---|---|---:|---:|---:|---:|---:|---:|
| ZL3b | ii | 181/605 | 24/605 | 223/605 | 541/580 | 441/605 | 482/605 |
| ZL3b | iii | 2/12 | 1/12 | 5/12 | 12/12 | 9/12 | 9/12 |
| ZL3b | ee | 413/630 | 605/628 | 414/634 | 548/595 | 516/634 | 549/634 |
| ZL3b | eee | 31/43 | 44/45 | 26/46 | 42/46 | 36/46 | 38/46 |
| ZL3b | eeee | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 |
| ZL3b | oo | 4/10 | 8/11 | 0/11 | 10/11 | 9/11 | 8/11 |
| ZL3b | ll | 2/2 | 2/2 | 4/4 | 4/4 | 4/4 | 1/4 |
| ZL3b | chch | 1/1 | 2/2 | 2/2 | 2/2 | 0/2 | 2/2 |
| ZL3b | ss | 0/1 | 0/0 | 0/1 | 1/1 | 1/1 | 0/1 |
| ZL3b | aa | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| IT2a | ii | 208/689 | 35/689 | 304/689 | 541/660 | 556/689 | 603/689 |
| IT2a | iii | 4/16 | 1/16 | 6/16 | 12/16 | 12/16 | 13/16 |
| IT2a | ee | 465/677 | 654/677 | 457/684 | 548/644 | 586/684 | 653/684 |
| IT2a | eee | 38/56 | 57/58 | 30/59 | 42/59 | 49/59 | 56/59 |
| IT2a | eeee | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| IT2a | oo | 4/10 | 9/11 | 1/11 | 10/11 | 9/11 | 9/11 |
| IT2a | ll | 2/3 | 3/3 | 4/5 | 4/5 | 5/5 | 2/5 |
| IT2a | chch | 1/1 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 |
| IT2a | ss | 0/1 | 0/0 | 0/1 | 1/1 | 1/1 | 0/1 |
| IT2a | mm | 0/1 | 0/0 | 0/1 | 0/1 | 1/1 | 0/1 |
| IT2a | dd | 0/1 | 1/1 | 1/1 | 0/1 | 1/1 | 1/1 |

## První vodítka pro další obrazovou kontrolu (bez výkladu)

- oo: oba přepisy 11 tokenů, deset shodných míst/tvarů; v obou vzorkovaných lázeňských foliích žádný, v herbáři a závěrečných textech ano. Spojený zbytek LR je doložen pouze u 0/11 a 1/11 jednotlivých běhů.
- ll: po odečtení skupiny zůstává samostatný token u 4/4 a 4/5 běhů; oba přepisy sdílejí čtyři řádkové lokusy (ne čtyři nezávislé experimenty). Např. oll → o; llod → od; llchey → chey. Zkontrolovat proti originálům a nepřeceňovat malé počty.
- chch: obě doložené varianty jsou v herbáři (f17r.8 dchchy; f29r.2 chchoty); LR doložen 2/2 v obou přepisech.
- eeee: qoeeeety f87r.13 v obou přepisech; samotný vzniklý zbytek po odečtení je doložený v obou kalibračních slovnících. Zkontrolovat počet reálných tahů na snímku.
- ss/hh: doslovná vrstva A často zachytí hranici složeného znaku. Ve vrstvě B zůstane jediný ss (choross f15r.11), hh žádný.
- aa, mm, dd: vzácné a zapsané jen v jednom přepisu; definitivní grafický inventář vyžaduje ověření originálu.

## Omezení a další krok

Popisné mapování selektovaného vzorku: žádné inferenční testování, přisuzování významu, výběr jazykové předlohy, ani nezávislá replikace. L/R nejsou dopředu předpokládané předpony či přípony. Shody samostatných zbytků mohou souviset s krátkostí a četností. Sousední tokeny mohou být různé v obou přepisech. Heterogenita žánru, Currier, písaře, folia a pozice není od sebe oddělena. Nejbližší krok: prioritně ověřit v originále vzácné a mezi přepisy sporné případy, potom doplnit obrazovou evidenci s odkazy a nejistotou. Formální následné testy až po validaci #18 a schválených kritériích; 80 hodnoticích folií zůstává nedotčeno. **Verdikt o funkci skupin: NEROZHODNUTO.**

— Dáša
