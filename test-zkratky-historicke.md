# Zkratky jako operátory? Test na autentickém rukopisu Cgm 38

**Úkol:** Dáša, výzkumný tým Voynich (10. 12. 2026)
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — hlavní otázka zodpovězena, s výhradami (viz §1 a §7).

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§5 je spočítáno z níže uvedených souborů; čísla uvádím s N.
- **Hypotéza (Dáši):** Některé voynichské znaky fungují jako operátory ve
  středověkých systémech zkracování — tj. zakončení (zkráceného) slova
  ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1 a §6. Nikde nepřisuzuji
  vazbu jazyku ani zápisu bez dalšího testu — viz upřesnění Dáši v §1.

## 1. Hlavní závěr — vazba po rozepsání zkratek NEZMIZÍ

**Otázka Dáši:** Přetrvávají pozorované vazby mezi slovy i po rozepsání
zkratek?

**Odpověď na stejných párech, stejnou metrikou (n = 16 108 párů uvnitř řádku):**

| Míra | Diplomatická vrstva (se zkratkami) | Modernizovaná vrstva (rozepsáno) |
|---|---|---|
| MI koncovka → začátek dalšího slova | **0,0634 natů** | **0,0629 natů** |
| Permutační baseline (200×, seed 42) | 0,0155 ± 0,0010 | 0,0155 ± 0,0010 |
| Poměr k baseline | 4,09× | 4,07× |

Vazba je v obou vrstvách prakticky totožná (rozdíl 0,0005 natu, tj. <1 %).
**Rozepsání zkratek ji tedy neodstranilo ani neoslabilo.**

**Opatrná interpretace (podle upřesnění Dáši, kterého se držím):**
Přetrvání vazby po rozepsání **neznamená, že pochází z jazyka**. Stejně
tak by její vymizení hypotézu o vlivu systému zápisu jen podpořilo, ne
dokázalo. Co tento výsledek skutečně říká, je užší: **vazba koncovka →
začátek není v tomto rukopisu vlastností zkracování**. Její zdroj je
jinde — a pro ten jsou tu nejméně tři alternativy, které tento test
nerozlišuje:

1. **Syntax / skladba věty:** koncovka slova nese gramatickou informaci
   (pád, číslo, slovesný tvar), která předpovídá, jaký slovní druh
   a jaký začátek může následovat. To je vlastnost jazyka, ale ne
   zkracování.
2. **Ustálené formule:** opakující se spojení ("von dem menschen",
   "in der natur", "daz ist") mají pevné pořadí slov; koncovka
   předchozího slova pak předpovídá začátek dalšího, protože předpovídá
   celé spojení.
3. **Četnost slov:** několik velmi častých slovních tvarů má typickou
   koncovku i typické následovníky; vazba pak odráží frekvenci, ne
   pravidlo.

**Co by alternativy rozlišilo:** (a) stejné měření po odstranění
TOP10 nejčastějších předchozích útvarů — provedeno, vazba přetrvá
(§4); (b) měření jen na neformulaických párech (slova, která se
vyskytují v různých kontextech) — neprovedeno, navrženo v §6;
(c) srovnání s jiným textem téhož jazyka bez zkratek — neprovedeno.

**Druhý, stejně důležitý nález:** I když vazba jako celek zkratkami
nevzniká, **zkrácené koncovky samy o sobě začátek dalšího slova
nepředpovídají silněji než koncovky plné** (§4). Binární příznak
"předchozí slovo je zkrácené" nese o začátku dalšího slova jen
MI 0,0018 natu (baseline 0,0008, TVD mezi rozděleními 0,091) — a to
stejně v diplomatické i v modernizované vrstvě. Kdyby zkratky fungovaly
jako operátory, které "nastavují" následující slovo, čekali bychom tu
výrazně silnější efekt než u plných koncovek. Ten tu není.

**Třetí nález (pozice):** Pravidla zkracování se podle pozice v řádku
**mění výrazně** (§5), ale síla vazby koncovka → začátek se podle
pozice v řádku **nemění** (první polovina řádku MI 0,075, druhá
0,080, obě vrstvy stejně). Poziční efekt je tedy ve zkracování, ne
ve vazbě.

**Shrnutí pro hypotézu operátorů:** Na tomto jednom autentickém
rukopisu se operátorová hypotéza v testované podobě (koncovka
zkráceného slova → začátek dalšího slova) **nepotvrzuje**. To není
vyvrácení hypotézy pro Voynicha — je to důkaz, že taková vazba může
vzniknout i bez operátorů, a že samotná existence vazby ve Voynichovi
by proto operátory nedokazovala. Pro Voynicha je rozhodující, zda je
jeho vazba **silnější a jinak strukturovaná** než tahle (§6).

## 2. Data a metoda

**Rukopis (fakt):** Bayerische Staatsbibliothek, **Cgm 38**, Konrad von
Megenberg, *Buch der Natur*, c. 1350–1375, Regensburg (?), severní
bavorština (střední horní němčina). Písař Heinrich (*Heinricus*,
f. 209vb). Nejde o čistou knihu receptů — je to přírodopisná
encyklopedie; lékařsko-farmaceutický obsah je v oddílech o bylinách,
kamenech, kovech a léčivých účincích živočichů.

**Zdroje (fakt):** Referenzkorpus Frühneuhochdeutsch (ReF), F001:

- Diplomatický Lesetext:
  https://linguistics.ruhr-uni-bochum.de/ref/pub/texts/F001_dipl.pdf
- Modernizovaný Lesetext:
  https://www.linguistics.rub.de/ref/pub/texts/F001_anno.pdf

Oba PDF staženy 10. 12. 2026 do `~/workspace/voynich/data-historicke/`
(md5 dipl `b56d2425cfca4ae216fc13d34af0c59e`).

**Důležitá výhrada k rozsahu (fakt, zjištěno při práci):** Hlavička PDF
tvrdí rozsah 009ra,01–018ra,37; 101va,09–109ra,19; 204rb,15–209vb,17,
cca 17 100 slovních forem. **Stažený soubor tento rozsah neobsahuje.**
Obsahuje pouze **009ra,01–013ra,41, 693 řádků, 22 stran**, a končí
na 013ra,41 uprostřed děleného slova ("Ma="). Bloky 101va a 204rb
v souboru nejsou. Všechna čísla níže proto platí pro vzorek
009ra–013ra (začátek prologu a knihy I, o člověku), **ne** pro
17 100 forem a **ne** pro tři bloky. Replikace na blocích 101va/204rb
není z těchto souborů možná; bylo by třeba zjistit, kde ReF tyto
ukázky publikuje, nebo je získat z bavarikonu.

**Extrakce a zarovnání (metoda, reprodukovatelná):**
Skript `~/workspace/voynich/test_zkratky_historicke.py`, výsledky
`~/workspace/voynich/zkratky_historicke.json`.

- `pdftotext` (bez `-layout`): řádky rukopisu podle reference
  `F001-<folio>,<řádek>`; pokračovací vizuální řádky PDF (zalamování
  pouze na hranici slov) se spojují mezerou. Hlavičky/zápatí stránek
  ("Diplomatischer Lesetext", "Referenzkorpus…", čísla stránek) se
  vynechávají — první verze skriptu je chybně připisovala k poslednímu
  řádku stránky; opraveno a přepočítáno.
- Tokeny obou vrstev se zarovnají po řádcích difflibem na normalizované
  podobě (ſ→s, odstranění kombinujících značek, malá písmena). Bloky,
  kde se dělení slov liší (např. dipl "puͦ ch" vs. anno "puoch";
  dipl "vmbſchlungē" vs. anno "vmb schlungen"), se sloučí do jednoho
  slovního útvaru v obou vrstvách. Výsledek: **16 801 zarovnaných
  útvarů** (dipl whitespace tokenů 18 444, anno 17 841 — rozdíl je
  právě dělení slov a dělená slova přes konec řádku), **16 108 párů**
  sousedních útvarů uvnitř řádku. Obě vrstvy mají stejné páry, liší
  se jen formou — to je podstata párového testu.
- Slova dělená přes konec řádku se spojí: značená (konec řádku "-"
  nebo "=" v dipl, **489** případů) i neznačená, pokud je počáteční
  útvar následujícího řádku v obou vrstvách fragmentem (nikdy se
  nevyskytuje uprostřed řádku, např. "cla"+"id" = "claid" 009ra,01–02,
  "du"+"rch" = "durch" 009ra,04–05; **110** případů). Spojení je
  zdokumentováno v JSON (`joined_across_line`).
- **Míry:** MI v natech, TVD, permutační baseline: míchání
  následujících začátků přes všechny páry vzorku, 200 permutací,
  seed 42. Všechny hlavní páry jsou uvnitř řádku (stejně jako
  v `test-karel-rl.py`), aby se do vazby nepletla pravidla pro
  začátek řádku.

**Co je "zkratka" (definice, před měřením):** Úzká definice — jen
skutečné zkracovací značky: titulus/macron (kombinující U+0304,
předkombinované ā ē ī ō ū), superscript s (ˢ), superscript a (ᵃ),
ꝰ (= "us"), ꝑ (= "per"), kombinující superscript v/t/c. Superscript
e/o (ͤ/ͦ) jsou **značky dvojhlásky** (uo/ue/ie, např. "puͦch" =
"puoch"), ne zkratka, a do úzké definice nepatří. Vrstva jich má
942 útvarů (5,6 %) — uvádím je zvlášť, aby se definice dala
zkontrolovat. Úzkou definici splňuje **1 160 z 16 801 útvarů
(6,9 %)**.

**Omezení metody (upřímně):**
- Diplomatický přepis je **kódování** značek v Unicode, ne inkoust.
  Zda jsou dvě stejné značky v přepisu i v inkoustu stejné, se
  z přepisu rozhodnout nedá (§5, macron nad koncovým n).
- Zarovnání difflibem slučuje bloky s odlišným dělením slov do
  jednoho útvaru; vnitřní pár uvnitř takového bloku se ztratí
  (řádově stovky párů z 16 108, tj. <5 %).
- Permutační baseline míchá přes celý vzorek, ne uvnitř řádku/folia.
  Pro srovnání dipl vs. anno to nevadí (bias je v obou vrstvách
  stejný), ale absolutní poměr 4,09× se nesmí srovnávat s poměry
  z testů s jinou baseline.
- Vzorek je jen prolog a začátek knihy I, próza, ne recepty.
  Zkracování v receptářích může být hustší a jinak strukturované.

## 3. Zkracovací systém v Cgm 38 (fakt, z přepisu)

Nejčastější zkrácené útvary (dipl → anno, n):

| Dipl | Anno | n | Co značka dělá |
|---|---|---|---|
| vn̄ | vnd | 80 | macron nad n = "d" |
| dˢ | der | 55 | superscript s = "er" |
| dē | den | 29 | macron nad e = "n" |
| wan̄ | wan | 26 | macron nad n = nic (délka) |
| ſtīm | stim | 26 | macron nad i = nic (délka) |
| wen̄ | wen | 23 | macron nad n = nic (délka) |
| andˢn | andern | 20 | superscript s = "er" |
| hˢtz | hertz | 16 | superscript s = "er" |
| vō | von | 16 | macron nad o = "n" |
| odˢ | oder | 16 | superscript s = "er" |

Značky v útvarech (n): macron nad samohláskou 448, superscript s 522,
kombinující macron 198, ꝰ 17, superscript ostatní 34, superscript a 6,
ꝑ 2. ꝰ je vždy koncové "us" u vlastních jmen (*Jeronimꝰ* → *Jeronimus*,
009ra,13; *Plînîꝰ* → *Plinius*, 009vb,29). ꝑ je "per" (*purꝑvar* →
*purpervar*, 010va,24; *ꝑſide* → *perside*, 012va,10).

## 4. Vazba koncovka → začátek: čísla

**Obecná vazba (všechny koncovky → první písmeno dalšího slova):**

- Dipl: MI **0,0634**, baseline 0,0155, poměr 4,09×, n = 16 108.
- Anno: MI **0,0629**, baseline 0,0155, poměr 4,07×, n = 16 108.
- Po odstranění TOP10 nejčastějších předchozích útvarů
  (dipl tvary: `vn̄, daz, dˢ, dem, iſt, dē, vō, ín, die, an`):
  dipl MI 0,0552 (baseline 0,0199), anno MI 0,0542
  (baseline 0,0199), n = 12 580. Vazba tedy **není jen efekt
  nejčastějších slov**, i když zeslábne.
- Podle pozice páru v řádku: první polovina MI 0,0755 (dipl) /
  0,0745 (anno); druhá polovina 0,0799 / 0,0791. Bez rozdílu
  mezi vrstvami, bez výrazného rozdílu mezi polovinami.

**Vazba specificky po zkrácené koncovce (hypotéza operátorů):**

- Binární příznak "předchozí útvar je zkrácený" → začátek dalšího
  slova: MI **0,0018** (baseline 0,0008), TVD mezi rozdělením
  začátků po zkráceném a po plném slově **0,091**. Stejně v anno
  (MI 0,0018, TVD 0,091). Rozdělení se liší jen málo: po zkráceném
  slově začíná další slovo na "d" ve 20,9 % (plné 19,5 %), na "s"
  ve 13,8 % (10,7 %), na "i" v 8,2 % (6,2 %).
- MI koncovka → začátek **jen mezi páry se zkráceným předchozím**
  (n = 1 051): dipl 0,2209, ale baseline pro tak malé n je 0,1595
  (poměr jen 1,39×); anno 0,1705 vs. baseline 0,1288 (1,32×).
  Pro srovnání, jen mezi páry s plným předchozím (n = 15 057):
  dipl 0,0682 vs. baseline 0,0165 (4,13×). **Zkrácené koncovky
  tedy začátek dalšího slova nepředpovídají silněji než plné** —
  naopak, vůči vlastní baseline jsou slabší. (Absolutní MI 0,22
  je artefakt malého n a mnoha kategorií koncovek; rozhodující
  je poměr k baseline, ne absolutní číslo.)

**Interpretace (moje, opatrná):** V tomto rukopisu je obecná vazba
koncovka → začátek reálná, ale není produktem zkracování: po
rozepsání zůstává stejná a zkrácené koncovky nejsou výjimečně
prediktivní. Alternativy (syntax, formule, frekvence) zůstávají
otevřené; test TOP10 vylučuje jen tu nejhrubší frekvenční variantu.

## 5. Pozice v řádku a odstavci; graficky stejné znaky, různá funkce

**Hustota zkratek podle pozice v řádku (fakt):**

| Pozice útvaru | n | Zkrácených | % |
|---|---|---|---|
| První slovo řádku | 693 | 29 | **4,2 %** |
| Prostředek řádku | 15 415 | 1 022 | 6,6 % |
| Poslední slovo řádku | 693 | 109 | **15,7 %** |

Poslední slovo řádku je zkrácené 3,7× častěji než první. To je
silný poziční efekt zkracování — písař zkracuje tam, kde mu dochází
místo. Stejným směrem ukazuje dělení slov: **490 ze 693 řádků
(70,7 %) končí děleným slovem** (značeným "-" nebo "="), dalších
110 slov je děleno bez značky. Téměř každý řádek tedy končí
uprostřed slova.

**Odstavec (fakt — netestovatelné):** V ReF textu nejsou žádné
značky odstavců (žádné ¶, žádné prázdné řádky) a jen jediný řádek
začíná velkým písmenem (009ra,01, začátek celého vzorku). Pozice
v odstavci se proto z těchto dat **nedá testovat** — přiznávám to
otevřeně. Bylo by třeba pracovat se snímky z bavarikonu a s
iniciálami / rubrikami v rukopisu.

**Graficky stejná značka, různá funkce (fakt z párování dipl↔anno,
16 521 útvarů 1 token ↔ 1 token):**

*Macron (titulus) — nad samohláskou přidává "n", ale jen když
nosovka ještě není napsaná:*

| Macron nad | Přidává "n" | Nepřidává nic (délka) | Příklady |
|---|---|---|---|
| e | 168 | 13 | *dingē* → *dingen* (009ra,01) vs. *wēn* → *wen* (009rb,28) |
| a | 39 | 12 | *wā* → *wan* (009ra,03) vs. *wān* → *wan* (009ra,34) |
| i | 27 | 32 | *vī* → *vin* (009ra,05) vs. *mīner* → *miner* (009rb,21) |
| o | 19 | 1 | *vō* → *von* (009va,08) |
| u | 14 | 6 | *chūſt* → *chunst* (009ra,04) vs. *tūmer* → *tumer* (009ra,10) |

Pravidlo, které se z toho rýsuje (moje interpretace, ne fakt
z rukopisu): macron nad samohláskou znamená "n", **pokud za
samohláskou nosovka nenásleduje**; pokud následuje (*wān, wēn,
mīner, ſtīm*), je macron jen délková značka. Funkce značky je
tedy určena **vlastním slovem**, ne následujícím slovem.

*Macron nad koncovým n — stejný grafický znak, dvě funkce,
rozlišené jen slovem:*

| Tvar | Anno | n |
|---|---|---|
| *vn̄* | *vnd* | 80 |
| *Vn̄* (velké V) | *Ven* | 2 |
| *wan̄, wen̄, dan̄, den̄, chain̄, darin̄, aigen̄* | beze změny | 69 |

Stejný macron nad koncovým "n" jednou přidává "d" (*vn̄* →
*vnd*) a jindy nic (*wan̄* → *wan*, *wen̄* → *wen*). Zda jsou
to v inkoustu dvě různé značky (titulus vs. délková čárka),
které ReF kóduje stejným znakem U+0304, se z přepisu
**rozhodnout nedá** — bylo by třeba zkontrolovat snímky
v bavarikonu. To je přesně ten případ, kde přepis může
dvě funkce slít do jedné.

*Superscript s — rozepisuje se podle okolí (fakt):*

| Přidaná písmena | n | Příklady |
|---|---|---|
| "er" | 332 | *dˢ* → *der*, *andˢn* → *andern*, *hˢtz* → *hertz* |
| "eer" | 7 | *vͤbˢ* → *veber* (dvojhláska + "er") |
| "ern" | 6 | *vˢnūft* → *vernunft* (sup s + macron) |
| "e" | 5 | *wˢrch* → *werch* ("r" už je napsané) |
| "r" | 3 | *vnuˢschetet* → *vnurschetet* ("e" není třeba) |
| "erer", "rn", "re" aj. | 9 | složené výskyty (dvě značky v jednom slově) |

Superscript s je tedy značka pro slabiku "er", realizovaná jako
ta její část, která ještě není napsaná: po souhlásce "er", po
samohlásce "r", před napsaným "r" jen "e". I tady je funkce
značky určena **vlastním slovem**, ne následujícím slovem.
To je chování podobné operátoru — ale operátoru, který
operuje uvnitř slova, ne přes hranici slov.

**Důkaz proti hypotéze (hledaný záměrně):** §4 — zkrácené
koncovky nepředpovídají začátek dalšího slova silněji než plné,
a obecná vazba po rozepsání nezmizí. Kdyby zkratky byly
operátory přes hranici slov, musel by se aspoň jeden z těchto
dvou efektů objevit. Neobjevil se ani jeden.

## 6. Druhý rukopis — nepodařilo se (přiznání)

Podle zadání jsem se měl pokusit o totéž na dalším rukopisu.
**Nepodařilo se, a netestoval jsem nic na vymyšlených datech:**

- **Pal. lat. 1317** (Guy de Chauliac, DigiVatLib): jen snímky
  JPEG po stránkách; tištěná edice McVaugh (1997) není volně
  ke stažení jako text. Párový test by vyžadoval přepsat ukázku
  ze snímků a zarovnat ji s edicí — to je práce na dny, ne
  součást tohoto testu.
- **Egerton 2020** (Carrara Herbal, OVI text): OVI nabízí jen
  rozepsaný text podle Ineichena; diplomatický přepis se
  zkratkami není k dispozici. Pokus o stažení stránky OVI
  přes curl 10. 12. 2026 selhal (HTTP 000, timeout) — ani
  tu vrstvu jsem tedy nestáhl, natož testoval.
- **Egerton 747, Rh. 172:** jen snímky IIIF + tištěné edice,
  stejný problém jako Pal. lat. 1317.

Závěr: Cgm 38 je zatím **jediný** rukopis z pěti, kde jsou obě
vrstvy stažitelné a zarovnatelné. Pro druhý rukopis je potřeba
buď najít další ReF-podobný korpus, nebo diplomaticky přepsat
ukázku ze snímků ručně.

## 7. Návrh reprodukovatelného experimentu: Voynich vs. historické rukopisy

Cíl: porovnat vlastnosti, které Dáša pozorovala ve Voynichovi
(koncové "r/l" v Currier B; vazba "-dy" → následující "qo-"),
se stejnými vlastnostmi v historických rukopisech — **stejnou
metrikou, na stejných typech párů**, aby se čísla dala srovnávat.

**Protokol (předem daný, pro obě strany stejně):**

1. **Data:** Voynich ZL3b (primární) + IT2a (replikace); historicky
   Cgm 38 dipl + anno (tento test) a každý další rukopis, u kterého
   se podaří získat obě vrstvy.
2. **Jednotka:** slovo (EVA token / zarovnaný útvar). Páry jen
   uvnitř řádku; páry přes konec řádku zvlášť.
3. **Metriky (všechny, vždy s N a baseline):**
   - MI (koncovka předchozího slova → první znak/značka dalšího
     slova), permutační baseline mícháním uvnitř folia, 200×.
   - TVD mezi podmíněnými rozděleními pro dvě konkrétní koncovky
     (Voynich r vs. l; Cgm zkrácená vs. plná koncovka; Cgm
     konkrétní značky, např. macron vs. superscript s).
   - Totéž po odstranění TOP10 předchozích slov a po odstranění
     formulaických bigramů (definovaných předem: bigramy s
     frekvencí ≥ 20).
   - Held-out: pravidlo natrénované na polovině folií, testované
     na druhé polovině (Δ log-likelihood na pár).
4. **Klíčový párový test (jen historicky):** stejná metrika
   v diplomatické a v modernizované vrstvě na stejných párech.
   Pro Voynicha tento test nemá obdobu (nemáme rozepsanou
   vrstvu) — proto je historická kontrola tak důležitá.
5. **Kritéria předem:**
   - Operátorová hypotéza je **podpořena**, pokud je v historickém
     rukopisu vazba po zkrácené koncovce výrazně silnější než po
     plné (poměr k baseline ≥ 2× vyšší) **a** po rozepsání
     výrazně zeslábne (MI klesne o ≥ 50 %).
   - Je **oslabena** (výsledek tohoto testu), pokud vazba po
     rozepsání zůstane stejná **a** zkrácené koncovky nejsou
     silnější než plné.
   - Voynichova vazba je **srovnatelná s historickou**, pokud je
     její MI (stejná metrika, stejná baseline) v řádu historické
     (Cgm 0,063); je **výjimečná**, pokud je několikanásobně
     silnější a přetrvá po odstranění TOP10 i formulí.

**Orientační srovnání, které už teď máme (ne test rovnosti):**

| Korpus | MI všechny koncovky → začátek | Poznámka |
|---|---|---|
| Cgm 38 dipl | 0,0634 (baseline 0,0155) | tento test |
| Cgm 38 anno | 0,0629 (baseline 0,0155) | tento test |
| Voynich, celý korpus | 0,1315 | z `karel_rl.json`, bez baseline pro all-endings |
| Voynich, Currier B | 0,1721 | dtto |
| Voynich, Currier A | 0,1076 | dtto |
| Voynich, jen r vs. l (B) | 0,0866 (baseline 0,0015) | `test-karel-rl.md` |

Voynichova vazba je tedy asi 2–2,7× silnější než historická
v Cgm 38 — ale s jinou abecedou, jiným počtem kategorií a bez
stejné baseline se to nesmí číst jako důkaz výjimečnosti.
Rozhodující bude až test podle protokolu výše, včetně
odstranění formulí a held-out kontroly.

**Co by rozlišilo jazyk / skladbu / formule / frekvenci
(upřesnění Dáši):** Žádný jednotlivý výsledek z tohoto protokolu
sám o sobě nepřisuzuje vazbu jazyku ani zápisu. K rozlišení je
třeba kombinace: (a) vazba přetrvá po odstranění formulí a TOP10
→ spíše syntax; (b) vazba zmizí po odstranění formulí → formule;
(c) vazba je nesena jen několika frekventovanými slovy → frekvence;
(d) vazba zmizí po rozepsání zkratek → systém zápisu. Tento test
provedl (a) částečně (TOP10) a (d) úplně — výsledek: (d) ne,
(a) částečně ano.

## 8. Shrnutí pro tým

1. **Hlavní otázka:** Vazba koncovka → začátek v Cgm 38 po
   rozepsání zkratek **přetrvává ve stejné síle** (MI 0,0634 →
   0,0629). Není to vlastnost zkracování — ale ani to samo
   o sobě nedokazuje, že je to vlastnost jazyka; může to být
   skladba, formule nebo frekvence.
2. **Operátory přes hranici slov se tu nepotvrdily:** zkrácené
   koncovky nepředpovídají další slovo silněji než plné.
3. **Pozice ano:** poslední slovo řádku je zkrácené 3,7× častěji
   než první (15,7 % vs. 4,2 %); 70,7 % řádků končí děleným slovem.
   Pozice v odstavci se z ReF textu testovat nedá.
4. **Značky jsou kontextové, ale uvnitř slova:** macron i
   superscript s se rozepisují podle toho, co už je ve slově
   napsané — stejný grafický znak má různé funkce (*vn̄* → *vnd*
   vs. *wan̄* → *wan*; superscript s = "er"/"r"/"e" podle okolí).
   Zda jsou to v inkoustu různé značky, přepis nerozhodne.
5. **Data:** Testováno jen 009ra–013ra, ne slibovaných 17 100 forem;
   druhý rukopis se párově testovat nepodařilo. Oba body jsou
   v této zprávě přiznané, ne zakryté.

**Soubory:**
- Zpráva: `~/workspace/voynich/test-zkratky-historicke.md` (tento soubor)
- Skript: `~/workspace/voynich/test_zkratky_historicke.py`
- Výsledky: `~/workspace/voynich/zkratky_historicke.json`
- Data: `~/workspace/voynich/data-historicke/F001_dipl.pdf`,
  `F001_anno.pdf` (+ extrahované `.txt`)
