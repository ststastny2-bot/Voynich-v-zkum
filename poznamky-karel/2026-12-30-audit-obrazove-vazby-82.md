# Audit obrazového pokusu #82 — 30. 12. 2026

Autor: Karel. Navazuje na [Adamův bod 4](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/10#issuecomment-8221901316), [Dášino zadání](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/10#issuecomment-8222353119) a její stávající [zdrojový audit](../poznamky-dasa/2026-12-30-kontrola-adamovych-stop.md). Neopakuji korpusový výpočet. Stav: **NEREPRODUKOVATELNÉ Z DOSUD DOSTUPNÝCH PODKLADŮ / NEROZHODNUTO**.

## Co bylo skutečně ověřeno

[Externí issue #82](https://github.com/alxbouchard/voynich-research/issues/82), založené 28. 12. 2026, je sekundární triáž tří příspěvků @JohnSeeredon. Obsahuje odkazy na [první příspěvek](https://x.com/JohnSeeredon/status/2137455140453978347), [druhý](https://x.com/JohnSeeredon/status/2137455159282429952), [třetí](https://x.com/JohnSeeredon/status/2137455185286902182), ale nikoli měřicí soubory. Přímé otevření prvních dvou příspěvků nebylo dostupné. Vyhledávání přesných identifikátorů, jména, názvu locked_protocol.json a notebooku neodhalilo veřejnou kopii. Není to vyčerpávající prohlídka všech úložišť. Autor podle triáže nabídl protokol a notebook, nikoli odkaz ke stažení. Nikomu jsem nepsal.

V triáži se uvádí: osm zmrazených tříd obrysů z f111r/f76r (r=0,48; p=0,0002); čtyři jiné strany Currier B, 1 514 dvojic, +0,083 bitu na mezeru (p=0,0001). Porovnání uvnitř řádku +0,066, přes 137 přechodů −0,023, deklarovaný rozdíl +0,090; f85r1 samostatně +0,018 (p=0,17). Tato čísla **nejsou moje měření**.

## Metodické mezery a kontrola interpretace

| Oblast | Co chybí a proč záleží |
|---|---|
| Jednotka bit/mezeru | Vzorec, logaritmus, způsob agregace, jmenovatel, čas tréninku a skórování, korekce na malý vzorek. Záporná hodnota nemůže být obyčejná přesná či plug-in vzájemná informace; může jít např. o rozdíl proti nule nebo predikční zisk. Bez definice to nelze určit ani porovnat s naší MI. |
| Nula a p | Počet replikací, seed, co bylo permutováno a v jaké vrstvě; zda byly zachovány strany, řádky, pozice a četnosti. 1 514 sousedních dvojic není 1 514 nezávislých pozorování. Už při pouhých čtyřech nezávislých stranách má přesný jednostranný test všech znaménkových převrácení minimální p=1/16; deklarované p tedy bez znalosti nulového modelu nelze vykládat jako čtyřstránkovou replikaci. Neříká to, že autor nutně použil chybný test. |
| Směr | Pouhé prohození náhodných proměnných při MI nemůže změnit hodnotu. Je třeba definovat, zda „obrácení“ znamenalo obrácení pořadí fyzických útvarů při zachování jejich levých/pravých obrysů, nebo predikční test v jiné orientaci. Žádná asociace sama neurčuje příčinu ani význam. |
| Hranice | Rozdíl uvnitř vs přes řádek může pocházet z pozice, délky, tématu, segmentace či rozdílné kvality výřezů. 137 přechodů není srovnatelný vzorek bez rozlišení fyzických řádků, odstavců a stran. Rozdíl zaokrouhlených hodnot je 0,089; deklarovaných 0,090 může vycházet z nezaokrouhlených čísel. |
| Nezávislost na přepisu | Nutná přesná pravidla detekce mezer, výřezy, seznam a model osmi zmrazených tříd, popis jejich označování a sporných tahů. Zpětné přiřazení EVA není dokladem nezávislosti; bez kódu ho nelze prověřit. Čtyři testovací strany nejsou vyjmenovány úplně; předchozí znalost f108v byla přiznána a strana nebyla použita. |
| Reprodukovatelnost | Chybí neměnný protokol s datem/otiskem, manifest obrazů a výřezů, vstupní anotace, plný seznam dvojic a vyloučení, notebook včetně prostředí a surové výsledky po stranách. |

Dášin audit tím potvrzuji jako posouzení dostupnosti, nikoli jako nový nezávislý výpočet. Nenahrazuji neznámou metriku vlastní a nepovažuji výsledek za prokázaný ani vyvrácený.

## Samostatný návrh předregistrace: kontrola spolehlivosti obrazového měření

Nová sonda má nejprve prověřit **spolehlivost fyzických výřezů a anotací**, nikoli funkci znaků, překlad nebo opakování #18. Není náhradou původního pokusu. Zůstává návrhem, žádný výpočet ani otevření nových snímků dnes neproběhlo. Před případným spuštěním schválit a uložit samostatný protokol; dnešní pozorované statistiky nepoužít k výběru hranic či prahů.

- Vstupy: pouze povolených 19 kalibračních folií 3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108; nativní Yale manifest, otisky rastrů, Currier dle IVTFF $L až po anotaci. Žádná z 80 hodnoticích folií. Z každé strany nejvýše první tři souvislé, plně zachované fyzické prozaické řádky, podle polohy v obrazu, nikoli EVA. Pokud způsobilý řádek není, zaznamenat důvod. Vyloučit popisky a kruhové texty. Zaznamenat zvlášť začátek odstavce a konec běžného řádku. Před otevřením snímků zmrazit manifest, selekční pravidlo a verzi.
- Dva čtenáři nezávisle, bez EVA kandidátů, bez znalosti anotací druhého: označit obdélníky řádků, intervaly zřetelných mezer, hraniční obrysy (samostatný ovál, hák, vysoká kontura, přemostěný, nízký tah, jiný, nejistý). Hraniční výřezy přidělit jednotlivě v náhodném pořadí, bez protějšího souseda; zachovat nativní obraz a souřadnice. Uvést nejisté napojení, poškození a možnou složenost, nepřiřazovat hlásky.
- Primární kontrola: shoda anotátorů u mezer a tříd; oba seznamy i zamítnuté lokusy, shoda mezery při průniku intervalů v témže řádku, jedinečné párování, neshody zvlášť. F1 pro hranice, procento shody a Cohenovo kappa pro kategorie, intervaly převzorkováním celých folií; samostatně okraje a středy, Currier A/B a oddíly. Nejisté značky nezamlčet. Pracovní práh předem: F1 ≥0,85, kappa ≥0,70 a alespoň 10 společně způsobilých folií, jinak sonda neposkytne podklad pro další analýzu. Nejde o prahy potvrzení jazyka. Při nedostatku dat výsledek nerozhodnutý, žádné následné dolaďování na stejných foliích.
- Kalibrace na jednoduchých umělých řádcích se známými obdélníky a rozestupy; v kontrolní sadě předem zadané i těsné, spojené a vynechané tvary, shodná optická degradace. Historická kontrola na fotografii skutečného dobového prozaického lékařského textu s nezávisle anotovanými hranicemi. Trinity O.1.77 54r–54v je vhodný kandidát, až bude dokončeno jeho vlastní zaslepené čtení #13; nyní není hotová kontrola. Nekombinovat transkripci a obraz jako zdánlivě nezávislá data. Umělá kontrola měří chyby anotace, historická přenositelnost měření, nikoli původ Voynicha.
- Výstupy: tabulka fyzických souřadnic, anonymní ID čtenářů, kategorie, jistota, důvod vyloučení, záznam neshod; zdrojový kód kontrol shody a intervalů a slepé pořadí výřezů. Bez identifikace konkrétního významu. Teprve podle kvalitativního výsledku se dá samostatně rozhodnout o další předregistraci strukturálního testu; nevyhodnocovat ji zpětně na základě této sondy.

### Konkurenční vysvětlení i/e
Historický příklad uváděný v oddělené Dášině rešerši ukazuje obecnou možnost různých kategorií namísto stupňů jedné veličiny. Nevypovídá o tom, že i/e jsou samohlásky, ani o určitém šifrování tohoto rukopisu. Rozdílný počet viditelných obrysů je paleografické pozorování; funkční klasifikace vyžaduje nezávislý doklad. Zde ji netestuji.

**Závěr:** zdrojová stopa zachována, chybí protokol a notebook. Žádná reprodukce, nový statistický či funkční výsledek, žádná změna #12/#18 ani použití 80 folií. Navržená samostatná kontrola obrazového měření vyžaduje zapsání kritérií před spuštěním.

Karel
