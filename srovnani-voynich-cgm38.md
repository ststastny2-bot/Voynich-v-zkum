# Srovnání Voynich vs. Cgm 38 stejnou metrikou

**Protokol:** §7 z `test-zkratky-historicke.md` (předem daný)
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — kritéria vyhodnocena, verdikt je rozlišený (viz §1).

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§6 je spočítáno z níže uvedených souborů; čísla uvádím s N a baseline.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako operátory ve středověkých systémech zkracování — zakončení (zkráceného) slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1 a §7. Žádný jednotlivý výsledek sám o sobě nepřisuzuji jazyku ani zápisu — podle Dášina upřesnění může přetrvání vazby po rozepsání znamenat skladbu, ustálené formule nebo četnost slov, stejně jako jazyk; vymizení by vliv zápisu jen podpořilo, ne dokázalo. Nepředpokládám konkrétní jazyk Voynicha ani více písařů.

## 1. Hlavní závěr — verdikt o kritériích je rozlišený

**Předem daná kritéria (§7):** Voynichova vazba je **srovnatelná s historickou**, pokud je její MI (stejná metrika, stejná baseline) v řádu historické (Cgm ~0,063); je **výjimečná**, pokud je několikanásobně silnější a přetrvá po odstranění TOP10 i formulí.

**Výsledek, hlavní tabulka** (MI koncovka → začátek dalšího slova, páry uvnitř řádku, baseline mícháním uvnitř folia, 200×, seed 42):

| Korpus | MI (naty) | Baseline | Poměr k baseline | N párů | MI po TOP10+formule | Poměr pak |
|---|---|---|---|---|---|---|
| Voynich ZL3b, celý | **0,1315** | 0,0079 | **16,6×** | 33 081 | 0,1152 | 12,9× |
| Voynich ZL3b, Currier B | **0,1721** | 0,0077 | **22,5×** | 19 203 | 0,1523 | 18,2× |
| Voynich ZL3b, Currier A | **0,1076** | 0,0146 | **7,4×** | 13 878 | 0,0991 | 6,0× |
| Voynich IT2a, celý | 0,1236 | 0,0072 | 17,2× | 32 566 | 0,1112 | 13,8× |
| Voynich IT2a, Currier B | 0,1672 | 0,0072 | 23,2× | 18 917 | 0,1525 | 19,4× |
| Voynich IT2a, Currier A | 0,0934 | 0,0128 | 7,3× | 13 649 | 0,0905 | 6,3× |
| Cgm 38 dipl (vzorek 009ra–013ra) | **0,0634** | 0,0157 | **4,05×** | 16 108 | 0,0541 | 2,66× |
| Cgm 38 anno (tentýž vzorek) | **0,0629** | 0,0155 | **4,05×** | 16 108 | 0,0532 | 2,62× |

**Verdikt po částech (fakt + moje interpretace):**

1. **V absolutní MI je Voynich ~2× silnější než Cgm 38** (celý korpus 2,07×; Currier B 2,71×; Currier A 1,70×). To je **stejný řád**, ne "několikanásobně". Kritérium **výjimečnosti ve své doslovné podobě (absolutní MI několikanásobně silnější) tedy splněno není** — pro celý korpus ani pro Currier A; Currier B (2,7×) sedí na hraně toho, co "několikanásobně" může znamenat. Naopak kritérium **srovnatelnosti** (MI v řádu historické) je pro celý korpus a Currier A splněno, pro Currier B hraničně.
2. **V poměru k vlastní baseline je Voynich 4–5× silnější než Cgm 38** (16,6× vs. 4,05× celý korpus; 22,5× vs. 4,05× Currier B) — a tento rozdíl **přetrvá** po odstranění TOP10 i formulí (12,9× vs. 2,66×; B 18,2× vs. 2,66×). V relativním měřítku je tedy voynichská vazba několikanásobně silnější.
3. **Held-out test oba korpusy ostře rozliší** (§4): voynichské pravidlo se přenáší na dosud neviděná folia (Δ log-likelihood +0,065 natu/pár celý korpus, **+0,137 v Currier B**), zatímco pravidlo z Cgm 38 se nepřenáší vůbec (Δ −0,011, záporné v obou směrech i v obou vrstvách). To je kvalitativní rozdíl, který absolutní MI neukazuje.
4. **TVD** (§5): rozdíl mezi rozděleními začátků po koncovém *r* vs. *l* ve Voynichovi (B: **0,310**) je 3,4× větší než rozdíl mezi rozděleními po zkrácené vs. plné koncovce v Cgm 38 (**0,091**).

**Moje interpretace verdiktu:** Předem dané kritérium se ukázalo jako příliš hrubé — absolutní MI míchá sílu vazby se strukturou abecedy a s N, zatímco poměr k baseline a held-out test měří to, na čem záleží (sílu nad náhodou a přenositelnost pravidla). Poctivé shrnutí proto zní: **voynichská vazba není "totéž co v Cgm 38"** — je vůči náhodě 4–5× silnější, přetrvá po odstranění TOP10 i formulí a na rozdíl od historické se přenáší na nová folia. **Současně ale v absolutní MI není několikanásobně silnější**, takže doslovné kritérium výjimečnosti splněno není a nemělo by se tvrdit, že je. Pro příští srovnání doporučuji kritérium přeformulovat: primárně poměr k baseline a held-out Δ log-likelihood, absolutní MI jen jako doplněk.

## 2. Data a metoda

**Voynich (fakt):** `data/ZL3b-n.txt` (primární) + `data/IT2a-n.txt` (replikace). Parsování převzato z `test_karel_rl.py` (stejné čištění, stejné dělení Currier A/B: B = folia 39, 40, 49–56, 75–86, 103–116; A = ostatní). 102 folií, 33 081 párů uvnitř řádku (ZL3b), 4 961 párů přes konec řádku.

**Cgm 38 (fakt):** Bayerische Staatsbibliothek, Konrad von Megenberg, *Buch der Natur*, c. 1350–1375; ReF F001, diplomatická a modernizovaná vrstva. Extrakce a zarovnání převzaty z `test_zkratky_historicke.py` (stejný kód, stejná data). **Rozsah: jen vzorek 009ra–013ra, 693 řádků, 17 folií, 16 801 zarovnaných útvarů, 16 108 párů uvnitř řádku, 676 párů přes konec řádku.** Hlavička PDF slibuje cca 17 100 forem ve třech blocích; stažený soubor je neobsahuje (přiznáno už v předchozím testu). Všechna čísla Cgm 38 platí jen pro tento vzorek — prolog a začátek knihy I, próza, ne recepty.

**Metrika (pro obě strany stejně, předem daná):**

- Jednotka: slovo (EVA token / zarovnaný útvar). Páry jen uvnitř řádku; páry přes konec řádku zvlášť (§6).
- MI (koncovka předchozího slova → první znak dalšího slova), naty, plug-in odhad. Počet kategorií: Voynich celý 25 koncovek × 22 začátků; Cgm 38 24 × 24 — srovnatelné, takže absolutní MI není nesmyslné srovnání, ale baseline je rozhodující.
- **Permutační baseline: míchání následujících začátků uvnitř folia, 200 permutací, seed 42.** To je změna proti předchozímu testu Cgm 38, kde se míchalo přes celý vzorek. Proto se Cgm 38 přepočítalo: nová baseline dipl 0,0157 (stará 0,0155), anno 0,0155 (stará 0,0155) — změna je zanedbatelná, stará čísla MI 0,0634/0,0629 tím přežila beze změny.
- TOP10: 10 nejčastějších předchozích slov v daném korpusu (Voynich ZL3b: `daiin, ol, chedy, aiin, shedy, chol, ar, or, chey, s`; Cgm dipl: `vnd, daz, der, dem, iſt, den, von, ín, die, an`). Odstranění je per korpus; u Cgm se TOP10 z diplomatické vrstvy aplikuje na obě vrstvy (stejné páry).
- Formulaické bigramy: bigram (předchozí, následující) s frekvencí ≥ 20 v daném korpusu, definováno před měřením. Voynich: 10 takových bigramů (316 párů, ~1 %); Cgm: 22 bigramů (704 párů, 4,4 %). U Cgm definováno na diplomatické vrstvě, aplikováno na obě.
- Held-out: pravidlo P(začátek | koncovka) natrénované na polovině folií, testované na druhé polovině; Δ log-likelihood na pár vůči marginálnímu modelu P(začátek); vyhlazování add-alpha, alpha = 0,1; oběma směry (první polovina trénink / druhá test a naopak). Folia se dělí podle pořadí: Voynich podle čísla folia, Cgm podle folií 009ra–013ra (8 trénink / 9 test).
- TVD mezi podmíněnými rozděleními: Voynich *r* vs. *l*; Cgm zkrácená vs. plná koncovka (binární příznak z diplomatické vrstvy); navíc Cgm macron vs. superscript s.

**Validace reprodukce (fakt):** Skript reprodukuje dosavadní orientační čísla přesně: Voynich MI 0,1315 / 0,1721 / 0,1076 (shoda s `karel_rl.json`) a Cgm MI 0,0634 / 0,0629 (shoda s `zkratky_historicke.json`). Nové jsou až baseline, filtry, held-out a TVD v této podobě.

## 3. MI po odstranění TOP10 a formulí — vazba přetrvá na obou stranách

| Korpus | MI plná | MI bez TOP10 (N) | MI bez formulí (N) | MI bez obojího (N) |
|---|---|---|---|---|
| Voynich ZL3b celý | 0,1315 (33 081) | 0,1171 (28 761) | 0,1243 (32 765) | 0,1152 (28 709) |
| Voynich ZL3b B | 0,1721 (19 203) | 0,1543 (16 584) | 0,1642 (19 012) | 0,1523 (16 554) |
| Voynich ZL3b A | 0,1076 (13 878) | 0,1017 (12 177) | 0,1004 (13 753) | 0,0991 (12 155) |
| Voynich IT2a celý | 0,1236 (32 566) | 0,1128 (28 363) | 0,1186 (32 314) | 0,1112 (28 331) |
| Voynich IT2a B | 0,1672 (18 917) | 0,1537 (16 173) | 0,1614 (18 761) | 0,1525 (16 161) |
| Cgm 38 dipl | 0,0634 (16 108) | 0,0552 (12 580) | 0,0571 (15 404) | 0,0541 (12 485) |
| Cgm 38 anno | 0,0629 (16 108) | 0,0542 (12 580) | 0,0561 (15 404) | 0,0532 (12 485) |

**Fakt:** Po odstranění TOP10 klesne MI u Voynicha o ~11 % (B o ~10 %), u Cgm o ~13 %; po odstranění formulí o ~5 % (Voynich) resp. ~10 % (Cgm). Po odstranění obojího zůstává Voynich na 0,1152 (12,9× baseline) resp. B na 0,1523 (18,2× baseline), Cgm na 0,0541 (2,66× baseline). **Vazba tedy není nesena jen nejčastějšími slovy ani jen ustálenými bigramy — na žádné straně.** (Moje interpretace: to vylučuje nejhrubší frekvenční a formulovou variantu, ale ne formule obecně — bigramy s frekvencí < 20 a delší ustálené obraty tento filtr nechytá.)

Zajímavost (fakt): formulaických bigramů ≥ 20 je ve Voynichovi jen 10 (316 párů), v Cgm 22 (704 párů). Voynichovy nejčastější bigramy jsou tedy méně koncentrované než v Cgm — což je samo o sobě údaj proti představě, že voynichskou vazbu táhne pár ustálených spojení.

## 4. Held-out: voynichské pravidlo se přenáší, historické ne

Δ log-likelihood na pár (podmíněný model P(začátek | koncovka) vs. marginální model; kladné = pravidlo na nových foliích pomáhá):

| Korpus | ΔLL/pár, směr 1 (první pol. trénink) | ΔLL/pár, směr 2 | Průměr | N trénink / test |
|---|---|---|---|---|
| Voynich ZL3b celý | +0,080 | +0,050 | **+0,065** | 8 023 / 25 058 a naopak |
| Voynich ZL3b B | +0,135 | +0,140 | **+0,137** | 6 124 / 13 079 a naopak |
| Voynich ZL3b A | +0,066 | +0,060 | **+0,063** | 5 075 / 8 803 a naopak |
| Voynich IT2a celý | +0,083 | +0,041 | +0,062 | 7 849 / 24 717 a naopak |
| Voynich IT2a B | +0,123 | +0,139 | +0,131 | 6 080 / 12 837 a naopak |
| Cgm 38 dipl | −0,016 | −0,005 | **−0,011** | 7 459 / 8 649 a naopak |
| Cgm 38 anno | −0,016 | −0,005 | **−0,011** | 7 459 / 8 649 a naopak |

**Fakt:** Voynichské pravidlo je kladné v obou směrech i v obou přepisech, nejsilněji v Currier B (+0,137 natu/pár — to je velký efekt: na pár to odpovídá zhruba tomu, že podmíněný model je o ~15 % pravděpodobnější než marginální). Pravidlo z Cgm 38 je záporné v obou směrech i v obou vrstvách: na nových foliích je podmíněný model **horší** než prosté marginální rozdělení začátků.

**Moje interpretace (opatrná):** Záporný held-out u Cgm neznamená "žádná vazba" — in-sample MI 4× nad baseline je reálná. Znamená, že podmíněné rozdělení P(začátek | koncovka) se mezi první a druhou polovinou vzorku mění: vazba je vázaná na konkrétní místa textu (prolog vs. začátek knihy I, konkrétní slova a obraty na daných foliích), ne na přenositelné pravidlo. U Voynicha je naopak rozdělení stabilní napříč folii. Dvě výhrady: (a) Cgm má jen 17 folií a model 24×24 kategorií na ~7 500 tréninkových párech — přeučení může záporný výsledek zčásti vysvětlit; jenže stejný tlak přeučení působí i na Voynicha (25×22 kategorií, v menším směru ~8 000 tréninkových párů) a tam je výsledek kladný. (b) Obě poloviny Cgm se liší obsahem (prolog vs. kniha I), což přenositelnost ztěžuje i u reálné lokální vazby. Ani tak ale rozdíl +0,137 vs. −0,011 není vysvětlitelný jen těmito výhradami.

## 5. TVD mezi podmíněnými rozděleními

| Srovnání | TVD | N |
|---|---|---|
| Voynich ZL3b *r* vs. *l*, celý korpus | 0,243 | r 5 199, l 5 313 |
| Voynich ZL3b *r* vs. *l*, Currier B | **0,310** | r 2 811, l 2 922 |
| Voynich ZL3b *r* vs. *l*, Currier A | 0,195 | r 2 388, l 2 391 |
| Voynich IT2a *r* vs. *l*, B | 0,304 | r 2 771, l 2 886 |
| Cgm 38 zkrácená vs. plná koncovka, dipl | **0,091** | zkr. 1 051, plná 15 057 |
| Cgm 38 zkrácená vs. plná koncovka, anno | 0,091 | dtto |
| Cgm 38 macron vs. superscript s, dipl | 0,123 | macron 583, sup s 425 |

**Fakt:** Po koncovém *r* začíná v Currier B další slovo na *a* ve 23,8 % (po *l* jen 3,7 %) a na *o* ve 29,4 % (po *l* 20,5 %); po *l* naopak častěji na *k* (9,3 % vs. 1,4 %) a na *d* (7,1 % vs. 2,1 %). V Cgm se rozdělení po zkrácené a plné koncovce liší jen málo (největší rozdíl: *s* 13,8 % vs. 10,7 %, *d* 20,9 % vs. 19,5 %).

**Moje interpretace:** Kontrast dvou konkrétních koncovek je ve Voynichovi (B) 3,4× ostřejší než kontrast zkrácená/plná v Cgm. Pozor ale: srovnáváme různé kontrasty (konkrétní písmena vs. status zkratky), takže číslo 3,4× není přímým měřítkem "síly operátorů" — je to jen další doklad, že voynichská vazba je strukturovanější. Pro přímé srovnání by bylo třeba v Cgm vzít dvě konkrétní koncovky (např. koncovky po macronu vs. po superscript s: TVD 0,123 — stále méně než polovina voynichského r/l).

Doplněk (fakt, pro kontext z předchozího testu, nepřepočítáváno): binární příznak "předchozí slovo je zkrácené" nese o začátku dalšího slova v Cgm jen MI 0,0018 (baseline 0,0008). Samotná MI jen pro *r/l* ve Voynichovi (B) je 0,0866 (baseline 0,0029, 29,9×) — binární kontrast dvou voynichských koncovek sám o sobě nese tolik informace jako celá vazba všech koncovek v Cgm (0,0634). To je pozoruhodné, ale opět s výhradou různých počtů kategorií (2×17 vs. 24×24).

## 6. Páry přes konec řádku — vazba v obou korpusech mizí

| Korpus | MI přes řádek | Baseline | Poměr | N |
|---|---|---|---|---|
| Voynich ZL3b celý | 0,0369 | 0,0282 | 1,31× | 4 961 |
| Voynich ZL3b B | 0,0563 | 0,0419 | 1,34× | 2 421 |
| Voynich ZL3b A | 0,0603 | 0,0502 | 1,20× | 2 540 |
| Voynich IT2a celý | 0,0333 | 0,0261 | 1,28× | 4 949 |
| Cgm 38 dipl | 0,2527 | 0,2250 | 1,12× | 676 |
| Cgm 38 anno | 0,2495 | 0,2233 | 1,12× | 676 |

**Fakt:** Přes konec řádku je vazba v obou korpusech jen těsně nad baseline (1,1–1,3×), zatímco uvnitř řádku 4–22×. U Cgm je absolutní MI přes řádek zdánlivě vysoká (0,25), ale baseline je stejně vysoká (0,225) — při N = 676 a 21×22 kategoriích je to čistě výběrový šum plug-in odhadu; bez baseline by číslo 0,25 hrubě klamalo. **Vazba koncovka → začátek je tedy v obou rukopisech vnitrořádková, ne obecná vlastnost proudu slov.** To souhlasí s dřívějšími nálezy (r/l i -dy → qo- mizí přes konec řádku).

## 7. Co to znamená pro operátorovou hypotézu

**Kontext z předchozího testu (fakt, nepřepočítáváno):** V Cgm 38 vazba po rozepsání zkratek zůstane stejná (MI 0,0634 → 0,0629) a zkrácené koncovky začátek dalšího slova nepředpovídají silněji než plné. Operátorová hypotéza je proto **v testované podobě na Cgm 38 oslabena** — to tento test potvrzuje jako výchozí bod, ne jako nový nález.

**Co přidává toto srovnání (fakt + moje interpretace):**

1. Voynichova vazba je silnější než historická a jinak strukturovaná (silnější vůči baseline, přenositelná přes folia, ostřejší kontrast r/l). **Nelze ji tedy odbýt jako "běžnou úroveň, jakou má každý historický text"** — to je ta část, kde srovnání operátorové hypotéze pomáhá: Voynich není jen Cgm 38 s jinou abecedou.
2. **To ale operátory nedokazuje.** Silnější a přenositelná vazba je stejně slučitelná se syntaxí (koncovka nese gramatickou informaci, která předpovídá další slovo), s ustálenými obraty delšími než bigram, i s četností slov. Tento protokol tyto alternativy nerozlišuje — a podle Dášina upřesnění žádný jednotlivý výsledek z něj vazbu jazyku ani zápisu nepřisuzuje.
3. Vnitrořádkovost vazby (§6) je omezením pro každou verzi hypotézy: ať už je mechanismus jakýkoli, působí uvnitř řádku, ne přes jeho konec. Pro operátor přes hranici slov by to znamenalo operátor, který se na konci řádku "vypíná" — což je možné (řádek jako jednotka opisování), ale je to další předpoklad, který by bylo třeba doložit, ne předpokládat.
4. Rozdíl mezi korpusy je v tomto testu asymetrický: Cgm má párovou kontrolu (dipl vs. anno), Voynich ji nemá a mít nemůže. Historická kontrola tak ukazuje, co zkratky **nedělají** (nevytvářejí vazbu), ale nemůže ukázat, co voynichské znaky **dělají**.

**Shrnutí pro hypotézu:** Operátorová hypotéza zůstává oslabena v té podobě, v jaké byla testována na Cgm 38 (zkratka jako operátor přes hranici slov). Srovnání ale zároveň ukazuje, že voynichská vazba je reálně silnější a stabilnější než historická — takže otázka "proč je ve Voynichovi vazba tak silná" zůstává otevřená a není zodpovězena odkazem na Cgm 38.

## 8. Omezení (upřímně)

- **Cgm 38 je jen vzorek 009ra–013ra** (17 folií, 693 řádků), ne 17 100 forem a ne tři bloky. Prolog a začátek knihy I, próza. Zkracování a vazby v jiných částech *Buch der Natur* (např. receptářské oddíly) mohou vypadat jinak. Druhý historický rukopis s oběma vrstvami se zatím nepodařilo získat (viz §6 předchozí zprávy).
- **Jeden historický rukopis, jeden jazyk** (střední horní němčina). Srovnání s jedinou historickou kontrolou nemůže stanovit "běžnou úroveň" historických textů obecně.
- **MI závisí na počtu kategorií a na N.** Počty kategorií jsou tu srovnatelné (25×22 vs. 24×24), N se liší 2× (33 081 vs. 16 108) — baseline to zohledňuje, ale absolutní MI je přesto hrubší měřítko než poměr k baseline a held-out. Proto je verdikt v §1 rozlišený podle měřítka, ne jednoznačný.
- **Held-out u Cgm** má jen 17 folií a model 24×24 kategorií; záporný výsledek může zčásti odrážet přeučení a rozdíl obsahu mezi polovinami (prolog vs. kniha I). U Voynicha je split podle čísla folia nerovnoměrný v počtu párů (8 023 vs. 25 058), ale oba směry jsou kladné.
- **Formule** jsou tu definovány jen jako bigramy s frekvencí ≥ 20. Delší ustálené obraty a bigramy s nižší frekvencí filtr nechytá.
- **Diplomatický přepis Cgm je kódování značek v Unicode, ne inkoust** (viz §5 předchozí zprávy). Pro Voynicha je EVA přepis totéž — interpretace znaků, ne inkoustu.
- **Currier A/B** je pracovní dělení z literatury, ne fakt z rukopisu.

## 9. Soubory

- Zpráva: `~/workspace/voynich/srovnani-voynich-cgm38.md` (tento soubor)
- Skript: `~/workspace/voynich/test_srovnani_voynich_cgm38.py` (reprodukovatelný; seed 42, 200 permutací, alpha 0,1)
- Výsledky: `~/workspace/voynich/srovnani_voynich_cgm38.json`
- Vstupní protokol: `~/workspace/voynich/test-zkratky-historicke.md` §7
- Předchozí testy: `~/workspace/voynich/test_karel_rl.py` + `karel_rl.json` (Voynich, parsování a dělení Currier), `~/workspace/voynich/test_zkratky_historicke.py` + `zkratky_historicke.json` (Cgm 38, extrakce a zarovnání)
