# Tematický katalog opakovaných skupin — v2 (29. 12. 2026)

**Stav: popisný inventář, nikoli potvrzený výklad.** Rozšíření v1 podle zamčených
pravidel v2 (22. 12. 2026, `poznamky-adam/katalog-opakovanych-skupin-v2-pravidla-zamcena.md`,
SHA-256 `90daf384ae8d2310fc7f2b67880ab95650a0b513f23f51cd6fb31c8d53730ee1`). Rozsah:
19 kalibračních folií + folia 71–73 (Cc 31, Lz 254 v obou přepisech). **80 hodnoticích
folií není součástí výpočtu.**

- [Úplný katalog hlavní vrstvy (TSV)](katalog-opakovanych-skupin-v2.tsv): 5594 datových řádků; jeden řádek = jeden maximální běh v příslušném přepisu a způsobu členění. Hlavní vrstva je v1 beze změny, pouze s dodatečnými sloupci četností vůči společnému slovníku (§6).
- [Úplný katalog vrstvy popisků (TSV)](katalog-opakovanych-skupin-v2-stitky.tsv): 1017 datových řádků; jeden řádek = jeden maximální běh ve vrstvě popisků, kruhových a radiálních textů.
- [Reprodukční skript (Node.js)](katalog-opakovanych-skupin-v2.cjs): `node poznamky-dasa/katalog-opakovanych-skupin-v2.cjs` obnoví oba TSV, tento report i manifest běhu; při nesouladu s jakoukoli zamčenou hodnotou se zastaví a nic nezapíše.
- [Manifest běhu (JSON)](katalog-opakovanych-skupin-v2-beh.json): všechny ověřené otisky a počty.
- [ZL3b](../data/ZL3b-n.txt) blob `2a4533ab9bdfa85db9bad602d590978953055df1`, [IT2a](../data/IT2a-n.txt) blob `4d6d3f2537b1f507a257529b49c94af7d6e03446`.
- `A` = doslovné jednotlivé znaky EVA; `B` = alternativní grafická segmentace (přednostně c[ktpf]h, ch, sh, potom samostatné znaky). B je pracovní segmentace, nikoli jisté paleografické čtení.

## Technický dodatek k §2 (29. 12. 2026)

Whitelist `poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json` je beze změny;
jeho identita je doložena otiskem celého souboru, SHA-256
`a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c` (git blob SHA-1
`64cf84c6f4ee2d250ee88f9d6b5535c72a519924`; pravidla git blob SHA-1
`67c11e1ab399b0ebd2b65cb1a6ef3306d73593d1`). Původní interní otisk v poli
`whitelist_sha256`, `1a1ec44aba0b0cad134850a58c8b6fcc5d65ea6b85572bf90e919e7d21383fda`,
se běžnou kanonizací nereprodukuje (původní postup není v prohlédnutých zdrojích
doložen; ověřeno nezávisle Adamem i Dášou, #12 komentář 8197277124). Nový otisk
kanonického JSON (bez pole `whitelist_sha256`, klíče setříděné, oddělovače `",", ":"`,
UTF-8) je `db870f45d932ef81a5718736ae22d1610386265f77a58ecbd3aee6f84bbfb8b2`; **není
vydáván za reprodukci historického otisku**. Seznam, kritéria, povolené vrstvy ani
jmenovatele se nemění. Disjunktnost a úplnost 19/80/3 (celkem 102) ověřena přímo
z přepisů; rozšíření výhradně folia 71–73.

## Metoda a čtení katalogu

Vstupní řádky: hlavní vrstva P0, Pt, P; vrstva popisků všechny L\*, C\* a R\*.
Odstranit `<%>` a `<$>` před dělením na tečce, ` <-> ` a ` <~> `. Přijmout pouze celé
segmenty odpovídající [a-z]+; ostatní jsou bariéry. Značky `<!...>` se neodstraňují
(stejný postup jako v1): první segment řádku s takovou značkou je proto vyřazen —
to je doložená příčina asymetrie vyřazených segmentů mezi přepisy (ZL3b 405 proti
IT2a 29 na foliích 71–73). Jde o přísnou popisnou sondu, **ne** auditovaný parser
pro potvrzující test #18.

Maximální skupina délky ≥2 je uložena včetně počtu jednotek, offsetu (0 = začátek
v EVA kódu) a levého / pravého zbytku L/R. Složené chch má délku 2 ve vrstvě B.
Položka LR vznikne prostým odečtením celé opakované skupiny; četnosti L, R a LR
jsou počty přesných samostatných tokenů ve slovníku daného přepisu a dané vrstvy.
Prázdný zbytek má prázdnou četnost; 0 znamená, že neprázdný zbytek se jako celý
token nenašel. L/R jsou grafické části, ne prokázané morfémy.

Předchozí a následující token musí být jistý a ve stejném řádku (u vrstvy popisků
ve stejném lokusu), oddělen přímo tečkou. Přes mezeru s ilustrací, ` <~> `, nečitelný
segment, nejistý oddělovač ani konec řádku se nedoplňuje. Prázdné pole = nedostupný
jistý soused. Sousedé jsou pouze kontext k budoucímu posouzení, nikoli statistický
test. Pozice segmentu je pořadí všech segmentů v řádku včetně vyřazených (od 1).
Stav originálu je u všech záznamů NEOVERENO; čtení originálů se provede samostatně.

Folia 71–73 nemají v žádném z přepisů ani jeden prozaický řádek; hlavní vrstva proto
nepřibírá žádný nový řádek a společný prozaický slovník je totožný se zmrazeným
slovníkem v1 (ZL3b 1971 typů / 5412 tokenů; IT2a 2242 typů / 6292 tokenů). Obě
četnosti se ve výstupu hlavní vrstvy uvádějí — jsou shodné, což skript při běhu
zkontroluje. Slovník vrstvy popisků (povolená folia): ZL3b 417 typů / 611 tokenů;
IT2a 713 typů / 1119 tokenů. Currierův jazyk ani ruka nejsou pro folia 71–73
v hlavičkách doloženy — uvádí se NEZNÁMÉ. Téma folií 71–73: A = astronomická/
astrologická (konvenční označení, nikoli překlad).

## Pokrytí povolených folií

| Vrstva | Přepis | Řádky | Jisté tokeny | Vyřazené segmenty |
|---|---|---:|---:|---:|
| Hlavní (próza, 19 kalibračních folií) | ZL3b | 753 | 5412 | 552 |
| Hlavní (próza, 19 kalibračních folií) | IT2a | 752 | 6292 | 6 |
| Hlavní (próza, folia 71–73) | ZL3b | 0 | 0 | 0 |
| Hlavní (próza, folia 71–73) | IT2a | 0 | 0 | 0 |
| Popisky (19 kalibračních folií) | ZL3b | 41 | 26 | 17 |
| Popisky (19 kalibračních folií) | IT2a | 40 | 45 | 0 |
| Popisky (folia 71–73) | ZL3b | 285 | 585 | 405 |
| Popisky (folia 71–73) | IT2a | 285 | 1074 | 29 |

Vyloučené podtypy prozaických řádků na povolených foliích (shodně v obou přepisech):
P1 27, Pb 10, Pc 4, Pr 3. Pokrytí povoleného oddílu bez prózy se uvádí jako skutečné
pokrytí (0 prozaických řádků, 0 jistých tokenů), nikoli nula znaků.

## Tematické rozložení — hlavní vrstva (próza)

Počet jistých tokenů v oddílech (beze změny proti v1):

| Přepis | H | B | S58 | R | Celkem |
|---|---:|---:|---:|---:|---:|
| ZL3b | 2146 | 1011 | 607 | 1648 | 5412 |
| IT2a | 2470 | 1166 | 729 | 1927 | 6292 |

### ZL3b — hlavní vrstva
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| aa | A | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (0.61) | 1 | 1 | 1 |
| aa | B | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (0.61) | 1 | 1 | 1 |
| chch | B | 2 (0.93) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 2 | 2 | 2 |
| ee | A | 121 (56.38) | 143 (141.44) | 36 (59.31) | 332 (201.46) | 632 | 634 | 222 |
| ee | B | 121 (56.38) | 143 (141.44) | 36 (59.31) | 332 (201.46) | 632 | 634 | 222 |
| eee | A | 14 (6.52) | 5 (4.95) | 2 (3.29) | 25 (15.17) | 46 | 46 | 38 |
| eee | B | 14 (6.52) | 5 (4.95) | 2 (3.29) | 25 (15.17) | 46 | 46 | 38 |
| eeee | A | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| eeee | B | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| hh | A | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| ii | A | 279 (130.01) | 74 (73.19) | 58 (95.55) | 194 (117.72) | 605 | 605 | 185 |
| ii | B | 279 (130.01) | 74 (73.19) | 58 (95.55) | 194 (117.72) | 605 | 605 | 185 |
| iii | A | 7 (3.26) | 2 (1.98) | 0 (0.00) | 3 (1.82) | 12 | 12 | 11 |
| iii | B | 7 (3.26) | 2 (1.98) | 0 (0.00) | 3 (1.82) | 12 | 12 | 11 |
| ll | A | 1 (0.47) | 1 (0.99) | 0 (0.00) | 2 (1.21) | 4 | 4 | 3 |
| ll | B | 1 (0.47) | 1 (0.99) | 0 (0.00) | 2 (1.21) | 4 | 4 | 3 |
| oo | A | 6 (2.80) | 0 (0.00) | 0 (0.00) | 5 (3.03) | 11 | 11 | 11 |
| oo | B | 6 (2.80) | 0 (0.00) | 0 (0.00) | 5 (3.03) | 11 | 11 | 11 |
| ss | A | 3 (1.40) | 1 (0.99) | 1 (1.65) | 2 (1.21) | 7 | 7 | 7 |
| ss | B | 1 (0.47) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |

### IT2a — hlavní vrstva
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| chch | B | 2 (0.81) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 2 | 2 | 2 |
| dd | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| dd | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| ee | A | 131 (53.04) | 154 (132.08) | 40 (54.87) | 358 (185.78) | 683 | 684 | 242 |
| ee | B | 131 (53.04) | 154 (132.08) | 40 (54.87) | 358 (185.78) | 683 | 684 | 242 |
| eee | A | 17 (6.88) | 8 (6.86) | 4 (5.49) | 30 (15.57) | 59 | 59 | 48 |
| eee | B | 17 (6.88) | 8 (6.86) | 4 (5.49) | 30 (15.57) | 59 | 59 | 48 |
| eeee | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| eeee | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| hh | A | 9 (3.64) | 2 (1.72) | 2 (2.74) | 0 (0.00) | 13 | 13 | 11 |
| ii | A | 311 (125.91) | 81 (69.47) | 70 (96.02) | 227 (117.80) | 689 | 689 | 199 |
| ii | B | 311 (125.91) | 81 (69.47) | 70 (96.02) | 227 (117.80) | 689 | 689 | 199 |
| iii | A | 9 (3.64) | 4 (3.43) | 0 (0.00) | 3 (1.56) | 16 | 16 | 15 |
| iii | B | 9 (3.64) | 4 (3.43) | 0 (0.00) | 3 (1.56) | 16 | 16 | 15 |
| ll | A | 1 (0.40) | 1 (0.86) | 0 (0.00) | 3 (1.56) | 5 | 5 | 4 |
| ll | B | 1 (0.40) | 1 (0.86) | 0 (0.00) | 3 (1.56) | 5 | 5 | 4 |
| mm | A | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| mm | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |
| oo | A | 7 (2.83) | 0 (0.00) | 0 (0.00) | 4 (2.08) | 11 | 11 | 11 |
| oo | B | 7 (2.83) | 0 (0.00) | 0 (0.00) | 4 (2.08) | 11 | 11 | 11 |
| ss | A | 2 (0.81) | 1 (0.86) | 0 (0.00) | 2 (1.04) | 5 | 5 | 5 |
| ss | B | 1 (0.40) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 | 1 | 1 |

## Tematické rozložení — vrstva popisků

Počet jistých tokenů v oddílech vrstvy popisků (povolená folia):

| Přepis | H | B | S58 | R | A | Celkem |
|---|---:|---:|---:|---:|---:|---:|
| ZL3b | 2 | 24 | 0 | 0 | 585 | 611 |
| IT2a | 0 | 45 | 0 | 0 | 1074 | 1119 |

Oddíl A = folia 71–73 (Cc 31, Lz 254 řádků v obou přepisech). Na 19 kalibračních
foliích se ve vrstvě popisků vyskytují jen Lx, Ln, Lt (f82: Ln 16, Lt 11; f84:
Ln 11, Lt 2; f17r.13 Lx 1 jen v ZL3b).

### ZL3b — vrstva popisků
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | A | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ee | A | 0 (0.00) | 3 (125.00) | 0 (NaN) | 0 (NaN) | 106 (181.20) | 109 | 111 | 76 |
| ee | B | 0 (0.00) | 3 (125.00) | 0 (NaN) | 0 (NaN) | 106 (181.20) | 109 | 111 | 76 |
| eee | A | 1 (500.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 14 (23.93) | 15 | 15 | 14 |
| eee | B | 1 (500.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 14 (23.93) | 15 | 15 | 14 |
| eeee | A | 0 (0.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (1.71) | 1 | 1 | 1 |
| eeee | B | 0 (0.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (1.71) | 1 | 1 | 1 |
| ii | A | 1 (500.00) | 2 (83.33) | 0 (NaN) | 0 (NaN) | 67 (114.53) | 70 | 70 | 36 |
| ii | B | 1 (500.00) | 2 (83.33) | 0 (NaN) | 0 (NaN) | 67 (114.53) | 70 | 70 | 36 |
| iii | A | 0 (0.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 2 (3.42) | 2 | 2 | 2 |
| iii | B | 0 (0.00) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 2 (3.42) | 2 | 2 | 2 |

### IT2a — vrstva popisků
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | A | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| chch | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| ee | A | 0 (NaN) | 3 (66.67) | 0 (NaN) | 0 (NaN) | 155 (144.32) | 158 | 160 | 109 |
| ee | B | 0 (NaN) | 3 (66.67) | 0 (NaN) | 0 (NaN) | 155 (144.32) | 158 | 160 | 109 |
| eee | A | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 23 (21.42) | 23 | 23 | 20 |
| eee | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 23 (21.42) | 23 | 23 | 20 |
| eeee | A | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| eeee | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| hh | A | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 3 (2.79) | 3 | 3 | 3 |
| hh | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| ii | A | 0 (NaN) | 3 (66.67) | 0 (NaN) | 0 (NaN) | 112 (104.28) | 115 | 115 | 57 |
| ii | B | 0 (NaN) | 3 (66.67) | 0 (NaN) | 0 (NaN) | 112 (104.28) | 115 | 115 | 57 |
| iii | A | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| iii | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| oo | A | 0 (NaN) | 1 (22.22) | 0 (NaN) | 0 (NaN) | 5 (4.66) | 6 | 6 | 6 |
| oo | B | 0 (NaN) | 1 (22.22) | 0 (NaN) | 0 (NaN) | 5 (4.66) | 6 | 6 | 6 |
| rr | A | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |
| rr | B | 0 (NaN) | 0 (0.00) | 0 (NaN) | 0 (NaN) | 1 (0.93) | 1 | 1 | 1 |

## Samostatnost krajních částí a shoda přepisů — hlavní vrstva (vrstva B)

Počet jednotlivých běhů, u nichž má neprázdný fragment samostatný přesný token
(čitatel/jmenovatel). Sloupec „Shoda řádek × tvar" = počet různých dvojic řádek ×
celý tvar se stejnou skupinou v obou přepisech z celkového počtu dvojic v daném
přepisu; sloupec „Shoda podle výskytů" = součet minimálních počtů na klíč
řádek × tvar × skupina (§7). Nejde o nezávislou replikaci. Poslední dva sloupce
ukazují, zda bezpečný soused vůbec existuje.

| Přepis | Skupina | L | R | LR | Shoda řádek × tvar | Shoda podle výskytů | Levý soused | Pravý soused |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ZL3b | aa | 0/1 | 1/1 | 0/1 | 0/1 | — | 1/1 | 1/1 |
| ZL3b | chch | 1/1 | 2/2 | 2/2 | 2/2 | 2/2 | 0/2 | 2/2 |
| ZL3b | ee | 413/630 | 605/628 | 414/634 | 548/595 | 585/634 | 516/634 | 549/634 |
| ZL3b | eee | 31/43 | 44/45 | 26/46 | 42/46 | 42/46 | 36/46 | 38/46 |
| ZL3b | eeee | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 |
| ZL3b | ii | 181/605 | 24/605 | 223/605 | 541/580 | 564/605 | 441/605 | 482/605 |
| ZL3b | iii | 2/12 | 1/12 | 5/12 | 12/12 | 12/12 | 9/12 | 9/12 |
| ZL3b | ll | 2/2 | 2/2 | 4/4 | 4/4 | 4/4 | 4/4 | 1/4 |
| ZL3b | oo | 4/10 | 8/11 | 0/11 | 10/11 | 10/11 | 9/11 | 8/11 |
| ZL3b | ss | 0/1 | 0/0 | 0/1 | 1/1 | 1/1 | 1/1 | 0/1 |
| IT2a | chch | 1/1 | 2/2 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 |
| IT2a | dd | 0/1 | 1/1 | 1/1 | 0/1 | — | 1/1 | 1/1 |
| IT2a | ee | 465/677 | 654/677 | 457/684 | 548/644 | 585/684 | 586/684 | 653/684 |
| IT2a | eee | 38/56 | 57/58 | 30/59 | 42/59 | 42/59 | 49/59 | 56/59 |
| IT2a | eeee | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| IT2a | ii | 208/689 | 35/689 | 304/689 | 541/660 | 564/689 | 556/689 | 603/689 |
| IT2a | iii | 4/16 | 1/16 | 6/16 | 12/16 | 12/16 | 12/16 | 13/16 |
| IT2a | ll | 2/3 | 3/3 | 4/5 | 4/5 | 4/5 | 5/5 | 2/5 |
| IT2a | mm | 0/1 | 0/0 | 0/1 | 0/1 | — | 1/1 | 0/1 |
| IT2a | oo | 4/10 | 9/11 | 1/11 | 10/11 | 10/11 | 9/11 | 9/11 |
| IT2a | ss | 0/1 | 0/0 | 0/1 | 1/1 | 1/1 | 1/1 | 0/1 |

## Samostatnost krajních částí a shoda přepisů — vrstva popisků (vrstva B)

Stejná čtení jako výše; četnosti L/R/LR vůči slovníku vrstvy popisků povolených
folií daného přepisu (§6), nikdy vůči slovníku prózy.

| Přepis | Skupina | L | R | LR | Shoda řádek × tvar | Shoda podle výskytů | Levý soused | Pravý soused |
|---|---|---:|---:|---:|---:|---:|---:|
| ZL3b | ee | 4/109 | 85/108 | 39/111 | 72/103 | 77/111 | 89/111 | 88/111 |
| ZL3b | eee | 1/12 | 13/15 | 4/15 | 6/15 | 6/15 | 14/15 | 9/15 |
| ZL3b | eeee | 0/1 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| ZL3b | ii | 2/70 | 1/70 | 6/70 | 47/62 | 54/70 | 53/70 | 54/70 |
| ZL3b | iii | 1/2 | 0/2 | 0/2 | 1/2 | 1/2 | 2/2 | 2/2 |
| IT2a | chch | 0/0 | 1/1 | 1/1 | 0/1 | — | 1/1 | 1/1 |
| IT2a | ee | 18/157 | 131/160 | 59/160 | 72/153 | 77/160 | 100/160 | 118/160 |
| IT2a | eee | 6/19 | 19/23 | 11/23 | 6/23 | 6/23 | 15/23 | 17/23 |
| IT2a | eeee | 0/1 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| IT2a | hh | 0/1 | 1/1 | 0/1 | 0/1 | — | 1/1 | 1/1 |
| IT2a | ii | 11/115 | 4/115 | 34/115 | 47/102 | 54/115 | 85/115 | 86/115 |
| IT2a | iii | 0/1 | 0/1 | 0/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| IT2a | oo | 0/5 | 4/6 | 1/6 | 0/6 | — | 3/6 | 4/6 |
| IT2a | rr | 0/1 | 0/0 | 0/1 | 0/1 | — | 0/1 | 1/1 |

## Stratifikace samostatného výskytu zbytků podle délky (vrstva B)

Samostatný výskyt LR podle délky zbytku (čitatel/jmenovatel); délka 6+ shrnuje
zbytky délky 6 a více. Žádný důkaz morfému jen z existence zbytku (§8).

### Hlavní vrstva

| Přepis | Skupina | Délka 1 | Délka 2 | Délka 3 | Délka 4 | Délka 5 | Délka 6+ |
|---|---|---|---|---|---|---|---|
| ZL3b | aa | 0/0 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 |
| ZL3b | chch | 0/0 | 1/1 | 1/1 | 0/0 | 0/0 | 0/0 |
| ZL3b | ee | 2/2 | 16/17 | 111/139 | 164/241 | 106/161 | 15/74 |
| ZL3b | eee | 1/1 | 3/5 | 6/13 | 10/14 | 3/9 | 3/4 |
| ZL3b | eeee | 0/0 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 |
| ZL3b | ii | 0/0 | 50/52 | 157/193 | 14/140 | 2/120 | 0/100 |
| ZL3b | iii | 0/0 | 2/2 | 3/6 | 0/2 | 0/2 | 0/0 |
| ZL3b | ll | 2/2 | 1/1 | 0/0 | 1/1 | 0/0 | 0/0 |
| ZL3b | oo | 0/0 | 0/2 | 0/2 | 0/4 | 0/1 | 0/2 |
| ZL3b | ss | 0/0 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 |
| IT2a | chch | 0/0 | 1/1 | 1/1 | 0/0 | 0/0 | 0/0 |
| IT2a | dd | 0/0 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 |
| IT2a | ee | 2/3 | 22/23 | 129/150 | 171/261 | 117/171 | 16/76 |
| IT2a | eee | 2/2 | 5/6 | 9/21 | 8/14 | 3/11 | 3/5 |
| IT2a | eeee | 0/0 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 |
| IT2a | ii | 0/0 | 79/82 | 179/220 | 44/154 | 2/130 | 0/103 |
| IT2a | iii | 0/0 | 2/2 | 3/7 | 1/5 | 0/2 | 0/0 |
| IT2a | ll | 2/2 | 1/1 | 0/0 | 1/1 | 0/1 | 0/0 |
| IT2a | mm | 0/0 | 0/0 | 0/1 | 0/0 | 0/0 | 0/0 |
| IT2a | oo | 0/0 | 0/2 | 0/1 | 1/5 | 0/1 | 0/2 |
| IT2a | ss | 0/0 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 |

### Vrstva popisků

| Přepis | Skupina | Délka 1 | Délka 2 | Délka 3 | Délka 4 | Délka 5 | Délka 6+ |
|---|---|---|---|---|---|---|---|
| ZL3b | ee | 0/0 | 1/5 | 19/35 | 11/29 | 8/19 | 0/23 |
| ZL3b | eee | 1/1 | 1/2 | 1/4 | 1/4 | 0/2 | 0/2 |
| ZL3b | eeee | 0/0 | 0/0 | 0/1 | 0/0 | 0/0 | 0/0 |
| ZL3b | ii | 0/0 | 1/15 | 5/7 | 0/23 | 0/0 | 0/25 |
| ZL3b | iii | 0/0 | 0/1 | 0/0 | 0/1 | 0/0 | 0/0 |
| IT2a | chch | 1/1 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| IT2a | ee | 1/1 | 3/8 | 35/54 | 12/42 | 8/33 | 0/22 |
| IT2a | eee | 1/1 | 4/5 | 4/8 | 1/3 | 1/3 | 0/3 |
| IT2a | eeee | 0/0 | 0/0 | 0/1 | 0/0 | 0/0 | 0/0 |
| IT2a | hh | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/1 |
| IT2a | ii | 0/0 | 25/28 | 9/16 | 0/35 | 0/4 | 0/32 |
| IT2a | iii | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 | 0/0 |
| IT2a | oo | 0/0 | 0/0 | 0/0 | 1/5 | 0/0 | 0/1 |
| IT2a | rr | 0/0 | 0/0 | 0/0 | 0/0 | 0/1 | 0/0 |

## Omezení a další krok

Popisné mapování povoleného vzorku: žádné inferenční testování, přisuzování významu,
výběr jazykové předlohy, ani nezávislá replikace. L/R nejsou dopředu předpokládané
předpony či přípony. Shody samostatných zbytků mohou souviset s krátkostí a četností.
Sousední tokeny mohou být různé v obou přepisech. Heterogenita žánru, Currier,
písaře, folia a pozice není od sebe oddělena. Rozdíly mezi skupinami jsou
rodinově specifické; žádný jednotný význam podle počtu tahů z nich neplyne.
Nejbližší krok: nezávislý audit v2 stejným způsobem jako audit v1 (nezávislá
reimplementace, porovnání řádek po řádku) před jakýmkoli výkladem; potom obrazová
kontrola vzácných a mezi přepisy sporných případů. Formální následné testy až po
validaci #18 a schválených kritériích; 80 hodnoticích folií zůstává nedotčeno.
**Verdikt o funkci skupin: NEROZHODNUTO.**

— Adam
