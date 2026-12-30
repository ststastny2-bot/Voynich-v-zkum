# Jednoduché, zdvojené a ztrojené varianty ve stejném rámci — 30. 12. 2026

**Popisná explorace #12, schválená Standou; postup zapsán před výpočtem v komentáři 8215687375.** Navazuje na `okoli-skupin-v2.md`. Žádný nový inferenční test, žádný nový přístup k obsahu 80 folií, žádná změna pravidel v2/#18 a žádné významy.

## Vstupy a kontrola

Pin `66313819edc7e080e13084179c392bd2ff3157d1`, dva přepisy (Git blob ZL3b `2a4533ab9bdfa85db9bad602d590978953055df1`, IT2a `4d6d3f2537b1f507a257529b49c94af7d6e03446`), oba katalogy v2 (5594 a 1017 řádků, správné blob ID). Obsah přepisů získán konektorem; před zpracováním textu odfiltrovány všechny nepovolené řádky podle samotného ID folia. Byla spočtena jen povolená próza 19 a popisky 19 + 71–73. Čtyři slovníky přesně reprodukovány včetně SHA-256 kanonického JSON:

| vrstva/přepis | řádky | jisté tokeny | vyřazené segmenty | typy | SHA-256 |
|---|---:|---:|---:|---:|---|
| P ZL3b | 753 | 5412 | 552 | 1971 | 7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d |
| P IT2a | 752 | 6292 | 6 | 2242 | 9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4 |
| popisky ZL3b | 326 | 611 | 422 | 417 | 3507e00799d96f73640940adca061a8d0a14f7e137e3c99dec2df269caf3a871 |
| popisky IT2a | 325 | 1119 | 29 | 713 | 09645101e95da5804ac30d4ad323f53a286fa7f0a4c807990177b34628e2b235 |

Navíc u všech katalogových řádků ověřeny L/R/LR četnosti a maximální segmentace; ve všech agregacích četnost kotevního tokenu odpovídá počtu běhů v katalogu. Reprodukční skript `jednoduche-varianty-v2.cjs` (Node.js; při spuštění kontroluje SHA-256 všech čtyř zdrojových souborů). Skutečný výpočet v JS nad obsahem z GitHub konektoru s ověřením blob ID, čtyř slovníkových SHA-256, počtů a vnitřních kontrol; samotný Node CLI zatím nezávisle nespouštěn. Spuštění z kořene: `node poznamky-dasa/jednoduche-varianty-v2.cjs . poznamky-dasa`.

## Metoda

Kotva = pozorovaný maximální běh délky ≥2, jednotka u (v B např. ch jako celek), přesný rámec (L,R) odděleně. Pro každý různý rámec v daném rozsahu počítáme existující tokeny L+u^n+R pro n=0..4; u n≥1 nová segmentace musí zachovat tutéž maximální skupinu ve stejném offsetu a okolí. n=0 je pouhá konkatenace LR (může mít jinou segmentaci), nikoli doklad skutečného odstranění při psaní. NA = kandidát není v daném členění přípustný; 0 = přípustný tvar ve vzorku nenalezen. Rámce bez kotev ≥2 nejsou ve jmenovateli: jde o analýzu výběru existujících opakování, nikoli odhad pro všechny tokeny/znaky. Skupiny se nesčítají přes režimy A/B, přepisy, překrývající se rozsahy či kotevní délky. Výstupy: `-frames.tsv` 8492 datových řádků, `-summary.tsv` 541. V popiscích samostatné sekce, typy lokusu, panely i dostupná část vodních znamení (Rak/Štír; bez Ryb). Předem vymezená sonda nezahrnuje výběr významu ani novou statistickou významnost.

## Výsledky

**Próza, segmentace B: různé rámce, v nichž jsou všechny 1, 2 i 3 varianty přítomny:** rodina i 8 ZL3b / 10 IT2a, 8 společných; rodina e 11 / 13, 11 společných. Celkem **19 společných přesných rámců**. Žádný rámec s celou řadou 1–4. Ve vrstvě popisků rodina i 0/0, e 3/4 a 2 společné (chey/cheey/cheeey a tey/teey/teeey). Dva přepisy jsou zápisy jednoho rukopisu, nikoli nezávislé vzorky; společný rámec neznamená nezávislou replikaci významu.

### Příklady (počet výskytů, ZL3b / IT2a)

| tvar 1 | četnost | tvar 2 | četnost | tvar 3 | četnost |
|---|---:|---|---:|---|---:|
| ain | 6/8 | aiin | 47/74 | aiiin | 2/2 |
| dain | 30/32 | daiin | 132/146 | daiiin | 1/1 |
| qokain | 37/36 | qokaiin | 48/48 | qokaiiin | 1/1 |
| qokey | 23/25 | qokeey | 69/72 | qokeeey | 7/7 |
| qokedy | 66/69 | qokeedy | 79/82 | qokeeedy | 1/1 |
| okey | 18/18 | okeey | 33/36 | okeeey | 1/2 |

Rámec qok + y má navíc tvar bez e, qoky, 22/23 výskytů. V koupelovém oddílu B jsou všechny 0/1/2/3 (11/12, 11/11, 23/26, 3/3); v receptovém R rovněž (1/1, 10/12, 35/35, 3/3). V rostlinném H je qokey ve vzorku nenalezen v obou přepisech, přesto mají qoky, qokeey a qokeeey (6/6, 5/5, 1/1). To je zajímavá formální nerovnoměrnost, nikoli důkaz odlišné funkce. Pro rámec a+n jsou všechny tři kladné délky v H a R; qokedy/qokeedy/qokeeedy jsou všechny v B.

### Podíl rámců s jednoznakovou variantou (počet / rámce s příslušnou kotvou)

| kotva (próza, B) | ZL3b | IT2a |
|---|---:|---:|
| ii | 43/185 | 46/199 |
| iii | 8/11 | 10/15 |
| ee | 106/224 | 116/243 |
| eee | 12/38 | 14/48 |
| eeee | 0/1 | 0/1 |
| oo | 6/11 | 8/11 |
| ll | 2/3 | 2/4 |
| chch | 2/2 | 2/2 |

Jmenovatel je počet různých dvojic (L,R) pro přesnou kotvu, ne počet unikátních slov (např. ee může mít víc běhů v jednom tokenu). U vzácných skupin chch, ll, oo jsou např. choty/chchoty (6/6 a 1/1), dchy/dchchy (3/3 a 1/1), ol/oll (49/73 a 2/2), qos/qoos (1/1 a 1/1). U aa/dd je jednoduchá varianta nalezena jen v tom přepisu, v němž byla nalezena kotva (chodal/chodaal, tchdy/tchddy); mm a rr nemají doloženou jednoduchou variantu v příslušném rámci. hh/ss jsou citlivé na segmentaci (A/B), proto samostatné údaje ve výstupu, nikoli jisté paleografické dvojice. eeee má v próze v obou přepisech 1 rámec a v popiscích také 1; v žádném není jednoduchá varianta. Všechny výsledky jsou popisné pro povolený výběr; příčinu, jazyk ani význam neprokazují.

## Návaznost

Adam: nezávisle reprodukovat výstupy a ověřit úplnost rámců i čtyři slovníky. Karel: při již zadané obrazové kontrole zkusit najít originální příklady ze stejného rámce a odlišného počtu tahů (např. qok + y v B/R a a+n v H/R), s přesnými lokusy pouze v povolených foliích. Teprve poté případně předem registrovat samostatný test, který rozliší fyzický počet tahů, grafémovou/morfologickou alternaci a pozici. Zatím žádný nový závěr o funkci či hypotéze padělku; **NEROZHODNUTO**.

— Dáša
