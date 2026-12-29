# Obrazová kontrola a tematická mapa v2 — 29. 12. 2026

**Rozsah:** #12, pouze 19 kalibračních a 3 rozšiřující folia (71–73). Všech 80 hodnoticích folií zůstalo zavřeno; žádná změna katalogů, whitelistu nebo pravidel, žádný nový inferenční test ani test předpon/přípon. Není to doklad významu ani padělku. Výsledky jsou popisné pro přijaté tokeny, nikoli odhad celého rukopisu.

## 1. Obrazová kontrola vybraných vzácných lokusů

Zdroj: [Beinecke MS 408, Yale, IIIF manifest](https://collections.library.yale.edu/manifests/2002046). Kontrola barevných JPEG originálních stran z IIIF, plné rozlišení; regiony jsou souřadnice x,y,šířka,výška v získaném plném snímku. Odkazy vedou přímo na příslušný region. Popis tvaru není paleografické určení významu a dosavadní katalogová pole NEOVERENO ponechána beze změny. Jde o první samostatnou vizuální kontrolu Dáši, nikoli nezávislé potvrzení Karlem nebo Adamem. U všech lokusů jde o viditelné ilustrace na téže straně; netvrdíme, že znak označuje konkrétní ilustraci.

| Lokus / token | Skupina | Obrazové pozorování | Stav |
|---|---|---|---|
| f29r.4, slot 2, qoos | oo, oba | Dva za sebou uzavřené oblé tvary za úvodním znakem; řádek pod odstavcem vedle rostliny. [Region](https://collections.library.yale.edu/iiif/2/1006130/600,734,177,73/full/0/default.jpg) | podporuje |
| f34r.6, slot 4, oll | ll, oba | Za malým oválem dva obdobné smyčkové tvary s dolními tahy; konec levého bloku před rostlinou. [Region](https://collections.library.yale.edu/iiif/2/1006140/872,618,119,79/full/0/default.jpg) | podporuje |
| f15r.11, slot 6, choross | ss, oba | Dva zřetelně obdobné zvlněné koncové tvary vpravo vedle obrazce rostliny. [Region](https://collections.library.yale.edu/iiif/2/1006102/1272,1324,299,117/full/0/default.jpg) | podporuje |
| f17r.8, slot 1, dchchy | chch, oba | Dvě navazující horizontální kresby za prvním znakem; zelené pozadí snižuje kontrast, hranice obou grafémů nemusí být zřejmá. [Region](https://collections.library.yale.edu/iiif/2/1006106/358,1146,200,132/full/0/default.jpg) | předběžně podporuje, segmentace nejistá |
| f29r.2, slot 6, chchoty | chch, oba | Dva navazující horizontální tvary před oválem a vysokým znakem; druhý řádek nad květem. [Region](https://collections.library.yale.edu/iiif/2/1006130/1209,596,217,93/full/0/default.jpg) | předběžně podporuje, segmentace nejistá |
| f87r.13, slot 4, qoeeeety | eeee, oba | Po oválu čtyři malé po sobě jdoucí oblé tahy před vysokým znakem. Rostlinná strana, druhý odstavec. [Region](https://collections.library.yale.edu/iiif/2/1006232/1041,1522,282,130/full/0/default.jpg) | podporuje |
| f3r.1, slot 5, daimm IT2a / daimg ZL3b | mm pouze IT2a | Koncové dva smyčkové tahy nejsou vizuálně identické, zakončení se liší; nepřijímáme automaticky mm. [Region](https://collections.library.yale.edu/iiif/2/1006080/1154,530,210,107/full/0/default.jpg) | nerozhodnuto |
| f48v.4, slot 2, tchddy IT2a; ZL3b spojené čárkou s předchozím | dd pouze IT2a | Dva přilehlé tvary na konci slova, ale nejasná kresba a hranice; rozdíl v členění přepisů. [Region](https://collections.library.yale.edu/iiif/2/1006169/779,616,221,132/full/0/default.jpg) | nerozhodnuto |
| f108v.23, slot4, chodaal ZL3b / rozdělené cho.deeal IT2a | aa pouze ZL3b | Snímek prohlédnut, přesný token neizolován spolehlivě; nehodnotíme tvar. [Celá strana](https://collections.library.yale.edu/iiif/2/1006265/full/full/0/default.jpg) | NEOVERENO |

U f71r byl prohlédnut snímek [Yale](https://collections.library.yale.edu/iiif/2/1006202/full/full/0/default.jpg): střed obsahuje rohaté zvíře (beranovitý obrazec), nikoli vodní obrazec; čtení lokusu f71r.12 Cc slot 18 (okeeees) shodné v obou přepisech, přesný obrazový výřez tohoto tokenu zatím neověřen. Prohlédnuty též celkové snímky rozkládacích listů 71v–73v, ale nepřiřazujeme jednotlivým panelům astrologické znamení bez ověřené orientace a lokusu. Vodní hypotéza zatím otevřená, test nerozhodný. Rozsah není celý obrazový audit. Zbývají další výskyty všech skupin, zejména ii/iii/ee/eee (doplňují dřívější Karlovu kontrolu 12 lokusů), sporné hh, rr, aa, mm, dd a přesné obrazové lokusy popisků a kruhů.

## 2. Tematická mapa přepisů — 14 skupin

[TSV mapa](mapa-opakovanych-skupin-v2.tsv), [reprodukční skript](mapa-opakovanych-skupin-v2.py).  
Spuštění: `python3 poznamky-dasa/mapa-opakovanych-skupin-v2.py . mapa.tsv`.  
SHA-256 TSV: `416831a904b593bc54d36560a4726da21d98cd7b2d5bfea0ff111642bef10c33`.  
736 datových řádků; 14 skupin aa dd ee hh ii ll mm oo rr ss eee iii chch eeee. Metadata přesně z hlaviček obou přepisů; Currier a ruka podle Fagin Davisové odděleně, chybějící či X = NEZNÁMÉ. Úrovně: tematická, fyzické folio, panel, téma × Currierův jazyk, téma × ruka Fagin Davisové, téma × Currierův písař, téma × typ lokusu. A a B jsou režimy v2 (A jednotlivá EVA písmena, B složené jednotky); nezaměňovat s Currierem A/B a tématem A. P = próza, l = popisky i kruhové texty. ZL3b/IT2a jsou dvě transkripce stejného rukopisu, nikoli dva nezávislé vzorky.

Buňka má formát tokeny/běhy/tokeny na 1000 jistých tokenů/shodné běhy (multiset řádek×tvar×skupina)/shodné různé řádek×tvar/všechny různé řádek×tvar v tomto přepisu. 0 = skutečně žádný zachycený běh při kladném jmenovateli, NA = nulové pokrytí jistými tokeny. Počty po tématech, foliích i panelech rekonciliovány pro všechny skupiny/vrstvy/režimy/přepisy. Skript ověřuje SHA obou katalogů, obou přepisů a whitelistu a přesnou shodu metadat obou přepisů; čte pouze povolené folio ID před dekódováním.

### Próza, režim B — četnost tokenů s maximálním během na 1000

Každá buňka ZL3b / IT2a. H rostlinné; B koupelové; R receptové; S58 výhradně folio 58; A astrologická, ale 71–73 nemají přijaté prozaické řádky.

| Oddíl | jisté tokeny | ii | ee | iii | eee |
|---|---:|---:|---:|---:|---:|
| H | 2146 / 2470 | 130,01 / 125,91 | 56,38 / 53,04 | 3,26 / 3,64 | 6,52 / 6,88 |
| B | 1011 / 1166 | 73,19 / 69,47 | 141,44 / 132,08 | 1,98 / 3,43 | 4,95 / 6,86 |
| R | 1648 / 1927 | 117,72 / 117,80 | 201,46 / 185,78 | 1,82 / 1,56 | 15,17 / 15,57 |
| S58 | 607 / 729 | 95,55 / 96,02 | 59,31 / 54,87 | 0 / 0 | 3,29 / 5,49 |
| A | 0 / 0 | NA | NA | NA | NA |

Pozorování: ee relativně častější v receptech a koupelích než v rostlinných; ii má nejvyšší popisnou četnost v rostlinných a nejnižší v koupelových; eee je nejčetnější v receptech. Vzácné oo a ll nelze kvůli malému N zobecnit. V próze oo v H (6/7 tokenů) i R (5/4), v B a S58 nula; ll H 1/1, B 1/1, R 2/3. ss 1/1, chch 2/2 a eeee 1/1 v H. Nejde o nový statistický test; část rozdílu může souviset s Currierovým jazykem, písařem, délkou slova, přepisem a nerovnoměrným výběrem folií. Tyto proměnné neprohlašujeme za příčinu.

### Zvěrokruh, pouze vrstvy popisků a kruhů (A), režim B

585 jistých tokenů ZL3b a 1074 IT2a; ii 67/112, ee 106/155, iii 2/1, eee 14/23, eeee 1/1. U eeee přepisy ukazují stejný lokus f71r.12; u oo pouze IT2a (5), hh/rr/chch pouze IT2a (po jednom). ZL3b často vyřazoval anotované tokeny; mapu nelze vykládat jako srovnatelnou s prozaickou vrstvou. Není dovoleno doplňovat f70 či jiná uzamčená folia. Vztah k vodním znamením se z toho neprokazuje.

## 3. Další krok

Dotažení sporných výřezů bez změny zamčených pravidel; požádat Karla o nezávislé obrazové posouzení lokusů a Adama o regeneraci mapy. Předpony a přípony (samostatný třetí úkol) až zítra podle Standova zadání. Význam nepřiřazován; hypotéza padělku se tímto ani nepotvrdila, ani nevyvrátila.
