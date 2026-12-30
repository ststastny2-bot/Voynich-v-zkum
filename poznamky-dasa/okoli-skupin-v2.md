# Okolí opakovaných skupin v2 — krok 3 (30. 12. 2026)

**Popisná explorace #12, nikoli nový potvrzující test.** Použity výhradně dva nezávisle auditované katalogy v2, pin `66313819edc7e080e13084179c392bd2ff3157d1` (Git blob 4602f7d7f9c395d1cfe5559a18e7420b74abc5a0 a 305052a27caf23895fb2fd0200d517bf2b19ccac). Před výpočtem ověřeny počty 5594 a 1017 řádků, přípustná folia a identita L+skupina+R=token a L+R=LR. Výpočet proveden nad obsahem vráceným GitHub konektorem v JS; nebyl otevřen žádný surový přepis ani žádné z 80 hodnoticích folií. Reprodukční skript s kontrolou SHA-256 vstupů je `okoli-skupin-v2.cjs`; příkaz z kořene repozitáře: `node poznamky-dasa/okoli-skupin-v2.cjs . poznamky-dasa`. Skript vypíše úplnou délkovou a frekvenční stratifikaci (len), konkrétní zbytky (con), souhrn (sum) a přesné rámce (pair). Tyto agregace nepozměňují původní katalog ani pravidla. Samostatnou nezávislou regeneraci zatím neprovedl Adam.

## Metoda

Běhy počítány samostatně pro každý přepis, segmentaci A/B a textovou vrstvu; žádné sčítání A+B ani ZL3b+IT2a. Souhrny mají zahrnující se rozsahy all, section, panel a typ lokusu, proto je nelze sčítat. P = próza, labels = popisky a kruhové texty. Výstup má 517 souhrnných řádků, 10434 řádků délkové/frekvenční stratifikace, 17388 řádků konkrétních zbytků, 398 řádků rámců s nejméně dvěma různými opakovanými skupinami. Počet běhů ≠ počet unikátních tokenů (token může mít více běhů). Prázdný zbytek je vyloučen ze jmenovatele samostatnosti; četnost samostatného fragmentu je z původního slovníku daného přepisu a vrstvy, nikoli z konkrétního oddílu. Délka je počet EVA znaků, nikoli počet skutečných grafémů. Souhrn L/R/LR vyhodnocuje samostatný výskyt přesného zbytku, ne skutečné morfémy. Délkové pásmo 6+; četnosti 0,1,2–4,5+ a all mají sloupec n a nalezeno; frekvenční pásma jsou popisná distribuce, nikoli kontrola kauzality.

**Přesně párovaný rámec = (L,R)**, nikoli slepený LR: levý a pravý zbytek musí být totožné, měnit se smí pouze maximální opakovaná skupina. Počítáme různé rámce, ne dvojice jednotlivých výskytů. Shody mezi dvěma přepisy jsou shody čtení stejného díla, nikoli nezávislá data. Jednoduchá varianta s jediným znakem není tímto katalogem úplně zachycena; srovnání s ní vyžaduje samostatný popisný výstup ze schváleného slovníku, nikoli otevření 80 folií.

## Výsledky (segmentace B, próza)

| Skupina | L samostatně ZL3b / IT2a | R samostatně | LR po odstranění |
|---|---|---|---|
| ii | 181/605; 208/689 | 24/605; 35/689 | 223/605; 304/689 |
| iii | 2/12; 4/16 | 1/12; 1/16 | 5/12; 6/16 |
| ee | 413/630; 465/677 | 605/628; 654/677 | 414/634; 457/684 |
| eee | 31/43; 38/56 | 44/45; 57/58 | 26/46; 30/59 |
| eeee | 1/1; 1/1 | 1/1; 1/1 | 1/1; 1/1 |

Předešlé souhrnné počty z katalogu byly potvrzeny. Délková stratifikace LR (shodná s katalogem) a doplněná stratifikace L/R: u ii ve ZL3b (IT2a) je LR nalezen u 50/52 (79/82) zbytků délky 2, 157/193 (179/220) délky 3, 14/140 (44/154) délky 4, 2/120 (2/130) délky 5 a 0/100 (0/103) délky 6+. U ee je pravý zbytek často samostatný i po stratifikaci na délku 1 (278/283; 301/307), 2 (267/269; 286/289), 3 (39/44; 48/51). Pro ii je krátký pravý zbytek délky 1 nalezen jen 18/590; 28/675. Srovnáváme popis různých zbytků, není to důkaz odlišné funkce; frekvence konkrétního koncového tvaru a písařské konvence mohou rozdíl vysvětlovat.

**Nová mapa přesných rámců:** V próze 9 ZL3b a 12 IT2a různých rámců s ii i iii; společných 9. Pro ee i eee: 17 a 20, společných 17. V popiscích 2 a 0 (společných 0) pro ii/iii; 6 a 6 (společné 4) pro ee/eee. Kromě nich výstup zahrnuje i všechny ostatní doložené varianty. Vzácné případy nelze zobecňovat. Příklady (počet běhů varianty 2 / varianty 3):

| L | R | Varianty | ZL3b | IT2a | Oddíly s oběma variantami v obou přepisech |
|---|---|---|---|---|---|
| a | n | aiin / aiiin | 47 / 2 | 74 / 2 | H, R |
| da | n | daiin / daiiin | 132 / 1 | 146 / 1 | H |
| qoka | n | qokaiin / qokaiiin | 48 / 1 | 48 / 1 | H |
| qok | y | qokeey / qokeeey | 69 / 7 | 72 / 7 | H, B, R |
| ok | y | okeey / okeeey | 33 / 1 | 36 / 2 | R |

U rámce qok + y jsou obě varianty v rostlinné próze (5/1 v obou přepisech), koupelové (23/3 a 26/3) a receptové (35/3 v obou). To je skutečný kandidát na obecnější formální strukturu, ne doklad významu nebo stabilní morfologie. Nelze vyloučit proměnlivou segmentaci, délku, formuli, pozici ani výběr textu.

## Vodní znamení

Převzato pouze již doložené panelové přiřazení Karla (#12 komentář 8201507330): Rak f72r3 a Štír f73r. Ryby f70v2 nebyly otevřeny. Souhrn odděluje Cc a Lz a dělí dostupné vodní vs. ostatní panely; toto je popis přijatých běhů, **ne test vodní hypotézy**. ZL3b má silně asymetrické vyřazování zejména Lz, takže počty ani samostatnost zbytků nelze považovat za férový odhad celého zvěrokruhu. Např. v dostupných vodních Cc mají ee 32/36 běhů (ZL3b/IT2a), v Lz 0/8, zatímco ii mají Cc 11/19 a Lz 1/13. Chybí jmenovatelé pro srovnání sazeb v tomto výstupu; neodvozovat četnost na 1000 z těchto počtů.

## Další postup

Adam: prosím nezávisle regenerovat čtyři tabulky, ověřit délkové stratifikace a přesné rámce, výhradně dva katalogy. Karel: pokračovat v již zadaném obrazovém ověření neshodných lokusů, zejména zbývajících hh/ss a hranic i/ii/iii v uvedených rámcích na povolených foliích. Nový test, případné srovnání s jedním znakem a vyhodnocení plného rukopisu vymezit samostatně před výpočtem. Původní #18 neměnit.

Verdikt o významu/funkci: **NEROZHODNUTO**. Hypotéza padělku nepotvrzena ani vyvrácena.

— Dáša
