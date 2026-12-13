# Test vazby „-dy → qo-" v Currier B (a obecné vazby koncovka → začátek)

**Datum:** 10. 12. 2026
**Zadání:** Dáša (výzkumný tým) — nezávisle otestovat, zda se v Currier B zakončení „-dy"
pojí s následujícím začátkem „qo-".
**Zpracoval:** Atlas, vlastním kódem od nuly
**Data:** `ZL3b-n.txt` (primární), `IT2a-n.txt` (replikace)
**Status: Vazba -dy → qo- se potvrzuje a je silná, ale není specifická pro -dy/qo- ani pro
Currier B; je součástí obecné vazby koncovka → začátek uvnitř řádku. Dvě předregistrované
predikce dosud netestovaných kombinací se na nezávislých foliích potvrdily.**

## 0. Co je doložený fakt, co hypotéza a co interpretace

- **Doložený fakt:** čísla v této zprávě, spočtená z EVA transkripcí uvedených výše.
  Parsování: řádky `<f…>`, text za prvním `>`, odstraněno `<…>`, `{…}`, `[…]`, `@123;`,
  `! % $ ,`, dělení na `.` a mezery, ponechána slova `[a-z]+`.
- **Hypotéza (Dáša/Karel, z druhé ruky):** „V Currier B se zakončení -dy pojí s následujícím
  začátkem qo-." Tuto formulaci jsem převzal jako zadání, ne jako svůj závěr.
- **Moje pracovní formalizace (interpretace zadání, ne Karlova/Dášina):** „následující útvar" =
  následující slovo (token); „začátek" = první dva znaky slova (`qo-`); „konec" = poslední dva
  znaky (`-dy`). Primárně sousední slova **na stejném řádku**; varianta přes konec řádku je
  testována zvlášť (§5).
- **Interpretace:** oddělena od faktů v §8. O Karlových datech ani kódu nic nemám — žádný jeho
  soubor ve workspace neexistuje — takže netestuji „jeho" měření, ale toto tvrzení na datech.
- **Dělení Currier A/B (přibližné, převzato z `test-karel-rl.md`):** B = folia 39, 40, 49–56,
  75–86, 103–116; A = ostatní textová folia. Dělení je přibližné (v `test-karel-rl.md` poměr
  `-dy` 1,9× místo literárních ~3×); výsledky proto uvádím i pro A a pro celý korpus, aby
  nestály jen na tomto dělení.

## 1. Hlavní měření — vazba -dy → qo- existuje a je silná (ZL3b)

Sousední dvojice na stejném řádku. `P(qo- | …)` = podíl následujících slov začínajících `qo-`.

| Korpus | n párů | P(qo- \| prev končí -dy) | P(qo- \| prev nekončí -dy) | P(qo-) celkem | Poměr | Binární MI (naty) |
|---|---|---|---|---|---|---|
| Currier B | 19 491 | **38,7 %** (1 687 / 4 362) | 12,7 % (1 917 / 15 129) | 18,5 % | **3,05×** | 0,0344 |
| Currier A | 14 166 | 16,0 % (245 / 1 528) | 6,9 % (873 / 12 638) | 7,9 % | 2,32× | 0,0045 |
| Celý korpus | 33 657 | 32,8 % (1 932 / 5 890) | 10,1 % (2 790 / 27 767) | 14,0 % | 3,26× | 0,0257 |

- **Replikace IT2a, Currier B:** 38,5 % vs. 13,2 %, poměr 2,92×, MI 0,0329 (n = 18 917).
  Currier A v IT2a: 15,8 % vs. 7,2 %.
- **První znak `q` místo `qo-`:** v B 39,4 % vs. 13,0 % — prakticky totožné s `qo-`, protože
  `q` je téměř vždy následováno `o`. Rozlišení `q` vs. `qo-` tedy nic nemění.
- **Permutační baseline** (míchání následujících slov, 200×): P(qo- | -dy) v průměru 18,5 %,
  p95 19,5 %, max 20,2 %. Pozorovaných 38,7 % je téměř dvojnásobek maxima náhody.
- **TVD** mezi distribucí prvních dvou znaků po `-dy` a po ostatních koncovkách (B): 0,3305
  (IT2a 0,3187).

**Doložený fakt:** po slově končícím `-dy` začíná další slovo na `qo-` zhruba ve 39 % případů,
po ostatních koncovkách ve 13 %. Efekt je velký a replikuje se.

## 2. Je vazba specifická pro -dy/qo-? Ne — je to nejsilnější buňka obecné vazby

Žebříček koncovek (poslední 2 znaky, n ≥ 100) podle P(qo- | koncovka), Currier B, ZL3b:

| Koncovka | n | P(qo-) | Koncovka | n | P(qo-) |
|---|---|---|---|---|---|
| **-dy** | 4 362 | **38,7 %** | -ty | 152 | 18,4 % |
| -ey | 2 437 | 31,6 % | -ky | 304 | 16,1 % |
| -ed | 159 | 30,2 % | -ol | 1 548 | 9,5 % |
| -hy | 774 | 27,7 % | -al | 1 114 | 8,2 % |
| | | | -in | 3 433 | 7,4 % |

- `-dy` je nejsilnější, ale **-ey (31,6 %) a -hy (27,7 %) jsou blízko** a `-ed` (30,2 %, malé n)
  také. Uvnitř slov končících na `y` platí: `-dy` 38,7 % vs. `-ey` 31,6 % vs. ostatní
  `y`-koncovky 27,5 %. Jde o **gradient v rodině y-koncovek**, ne o izolované pravidlo pro `-dy`.
- V Currier A je `-dy` rovněž nejsilnější (16,0 %), následovaná `-hy` (13,2 %) a `-ey` (11,8 %).
- **Obecná vazba koncovka → začátek** (všechny koncovky, první znak): MI (poslední 2 znaky →
  první znak) v B = **0,2314 natů**; MI (poslední 2 → první 2 znaky) = 0,3583 (permut. baseline
  0,12). Binární MI samotné dvojice -dy/qo- (0,0344) je tedy zhruba **15 % obecné MI** —
  podstatná jednotlivá buňka, ale jen část jevu. (V `test-karel-rl.md` je uváděna obecná MI
  0,1721 pro jinou definici — poslední **znak** → první znak; čísla nejsou přímo srovnatelná,
  protože moje definice používá poslední **dva** znaky. Závěr je stejný: vazba je obecná.)
- **Alternativní vysvětlení, které tímto nepadá:** vazba může být dána skladbou textu —
  ustálenými dvojicemi slov / formulacemi, v nichž se `-dy`-slova a `qo-`-slova prostě často
  vyskytují vedle sebe (viz §6 a §8). Samotná síla vazby o mechanismu nerozhoduje.

## 3. Held-out: pravidlo se přenáší na nová folia

Trénink na polovině folií B (sudé indexy seřazených folií), test na druhé polovině, a naopak.
Model: podmíněná distribuce prvních dvou znaků podle toho, zda předchozí slovo končí `-dy`.

| Směr | n trénink / n test | Δ log-likelihood na pár (podmíněný vs. marginální model) |
|---|---|---|
| Sudá → lichá | 9 535 / 9 956 | **+0,052 natu** |
| Lichá → sudá | 9 956 / 9 535 | **+0,058 natu** |

IT2a: +0,046 / +0,054 natu. Pravidlo se na nová folia přenáší; nejde o artefakt konkrétních
folií. (Poznámka: toto je přenos distribuce, ne predikce jednotlivých slov — viz §8.)

## 4. Kontroly míchání

Míchání uvnitř folia (100×), Currier B, ZL3b — pozorováno P(qo- | -dy) = 38,7 %:

| Kontrola | Průměr po zamíchání | Max po zamíchání |
|---|---|---|
| Míchání jen koncovek (pořadí předchozích slov) | 19,6 % | 21,1 % |
| Míchání jen začátků (pořadí následujících slov) | 19,5 % | 20,8 % |

Obě kontroly padají na marginální úroveň (~19 %). Vazba tedy není dána pouhou četností
`-dy`-slov nebo `qo-`-slov v daném foliu — záleží na jejich **sousedství**. To ale
nevylučuje vysvětlení skladbou textu (§8): míchání ničí i ustálené formulace.

## 5. Pozice: platí vazba jen uvnitř řádku?

| Pozice (Currier B, ZL3b) | P(qo- \| -dy) | P(qo- \| ne -dy) | Poměr | n |
|---|---|---|---|---|
| Uvnitř řádku (stejný řádek) | 38,7 % | 12,7 % | 3,05× | 19 491 |
| **Přes konec řádku** (poslední → první slovo dalšího řádku) | 14,3 % (64 / 449) | 12,0 % (241 / 2 014) | 1,19× | 2 463 |
| Předchozí slovo je **první slovo řádku** | **47,3 %** (191 / 404) | 9,6 % (187 / 1 947) | 4,92× | 2 351 |
| Předchozí slovo je **předposlední slovo řádku** | 24,4 % (135 / 553) | 6,7 % (121 / 1 798) | 3,63× | 2 351 |
| Řádky začínající odstavec (@P0) | 38,8 % (413 / 1 065) | 13,3 % (397 / 2 991) | 2,92× | 4 056 |

- **Přes konec řádku vazba prakticky mizí** (binární MI 0,00035). Stejný závěr jako v
  `test-karel-rl.md` pro r/l: mechanismus je lokální **uvnitř řádku**.
- **Metodická poznámka (důležitá):** syrová kategorická MI (koncovka 2 znaky → začátek 2 znaky)
  přes konec řádku vychází 0,5241, tedy zdánlivě vyšší než uvnitř řádku (0,3583). To je
  **artefakt konečného vzorku**: permutační baseline přes konec řádku je 0,4964 (p95 0,5095),
  tedy pozorovaná hodnota je jen o 0,03 nad náhodou. Uvnitř řádku je baseline 0,1198 a
  pozorovaná hodnota 0,3583. Syrovou kategorickou MI proto **nelze srovnávat mezi různě
  velkými vzorky**; rozhodující je binární MI a permutační baseline.
- První slovo řádku jako předchozí: vazba je tam dokonce **nejsilnější** (47,3 %).
  Naopak první slovo řádku jako následující: `qo-` jen ve 12,4 % (vs. 18,5 % uvnitř řádku).
  První slovo odstavce začíná na `qo-` jen ve 4,3 % (n = 444). Poslední slovo řádku končí
  na `-dy` v 18,3 % (vs. 21,9 % všech slov v B). Začátek řádku i odstavce má tedy vlastní
  pravidla, odlišná od středu řádku — vazba -dy → qo- je jev **středu řádku**, ne celého textu.
- **Alternativní vysvětlení:** silnější vazba po prvním slově řádku může odrážet to, že první
  slovo řádku je často krátké / formulaické, a následující slovo je pak předvídatelnější.
  Neznamená to samo o sobě operátorový mechanismus.

## 6. Důkazy proti — co vazbu oslabuje nebo vysvětluje jinak

1. **Četnost slov to sama nevysvětluje, ale TOP slova přispívají asi polovinou efektu.**
   Po vyloučení TOP10 `-dy`-slov (`chedy, shedy, qokeedy, qokedy, otedy, lchedy, oteedy,
   okeedy, …`) a TOP10 `qo-`-slov (`qokeedy, qokain, qokeey, qokedy, qokaiin, qokal, qol,
   qokar, …`): P(qo- | -dy) klesá z 38,7 % na **25,3 %** (538 / 2 124) vs. 7,1 % po ostatních,
   poměr 3,58×, binární MI 0,0169 (z 0,0344). Vazba tedy **přežívá i bez nejčastějších slov**,
   ale zhruba polovina její síly (v MI) je v nich. IT2a: 25,1 % vs. 7,4 %.
2. **Není to pár zmrzlých kolokací.** Dvojic `-dy` → `qo-` je 1 155 různých bigramů na 1 687
   výskytů; TOP10 bigramů (`shedy qokedy` 19×, `chedy qokeey` 19×, `chedy qokain` 18×, …)
   tvoří jen 9,4 % případů. Vazba je **difuzní**, rozprostřená přes stovky různých dvojic.
   To je argument **proti** vysvětlení „pár ustálených frází" a **pro** systémovou vazbu —
   ale systémová vazba může být i skladba textu (opakující se vzorce), ne nutně gramatika.
3. **Chyba transkripce to nevysvětluje.** Shoda ZL3b vs. IT2a po foliích: celkem `-dy`
   6 708 vs. 6 710 tokenů, `qo-` 5 247 vs. 5 252; průměrný absolutní rozdíl na folio 0,75
   (`-dy`) a 0,44 (`qo-`), max. 7 a 4. Přepisy se na těchto znacích prakticky shodují.
4. **Vazba není specifická pro B.** V Currier A je stejný směr (16,0 % vs. 6,9 %), jen
   slabší — což odpovídá tomu, že v A je `-dy` i `qo-` celkově řidší. Kdo ji formuluje jako
   jev výhradně Currier B, přehání.
5. **Vazba není specifická pro -dy.** Viz §2: `-ey` 31,6 %, `-hy` 27,7 %. Správnější
   formulace je „y-koncovky (zejména -dy) předpovídají q-začátky", a ještě obecněji
   „koncovka předpovídá začátek následujícího slova".
6. **Prediktivně je vazba slabá.** I po `-dy` je `qo-` jen ve 39 % — ve 61 % následuje něco
   jiného. Jde o posun pravděpodobností, ne o deterministické pravidlo.

## 7. Predikce dosud netestovaných kombinací — předregistrace

> **Tato sekce byla zapsána před ověřením na testovacích foliích. Ověření je až v §8**
> (v dokumentu je predikce před výsledkem, jak ukládá zadání).

**Obecnější pravidlo, ze kterého predikce vychází (§2):** koncovka slova předpovídá začátek
následujícího slova uvnitř řádku, a to nejen pro `-dy`/`qo-`, ale pro mnoho koncovek a začátků.
Pokud je toto pravidlo skutečné (a ne artefakt konkrétních folií), musí předpovídat i
kombinace, které **nebyly použity při hledání pravidla**.

**Postup výběru (pouze tréninková folia):** Folia B jsem rozdělil na tréninková (sudé indexy
seřazených folií B: 39, 49, 51, 53, 55, 75, 77, 79, 81, 83, 85, 103, 105, 107, 111, 113, 115;
n = 9 535 párů) a testovací (liché indexy: 40, 50, 52, 54, 56, 76, 78, 80, 82, 84, 86, 104,
106, 108, 112, 114, 116; n = 9 956 párů). Na **pouze tréninkových** foliích jsem prohledal
všechny kombinace koncovka (poslední 2 znaky, n ≥ 150) → začátek (první 2 znaky, ≥ 30 výskytů),
s vyloučením začátků `qo-` a koncovek `dy/ey/ed/hy/ty/ky` (jejich P(qo-) už byla předmětem
hlavní analýzy). Z tohoto prohledání vybírám dvě predikce — nejsilnější podle liftu a
nejrobustnější podle velikosti vzorku. Žádná z těchto dvou kombinací nebyla před tímto
prohledáním v hlavní analýze zkoumána.

**Predikce P1 (nejsilnější lift):** Po slově končícím `-or` následuje slovo začínající `ai-`
s pravděpodobností **nad 8 %** (trénink: 16,2 %, 59/365; marginální P(`ai-`) v tréninku 2,95 %;
lift 5,49×). Kritérium úspěchu na testovacích foliích: P(`ai-` | `-or`) > 8 % **a** lift > 2.
Nejčastější slova za touto kombinací v tréninku: předchozí `or` (226× v celém B), `chor`,
`cheor`, `shor`; následující `aiin` (75×), `ain`, `aiiin`.

**Predikce P2 (nejrobustnější, největší n):** Po slově končícím `-in` následuje slovo začínající
`ch-` s pravděpodobností **nad 22 %** (trénink: 28,7 %, 485/1 693; marginální P(`ch-`) 15,9 %;
lift 1,80×). Kritérium úspěchu na testovacích foliích: P(`ch-` | `-in`) > 22 % **a** lift > 1,38.
Nejčastější slova: předchozí `aiin`, `daiin`, `qokain`, `qokaiin`; následující `chedy`, `chey`,
`chckhy`, `cheey`.

**Omezení předregistrace (poctivě):** prohledání tréninku zkoumalo mnoho kombinací, takže
tréninkový lift je vychýlený nahoru selekcí (multiple comparisons). Právě proto je rozhodující
až test na nezávislých foliích — a ten je níže, odděleně.

## 8. Ověření predikcí — výsledek

| Predikce | Trénink (ZL3b) | **Test (ZL3b, nezávislá folia)** | Permut. baseline na testu (100×) | Replikace IT2a, test |
|---|---|---|---|---|
| P1: `-or` → `ai-` | 16,2 % (59/365), lift 5,49× | **14,6 % (65/444), lift 4,60×** | průměr 3,2 %, max 5,0 % | 13,8 % (63/458), lift 4,71× |
| P2: `-in` → `ch-` | 28,7 % (485/1 693), lift 1,80× | **25,1 % (436/1 740), lift 1,60×** | průměr 15,4 %, max 17,5 % | 24,9 % (438/1 756), lift 1,57× |

**Obě predikce se potvrdily**, s velkou rezervou nad předem danými kritérii (P1: 14,6 % > 8 %,
lift 4,60 > 2; P2: 25,1 % > 22 %, lift 1,60 > 1,38), a obě se replikují na IT2a na
nezávislých foliích. Obecná vazba koncovka → začátek tedy **předpovídá dosud nepozorované
jevy** — není to jen popis už viděných dat.

**Opatrná interpretace (podle upřesnění Dáši — platí pro každý nález v této zprávě):**
potvrzená predikce **nemusí nutně znamenat, že vazba pochází ze samotného jazyka**.
Alternativní vysvětlení, která potvrzením predikcí nepadají:

- **Skladba textu / ustálené formulace:** text může být sestaven z opakujících se bloků
  a frází, v nichž `-or`-slova stojí před `ai-`-slovy a `-in`-slova před `ch-`-slovy z
  kompozičních důvodů (např. pevné pořadí položek v receptu nebo popisu), ne z gramatiky.
  Predikce pak předpovídá skladbu, ne jazyk — a to je pořád skutečný poznatek o textu,
  jen jiného druhu.
- **Četnost slov:** `-in`-slova (`aiin, daiin, qokain…`) a `ch-`-slova (`chedy, chey…`) patří
  k nejčastějším slovům vůbec; jejich sousedství může být částečně dáno tím, že častá slova
  stojí vedle častých slov. Proti čistě frekvenčnímu vysvětlení svědčí permutační kontroly
  (§4) a to, že lift přetrvává i po vyloučení TOP slov (§6.1) — ale nevylučují ho úplně,
  protože míchání ničí i skladbu textu.
- **Mechanické opisování:** kopírování předchozích slov s obměnou by mohlo vazby mezi
  sousedními slovy vytvářet jako vedlejší produkt. V `test-karel-rl.md` naivní simulace
  kopírování reprodukovala jen 2–4 % MI pro r/l; pro -dy/qo- ani pro P1/P2 jsem vlastní
  simulaci kopírování **neprovedl** — to je otevřená mezera, ne vyvrácená alternativa.
- **Kontextové šifrování / poziční kódování:** vazba jen uvnitř řádku (§5) je slučitelná
  s mechanismem, který operuje na úrovni řádku (např. koncovka jako značka pro začátek
  dalšího slova), i s prostou syntaxí. Data mezi těmito dvěma nerozlišují.
- **Co by interpretaci „jazyk" posílilo:** kdyby stejná vazba přetrvala i po rozepsání
  zkratek u historického srovnání (tj. kdyby ji mělo i rozepsané znění, ne jen zkrácené),
  nebo kdyby se predikce potvrdily na zcela jiném typu textu (jiná sekce, jiný rukopis).
  Naopak kdyby vazba po rozepsání zmizela, ukazovalo by to na mechanismus zápisu, ne jazyka.
  To je úkol pro navazující srovnání s historickými rukopisy, ne závěr této zprávy.

**Shrnutí verdiktu:** (1) `-dy` → `qo-` je reálná, silná a replikovatelná vazba uvnitř řádku.
(2) Není specifická: je nejsilnější buňkou obecné vazby koncovka → začátek, která platí
i pro jiné koncovky a začátky a i v Currier A. (3) Obecná vazba předpovídá nové jevy —
obě předregistrované predikce se potvrdily na nezávislých foliích i na druhém přepisu.
(4) Mechanismus zůstává neznámý; jazyk, skladba textu, ustálené formulace, četnost slov
i kontextové kódování jsou všechno živé alternativy.

## 9. Omezení

1. Dělení Currier A/B je přibližné; závěry nestojí jen na něm (uvádím i A a celý korpus).
2. Formalizace „následující útvar = následující slovo" je moje; Dáša/Karel mohli myslet
   jinou jednotku (např. morfém, skupinu slov). Pokud ano, testuji jinou věc.
3. Parsování je stejné jako v předchozích testech; nejistá čtení v závorkách `[...]`/`{...}`
   jsem odstranil, což může mírně měnit počty (řádově < 1 %).
4. Kategorická MI má silný bias konečného vzorku — uvádím ji jen s permutační baseline;
   rozhodující jsou binární MI, TVD a poměry pravděpodobností.
5. Predikce P1 má na testu n = 444 předchozích `-or`-slov; je to dost na závěr o směru,
   ne na přesné číslo (95% interval pro 14,6 % je zhruba 11–18 %).
6. Simulace mechanického opisování pro tyto konkrétní kombinace nebyla provedena.
7. Nejsem schopen z těchto dat rozhodnout mezi jazykem, skladbou textu a kódováním —
   to vyžaduje srovnání s historickými rukopisy (úkol Dáši, body 1–2 a 6), které není
   součástí této zprávy.

## 10. Reproducibilita — soubory

- Tato zpráva: `~/workspace/voynich/test-dy-qo.md`
- Skript (vlastní kód od nuly): `~/workspace/voynich/test_dy_qo.py`
- Výsledky: `~/workspace/voynich/dy_qo.json` (hlavní měření),
  `~/workspace/voynich/dy_qo_prediction.json` (predikce P1/P2 a ověření),
  `~/workspace/voynich/dy_qo_prediction_scan.json` (prohledání tréninkových folií),
  `~/workspace/voynich/dy_qo_position.json` (poziční analýza)
- Data: `~/workspace/voynich/data/ZL3b-n.txt`, `~/workspace/voynich/data/IT2a-n.txt`
- Související: `~/workspace/voynich/test-karel-rl.md` (obecná vazba r/l, MI 0,1721 pro
  poslední znak → první znak), `~/workspace/voynich/katalog-hypotez.md`
