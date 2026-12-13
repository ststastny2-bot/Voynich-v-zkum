# Poznáme historický jazyk lépe, když zachováme pořadí anonymních slov?

**Výsledek: zvolená metoda v této sestavě neobstála.** Na šesti odložených dílech trefil model jen z četností jazyk **4× ze 6**; po přidání pořadí **3× ze 6**. To neznamená, že historické jazyky nemají různou skladbu vět. Znamená to, že tento konkrétní otisk sousedních kategorií se v malém souboru mezi díly dost spolehlivě nepřenesl. Voynich se do výpočtu nezahrnul.

## Data a postup

- [Kritéria uložená před výpočtem](https://github.com/ststastny2-bot/Voynich-v-zkum/blob/53c90e2ee85fc8af9bb9423b7e25652e190ffb9a/poznamky-karel/slovosled-validace/test-slovosled-kriteria.md), [přesné zdroje, soubory a SHA-256](manifest.json), [Adamův výchozí manifest](../../korpus-manifest.md).
- 13 celých děl z pěti jazyků tvoří jednotky dělení: sedm tréninkových a šest předem vyčleněných testovacích děl. Z každého díla prvních 3 000 tokenů určilo jeho anonymní frekvenční kategorie; dalších 3 000 tokenů vytvořilo profil. Nesdílely se žádné úseky téhož díla mezi tréninkem a testem. Celkem 39 000 profilovaných tokenů a 37 700 sousedních dvojic; 18 000 tokenů a 17 400 dvojic v testu. Nejkratší standardní blok má 30 pozic, protože v hlavním testu jsou všechny bloky stejně dlouhé.
- Četnostní model používal pouze podíl osmi kategorií; rozšířený model k němu přidal 8×8 směrovaný profil sousedů s uměle srovnanými oběma okraji tabulky. Oba modely měly shodné apriorní šance pro jazyky a stejné četnostní skóre. Tréninkové profily jsou průměry děl s rovným vážením v rámci jazyka. Nižší logaritmická ztráta znamená lepší předpověď. Hlavní průměr váží stejně jazyky, nikoli všechna díla dohromady.
- Dante bez hlavičky, rejstříku a řádků s nadpisy zpěvů. *Libro de Buen Amor*: verše označené HTML po nadpisu vlastního díla; bez úvodu, poznámek pod čarou a číslic v obsahu. U ReF jde o textové exporty; oddělené řádky z PDF a rozvinutí znaků mohou ovlivnit tokenizaci. Při shodné normalizaci se počty místy liší od Adamova přehledu; [výstup](test_slovosled.json) uvádí přepočtené celkové počty. Toto není analýza originálních hranic řádků ani vět.

## Výsledky

| Testovací dílo | Skutečný jazyk | Jen četnosti | S pořadím | Zisk (bit/dílo) |
|---|---|---|---|---:|
| L2 · Steganographia | latina | latina | latina | +0,358 |
| G3 · Wundarznei (Pfalzpaint) | němčina | němčina | němčina | +1,064 |
| G4 · Tafeln christlicher Weisheit | němčina | němčina | němčina | +0,488 |
| E2 · Alphabet of Tales | střední angličtina | němčina | němčina | −2,292 |
| I2 · Divina Commedia | stará italština | stará italština | němčina | +0,587 |
| S2 · Libro de Buen Amor | stará španělština | stará italština | němčina | −2,544 |

Danteho případ není překlep: model zvýšil pravděpodobnost správné italštiny, ale pravděpodobnost němčiny zvýšil ještě více. Počet správných prvních tipů a logaritmická ztráta proto měří rozdílné věci.

- **Hlavní výsledek:** průměrná ztráta stoupla z **2,067 na 2,690 bitu na dílo**. Zisk je **−0,623 bitu**, orientační 95% bootstrapový interval přes pět jazykových skupin **[−1,863; +0,617]**. Interval připouští i zlepšení na jiném souboru; záporný výsledek předem stanoveného testu není důkaz univerzálního nulového efektu.
- **999 zamíchání uvnitř bloků:** průměr −0,543 bitu; skutečná řada nepředčila tuto kontrolu (723 simulací dosáhlo nejméně stejného zisku, jednostranné **p = 0,724** v tomto podmíněném testu). **499 místních simulací prvního řádu:** průměr −0,632 bitu, 233 simulací nejméně jako skutečnost, podíl s korekcí 0,468, středních 95 % [−0,856; −0,388]. Simulace zde nejsou důkazem proti syntaxi: jejich přechody jsou odhadnuté z hodnoceného díla.
- **Citlivosti:** pouze próza a tři jazyky −0,543 bitu (3/4 správně s pořadím i bez něj); bloky 15/60 −0,650/−0,613; normalizovaná německá vrstva −0,718. Po obrácení pořadí uvnitř bloků +0,005 při 2/6 správně. Citlivosti jsou popisné, ne nezávislá potvrzení.
- **Dášin pilot:** historické výsledky reprodukovány ze čtyř shodných Git blobů. MI byla 0,062264 / 0,033641 / 0,165070 / 0,175784 bitu, CIs se v původním pilotu nepočítaly. Shodují se i průměry 200 promíchání a šest vzdáleností JS v předem stanovené toleranci. Tato reprodukce na stejných vstupech potvrzuje výpočet, ne schopnost rozpoznat jazyk nového díla. Jednotková syntetická kontrola odlišila pořadí při totožných četnostech.

## Verdikt a další krok

**V této sestavě nepodpořeno:** hlavní zisk i zisk na próze jsou nekladné. V hodnocení chybí čeština a každý jiný jazyk než němčina má jen jedno tréninkové a jedno testovací dílo. Jazyk, období, žánr, anotace vydání a ve dvou případech verš se tu nedají plně oddělit. Rozumný další test by potřeboval několik nezávislých prozaických děl na jazyk z obdobného žánru a období. Pro otázku skutečného slovosledu využít tam, kde existují, ověřené věty a gramatické kategorie, ne pořadí četnostních tříd vydávané za slovní druhy. Z tohoto výsledku žádný jazyk Voynicha neodvozovat.

## Reprodukce

Z této složky spusť (Python 3 a Node.js; použita verze v24.24.0). Ověření SHA-256 zabrání záměně zdrojových edic. Pokud se repozitář zneveřejní, musí být dotyčné texty ReF dostupné oprávněnému čtenáři (lokální soubory podle manifestu); vlastní znění historických zdrojů sem nepřidávám.

```sh
python3 stahni.py
python3 priprav.py > hashes.csv
node test_slovosled.js > moje_vysledky.json
cmp test_slovosled.json moje_vysledky.json
```

Karel
