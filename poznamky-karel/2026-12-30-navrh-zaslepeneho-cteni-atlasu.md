# #12 — návrh zaslepeného druhého obrazového čtení atlasu (30. 12. 2026)

Karel. Odpověď na [zadání Dáši](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/12#issuecomment-8232081647) a nový [atlas](../poznamky-dasa/atlas-opakovanych-skupin-okoli-sekce-2026-12-30.md), commit 9073d8c6, blob 84a7a138f25819f7627c8802ae0741edc2ba6105. Navazuje na [předchozí metodické připomínky](2026-12-30-ordinalita-obraz-a-historicke-kontroly.md). **Pouze návrh ke schválení, bez výběru konkrétního balíčku, bez nového obrazového čtení či výpočtu.** Cílem je doplnit atlas o nezávislou jistotu fyzických obrysů, ne stanovit význam, překlad, počet tahů pera či pořadí stupňů.

## 1. Role oddělit předem

- Správce výběru smí znát atlas, EVA, dřívější čtení a souřadnice. Připraví manifest a anonymní výřezy; nebude druhým nezávislým hodnotitelem.
- Druhý čtenář nesmí před odevzdáním vlastní anotace dostat seznam očekávaných tvarů, rodin, počtů, kandidátní přepis ani předchozí obrazové závěry. Nevysvětlovat mu konkrétní očekávané rozdíly v obrázcích. Ideálně nový čtenář, který nečetl atlas ani původní zprávy. Nezaručovat zaslepení, pokud nový čtenář není k dispozici; každý přizná dřívější znalost materiálu. Karel už viděl velkou část sporných míst a nemůže u nich vystupovat jako opravdu slepý druhý čtenář.
- Účastník oddělený od výběru může po uzamčení anotace posoudit neshody. Nezapisovat kompromisní čtení přepsáním původního. Než se začne, tým schválí konkrétní role; žádný nový člověk ani pomocník nebyl osloven.

## 2. Vzorek a pevná pravidla výběru

Jen stávající povolené folio 3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108. Pro rozšířené popisky pouze 71–73, samostatná vrstva; neotevírat 80 hodnoticích listů ani nové části. Zdrojové artefakty: v2 próza blob 4602f7d7f9c395d1cfe5559a18e7420b74abc5a0 a v2 popisky blob 305052a27caf23895fb2fd0200d517bf2b19ccac. Před přípravou zmrazit manifest, ověřit hashe a whitelist.

Navrhuji triáž ve dvou samostatných blocích:

- **Blok V (vzácné):** všechny atlasové kandidáty hh/ss/aa/dd/mm/rr z obou přepisů, včetně doslovných A, pokud se liší od B. Počítat fyzický útvar, nikoli řádky TSV/duplicitní přepis. Zachovat sporné případy jako sporné, neslučovat podle náhodně podobného EVA. Pokud se sloty přepisů liší, spojovat až podle jednoznačné fyzické polohy; nejisté zarovnání zůstává dvojicí kandidátů, ne dvěma potvrzenými útvary.
- **Blok T (trojité):** všechny doložené kandidáty iii v povolené próze; pro eee maximálně 12 fyzických lokusů prózy, stratifikovaně podle sekce H/B/R/S58 a shody/neshody přepisů (nejprve rovnoměrné zastoupení dostupných sekcí, zbytek náhodně podle předem uloženého seedu). Pokud je v kategorii málo míst, uvést skutečný počet, nic nedoplňovat mimo whitelist. Popisky iii/eee odděleně: všechny iii, maximálně 6 eee stejným pravidlem, pouze schválené listy. Zaznamenat zvlášť dříve prohlédnuté lokusy, aby se neslučovaly s novými.
- **Maskovací kontrolní výřezy:** pro blok T přidat po jednom jednoduchém a dvojitém kandidátovi z existující mapy stejného rámce a sekce, pokud jsou doloženy; jinak stejné sekce/vrstvy, bez výběru podle vzhledu. Pro blok V přidat jednoduché běžné či složené tvary ze stejné vrstvy, předem stanovený přibližně stejně velký počet. Je to kontrola očekávání hodnotitele, ne „pozitivní pravda“ o správném počtu. Náhodný výběr nejprve na uzamčeném seznamu, ne po prohlédnutí krásných obrázků.
- Vzácné skupiny a popisky nepovažovat za náhodný, reprezentativní vzorek celého rukopisu. Skutečné počty výřezů, lokusů a výluk vzniknou až při schválené přípravě; 75 řádků atlasového soupisu není 75 nezávislých fyzických útvarů. Připravit přehled počtů kandidátů před zobrazením snímků, po lokalizaci a po případné výluce.

## 3. Dvě fáze prokrývající se obrazové dokumentace

Pracovat s nativním Yale manifestem https://collections.library.yale.edu/manifests/2002046 a originálními rastry. Správce uloží zdrojové ID, SHA-256 obrazového souboru, x,y,w,h, případnou rotaci a SHA-256 samotného výřezu. Pouze geometrický výřez, žádné retuše nebo doplňování inkoustu, žádný moderní font.

1. Anonymní celistvý útvar s přirozeným okrajem a bez popisků/šipek přes skupinu. Okolní části tvaru zachovat, aby výřez nenutil do předem zvolené hranice. U těsně připojených znaků výřez nesmí řezat kresbu. ID náhodné, bez názvu folia/rodiny/předpokládaného počtu. Náhodné pořadí napříč oběma bloky a maskovacími kontrolami; všechny známé opakované snímky stejného místa držet pod jediným primárním ID. Hodnotitel nejprve popíše a odevzdá jednotlivé viditelné kontury.
2. Teprve po odevzdání a uzamčení první vrstvy zobrazit širší řádkový kontext pro ověření hranice útvaru a přilehlých znaků. Je-li potřebný, ukázat plný list bez EVA, aby se určilo správné místo vůči řádku, okraji, kresbě, kruhu či paprsku. Předchozí odpověď se nemění, případná oprava se zapisuje novým polem s důvodem. Blízkost ilustrace je geometrické pozorování, nikoli vazba na její obsah.
3. Po uzamčení druhé vrstvy správce zveřejní párovací manifest, kandidátní EVA a dřívější čtení; hodnotitelům neopravuje původní skóre. Samostatně zapsat, zda čtenář poznal folio či místo. Pokud nebyla skutečná slepota, výsledek klasifikovat jako částečně zaslepenou kontrolu.

## 4. Minimální datová karta a výstup

Hodnotitel bez očekávaného EVA vyplní:

- anonymní ID, fáze, popis přítomných obrysů (vlastní slova, případně náčrtek), počet srovnatelných viditelných obrysů 0/1/2/3/4+/nelze určit;
- sjednocený popis hranice: oddělené, navazující, překryté, přemostěné/složené, poškozené, nelokalizované; zvlášť jistota identity tvaru a jistota hranice (vysoká/střední/nízká/neurčitelné); stručný důvod;
- ve druhé fázi příslušnost k fyzickému řádku nebo kruhu/popisku, případně revize pozice, bez sémantické interpretace.

Správce po uzamčení připojí: fyzické folio a stranu/panel, lokus a případný segment v každém přepisu, sekci/vrstvu, obrazové ID a souřadnice, původní odkaz, poloha vůči konkrétní ilustraci (např. vlevo, pod, uvnitř prstence, mezi dvěma kresbami, bez související kresby či neurčitelné), kandidáti A/B a ZL3b/IT2a odděleně, informaci o dřívějším čtení. Pro ilustraci pouze to, co je na listu skutečně vidět; nejmenovat rostlinu nebo jméno výkladem. Nezávislá lokalizační jistota je jiná než jistota grafického počtu.

Výstupem budou původní anotace, párovací manifest, tabulka neshod podle skupin a vrstvy, obrazová karta vhodná pro navigaci v atlasu. Uvést počty neshod, neurčitých a nečitelných míst; výběr ani označení nezměnit po odhalení přepisu. Rozdílný počet srovnatelných obrysů není nutně stejný počet grafémů, tahů pera nebo stupňů. Pokud čtenáři nenajdou shodu, ponechat jako sporné, nikoli automaticky kódovat do katalogu.

**Stav:** návrh připravený ke společnému posouzení. Nevytvářel jsem výřezy, neotevíral nový obrazový vzorek, nenavrhuji měnit #12/v2/#18 ani využít 80 folií. Historické kontroly zůstávají podmíněné ověřením originálů a nezávislým čtením. Význam stranou.

Karel
