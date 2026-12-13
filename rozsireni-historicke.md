# Rozšíření historického srovnání: další párové rukopisy z ReF

**Úsek 1 — rozšíření historického srovnání (Voynich vs. historické kontroly)**
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — čtyři nové párové korpusy otestovány (F120, F008, F019, F292),
z toho dva lékařské; F292 navíc s rekonstruovanými řádky rukopisu (F292ms).
**Kritéria:** předem daná protokolem §7 z `test-zkratky-historicke.md` a metrikou
ze `srovnani-voynich-cgm38.md` (MI koncovka → začátek dalšího slova, páry uvnitř
řádku, permutační baseline mícháním uvnitř folia, 200 permutací, seed 42;
held-out Δ log-likelihood, alpha 0,1; TVD). Kritéria byla stanovena před
výpočty a nebyla retroaktivně měněna. Nové je pouze doplňující měření
(F292ms, §5) a doplňující kontrola pozice (§4.4) — obě jsou označená jako
dodatečná a uvádějí se vedle hlavních čísel, ne místo nich.

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§5 je spočítáno ze souborů uvedených v §9, nebo ověřeno
  proti snímkům / katalogovým záznamům tamtéž; čísla uvádím s N a baseline.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako
  operátory ve středověkých systémech zkracování — zakončení (zkráceného)
  slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1 a §6. Žádný jednotlivý výsledek
  sám o sobě nepřisuzuji jazyku ani zápisu. Nepředpokládám konkrétní jazyk
  Voynicha ani více písařů.
- **Metodické pravidlo (Dáša, 10. 12. 2026):** pokud potřebná historická data
  nelze získat, přiznávám to otevřeně a nenahrazuji reálné výsledky odhady.
  To je dodrženo v §7.

## 1. Hlavní závěr

1. **Párová data se podařilo získat pro čtyři další rukopisy** — všechny
   z Referenzkorpus Frühneuhochdeutsch (ReF), všechny se stažitelným
   diplomatickým i modernizovaným Lesetextem. Dva jsou lékařské/receptářské
   (F120 Ulmer Wundarznei, F292 Wundarznei), dva kontrolní ne-lékařské
   (F008 katechismus, F019 liturgická příručka). Latinský lékařský rukopis
   s párovými stažitelnými přepisy se získat nepodařilo (§7).
2. **Vazba koncovka → začátek po rozepsání zkratek nezmizí ani v jednom
   ze čtyř rukopisů.** MI dipl vs. anno: F120 0,1238 → 0,1252; F292ms
   0,0767 → 0,0766; F008 0,0388 → 0,0396; F019 0,0479 → 0,0503.
   Stejně jako v Cgm 38 (0,0634 → 0,0629) není vazba vlastností zkracování.
3. **Zkrácené koncovky začátek dalšího slova nepředpovídají silněji než
   plné — ani v jednom rukopisu.** Poměr MI k vlastní baseline jen mezi
   páry se zkráceným předchozím vs. jen s plným: F120 2,09× vs. 7,00×;
   F292ms 1,52× vs. 6,01×; F008 1,37× vs. 2,83×; F019 1,73× vs. 4,85×.
   Operátorová hypotéza v testované podobě (zkratka jako operátor přes
   hranici slov) se tedy nepotvrzuje ani na jednom ze čtyř nových rukopisů.
4. **Rozsah historické vazby je ale mnohem širší, než ukazoval samotný
   Cgm 38.** Lékařský receptář F120 má MI 0,1238 — v absolutní hodnotě
   prakticky stejnou jako Voynich jako celek (0,1315) a vyšší než Currier A
   (0,1076); po odstranění TOP10 i formulí 0,1192 vs. voynichských 0,1152.
   V poměru k baseline je Voynich stále silnější (16,6× vs. 7,18×), ale
   tvrzení "voynichská vazba je v absolutní MI několikanásobně silnější
   než v historických textech" po tomto rozšíření **neplatí** — platí jen
   proti Cgm 38 a F008/F019, ne proti lékařským receptářům.
5. **Held-out test nově rozlišuje lékařské texty od kontrol — stejně
   jako Voynicha od Cgm 38.** Pravidlo se přenáší na neviděná folia
   u obou lékařských textů (F120 +0,034, F292ms +0,023 natu/pár) i u
   Voynicha (+0,065 celý korpus, +0,137 Currier B), ale ne u kontrol
   (F008 −0,016, F019 −0,001, Cgm 38 −0,011). Přenositelnost pravidla
   tedy není výsadou Voynicha — mají ji i receptáře. (Interpretace
   tohoto vzorce viz §6; není to důkaz operátorů.)
6. **Varování k jednotce "řádku" (§5, ověřeno na snímcích):** referenční
   jednotky ReF ("Blatt, Zeile") nejsou u F120 (a podle stejného
   signálu ani u F292) řádky rukopisu, ale bloky o několika řádcích;
   folio-popisky F120 neodpovídají foliaci rukopisu ověřené na
   snímcích e-codices (ff. 50r–51r). Párový test dipl vs. anno tím není
   dotčen (bloky jsou v obou vrstvách totožné), ale absolutní MI
   z F120 se nesmí srovnávat s Cgm 38 / Voynichem bez této výhrady.
   Pro F292 se podařilo skutečné řádky rekonstruovat (značka "/",
   F292ms) — a MI se přitom téměř nezměnila (0,0750 → 0,0767),
   takže blokový efekt je v praxi malý.

## 2. Nalezené rukopisy

### 2.1 Přehledná tabulka

| Sigla | Rukopis / dílo | Datace | Jazyk | Téma | Rozsah stažených dat | Párový test |
|---|---|---|---|---|---|---|
| F120 | Schaffhausen, Stadtbibliothek, Cod. Gen. 26 — Ulmer Wundarznei (Magnus Bengger) | 4. čtvrtina 15. stol. | němčina (schwäbisch) | lékařství: Wundarznei / receptář (salby, rány) | ref 050r,01–059v,15; 390 jednotek; 21 976 dipl / 22 019 anno tokenů; 18 589 párů | **ano**, s výhradou k jednotce řádku (§5) |
| F292 | Halle, ULB Sachsen-Anhalt, 23 G, 38 — Wundarznei (Heinrich von Pfalzpaint) | 1495–1505 | němčina (slezština) | lékařství: Wundarznei / chirurgie | ref 011r,01–016r,12; 342 jednotek; 25 264 / 28 405 tokenů; 24 477 párů na blocích; 3 029 rekonstruovaných řádků, 22 019 párů | **ano** (+ rekonstruované řádky F292ms) |
| F008 | BSB München, cgm 234 — Tafeln christlicher Weisheit | c. 1448 | němčina (sev. bavorština) | katechismus (kontrola) | ref 124va,01–130ra,23; 851 jednotek; 23 482 / 23 618 tokenů; 21 710 párů | **ano** |
| F019 | ÖNB Wien, CVP 2765 — Rationale divinorum officiorum (něm. Durandus) | 6. 4. 1384 | němčina (stř. bavorština) | liturgická příručka (kontrola 14. stol.) | ref 001ra,01–006vb,27; 1 177 jednotek; 35 331 / 34 560 tokenů; 31 578 párů | **ano** |
| F001 | BSB München, Cgm 38 — Buch der Natur (Konrad von Megenberg) | c. 1350–1375 | němčina (sev. bavorština) | přírodopisná encyklopedie (předchozí kontrola) | ref 009ra,01–013ra,41; 693 řádků; 16 108 párů | ano (předchozí test) |

### 2.2 Jednotlivé rukopisy (fakt)

**F120 — Ulmer Wundarznei (HLAVNÍ lékařský nález).**
Signatura: Stadtbibliothek Schaffhausen, Cod. Gen. 26 (182 ff., papír,
21,5 × 15,5 cm, písař Magnus Bengger, Bl. 179v). Datace: poslední čtvrtina
15. století, jihozápadní Německo (oblast Ulm–Memmingen). Jazyk: němčina,
schwäbisch. Téma: lékařství/farmacie — Ulmer Wundarznei (ff. 50r–144r):
Salbenbuch (50r–67r), další části, Arzneibuch (104r–144r); kodex dále
obsahuje Steinhöwelovo *Büchlein der Ordnung der Pestilenz* (2r–47v)
a Puffovy *Von den gebrannten Wässern* (147r–179v).
Odkazy: originál (snímky IIIF) —
https://e-codices.ch/en/list/one/sbs/gen0026 (DOI
10.5076/e-codices-sbs-gen0026; IIIF manifest
https://e-codices.ch/metadata/iiif/sbs-gen0026/manifest.json);
diplomatický Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F120_dipl.pdf (HTTP 200,
189 321 bajtů, 23 stran, md5 `f1503340f87a806da32e830ba80bdeff`);
modernizovaný Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F120_anno.pdf (HTTP 200,
173 461 bajtů, 24 stran, md5 `01afb0b64ef23fe8e8b92b292b36aa11`);
edice: Jürgen Martin, *Die Ulmer Wundarznei*, Würzburg 1991 (podle tohoto
rukopisu); katalog: https://handschriftencensus.de/17998.
Rozsah: hlavička PDF slibuje 18 564 slovních forem bez udání folií;
stažený soubor obsahuje ref 050r,01–059v,15 (390 jednotek, 20 foliových
stran, 18 977 zarovnaných útvarů, 18 589 párů). **Pozor:** folio-popisky
neodpovídají foliaci rukopisu (§5). Párový test proveditelný: ano —
množiny referencí jsou v obou vrstvách totožné (390/390) a zarovnání je
proveditelné stejnou metodou jako u Cgm 38.

**F292 — Wundarznei Heinricha von Pfalzpaint (druhý lékařský text).**
Signatura: Universitäts- und Landesbibliothek Sachsen-Anhalt, Halle,
23 G, 38. Datace: 1495–1505. Jazyk: němčina, slezština (východní
středoněmčina). Téma: lékařství — Wundarznei / chirurgie (text vznikl
1460, tento opis je z 1495–1505). Edice Haeser/Middeldorpf 1868 eduje
JINÝ text (*Buch der Bündth-Ertznei*, 1460), ne tento rukopis — párovou
vrstvou je proto jen ReF modernizovaný Lesetext, ne Haeserova edice.
Odkazy: diplomatický Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F292_dipl.pdf (HTTP 200,
193 138 bajtů, 25 stran, md5 `d9f807a48c44799fd991f27696688196`);
modernizovaný Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F292_anno.pdf (HTTP 200,
188 141 bajtů, 25 stran, md5 `da8a4319f3edbe83b9967be36f9e0791`);
katalog: https://handschriftencensus.de/4867.
Rozsah: hlavička slibuje 25 536 slovních forem, 011r,01–100r,05; stažený
soubor obsahuje ref 011r,01–016r,12 (342 jednotek, 24 818 zarovnaných
útvarů, 24 477 párů na blocích; po rekonstrukci řádků dělením na "/"
3 029 řádků, 24 964 útvarů, 22 019 párů). Párový test proveditelný: ano.
Veřejné snímky rukopisu se nepodařilo najít (digitalizáta všech 11
dochovaných opisů drží pracovní skupina v Halle, nejsou veřejně
přístupná) — rekonstrukce řádků proto není ověřena proti snímkům (§5).

**F008 — Tafeln christlicher Weisheit (kontrola, ne-lékařský text 15. stol.).**
Signatura: BSB München, cgm 234. Datace: c. 1448. Jazyk: němčina, severní
bavorština. Téma: katechismus — křesťanská nauka, ctnosti a neřesti
(ne lékařství). Odkazy: diplomatický Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F008_dipl.pdf (HTTP 200,
199 322 bajtů, 29 stran, md5 `bf3c3358906ab3c160c90bbe284f8fa3`);
modernizovaný Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F008_anno.pdf (HTTP 200,
190 326 bajtů, 30 stran, md5 `1f8f46603ec20413797bfd0592543787`);
katalog: https://handschriftencensus.de/5992.
Rozsah: hlavička slibuje 22 811 slovních forem, 124v–159v (komplett);
stažený soubor obsahuje ref 124va,01–130ra,23 (851 jednotek, 22 561
zarovnaných útvarů, 21 710 párů). Párový test proveditelný: ano.
Zarovnání je nejčistší ze čtyř (průměrný absolutní rozdíl počtu tokenů
dipl vs. anno na jednotku 0,17; viz §3).

**F019 — Rationale divinorum officiorum (kontrola 14. stol.).**
Signatura: ÖNB Wien, CVP 2765 (Theol. 21). Datace: 6. 4. 1384, Vídeň.
Autor: Guilelmus Durandus, německý překlad anonyma pro vévodu Albrechta
III. Jazyk: němčina, střední bavorština. Téma: liturgická příručka /
církevní encyklopedie (ne lékařství) — kontrola ze stejného století jako
Cgm 38. Odkazy: diplomatický Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F019_dipl.pdf (HTTP 200,
277 731 bajtů, 42 stran, md5 `0ed6f73706243b6f483f3a776181081d`);
modernizovaný Lesetext —
https://www.linguistics.rub.de/ref/pub/texts/F019_anno.pdf (HTTP 200,
263 524 bajtů, 43 stran, md5 `b2e08707c149c48067314146e93344b4`);
katalog: https://handschriftencensus.de/6503.
Rozsah: hlavička slibuje cca 31 000 slovních forem ve třech blocích
(kniha 1: 002rb,25–011ra,01; kniha 6: 163rb,34–172va,50; kniha 8:
310ra,01–320ra,02); stažený soubor obsahuje ref 001ra,01–006vb,27
(1 177 jednotek, 32 754 zarovnaných útvarů, 31 578 párů) — tedy jen
začátek prvního bloku. Párový test proveditelný: ano.

**Společné upozornění k rozsahu (fakt, stejný jev jako u Cgm 38):**
u všech čtyř rukopisů obsahuje stažený PDF jen část rozsahu slibovaného
hlavičkou. Všechna čísla v této zprávě platí jen pro stažené vzorky,
ne pro slibované celkové rozsahy.

## 3. Metoda (stejná jako u Cgm 38, viz skript)

Skript: `~/workspace/voynich/test_rozsireni_historicke.py`,
výsledky: `~/workspace/voynich/rozsireni_historicke.json`.

- Extrakce: `pdftotext` (bez `-layout`); řádky/jednotky podle reference
  `SIG-<folio>,<řádek>`; pokračovací vizuální řádky PDF se spojují mezerou;
  hlavičky/zápatí stránek se vynechávají. U všech čtyř rukopisů se množiny
  referencí v dipl a anno shodují přesně (F120 390/390, F008 851/851,
  F019 1177/1177, F292 342/342).
- Zarovnání tokenů po jednotkách difflibem na normalizované podobě
  (ſ→s, odstranění kombinujících značek, malá písmena) — stejný kód jako
  v `test_zkratky_historicke.py`; bloky s odlišným dělením slov se sloučí
  do jednoho útvaru v obou vrstvách, takže obě vrstvy mají stejné páry
  a liší se jen formou.
- Slova dělená přes konec jednotky se spojí: značená (`-`/`=` na konci
  v dipl) i neznačená, pokud je počáteční útvar následující jednotky
  v obou vrstvách fragmentem (nikdy se nevyskytuje uprostřed jednotky).
- Kvalita zarovnání (průměrný absolutní rozdíl počtu whitespace tokenů
  dipl vs. anno na jednotku; podíl jednotek s rozdílem > 2):
  F008 0,17 (8/851), F019 0,88 (109/1177), F120 2,56 (112/390),
  F292 9,18 (276/342). U F292 je rozdíl systematický: modernizovaná
  vrstva odděluje "/" jako samostatný token a dělí některé složeniny
  (dipl `muſtu` vs. anno `must u`, dipl `ndt/` vs. anno `ndt /`) —
  zarovnání to sloučí do útvarů, takže párová struktura zůstává stejná
  v obou vrstvách; po rekonstrukci řádků (F292ms) je kvalita zarovnání
  0,16 (9/3029), tj. stejně čistá jako u F008. U F120 je největší
  rozdíl na jednotce 050v,08 (dipl 260 vs. anno 359 tokenů) — seznam
  ingrediencí s lomítky (`Oleū Roſarū/ o/ o/ or …`), kde anno lomítka
  odděluje mezerami.
- Zkratka (úzká definice, stejná jako u Cgm 38): titulus/macron
  (kombinující U+0304, předkombinované ā ē ī ō ū), superscript s (ˢ),
  superscript a (ᵃ), ꝰ (= "us"), ꝑ (= "per"), kombinující superscript
  v/t/c. Superscript e/o (ͤ/ͦ) jsou značky dvojhlásky, ne zkratka.
- Metrika (stejná jako ve `srovnani-voynich-cgm38.md`): MI
  (koncovka předchozího slova → první znak dalšího slova), naty,
  plug-in odhad; permutační baseline mícháním následujících začátků
  UVNITŘ FOLIA, 200 permutací, seed 42; páry jen uvnitř referenční
  jednotky; páry přes hranici jednotky zvlášť; TOP10 nejčastějších
  předchozích slov (z diplomatické vrstvy, pro obě vrstvy stejně);
  formulaické bigramy (frekvence ≥ 20, definováno na dipl);
  held-out Δ log-likelihood na pár (add-alpha, alpha 0,1, oběma směry);
  TVD mezi rozděleními začátků po zkrácené vs. plné koncovce.

**Jednotka "řádku" — čtěte pozorně (§5):** u F120 a F292 je referenční
jednotka ReF blok o několika řádcích rukopisu (medián 39 resp. 54
tokenů na jednotku), u F008 (medián 19) a F019 (medián 23) je velikost
srovnatelná s Cgm 38 (průměr ~24 tokenů na řádek). "Páry uvnitř řádku"
v této zprávě proto znamenají "páry uvnitř referenční jednotky ReF";
u F292ms (rekonstruované řádky) znamenají páry uvnitř skutečného řádku
rukopisu. U F120 je to ověřeno proti snímkům (§5); u F008/F019 není
jednotka ověřena proti snímkům a uvádím to jako výhradu.

## 4. Výsledky

### 4.1 Hlavní tabulka — MI koncovka → začátek dalšího slova

MI v natech, páry uvnitř referenční jednotky, baseline mícháním uvnitř
folia (200×, seed 42). Pro srovnání: Cgm 38 a Voynich ze
`srovnani-voynich-cgm38.md` (stejná metrika, stejná baseline).

| Korpus | Vrstva | MI | Baseline | Poměr | N párů | MI bez TOP10+formule | Poměr pak | Held-out ΔLL/pár |
|---|---|---|---|---|---|---|---|---|
| Cgm 38 | dipl | 0,0634 | 0,0157 | 4,05× | 16 108 | 0,0541 | 2,66× | −0,011 |
| Cgm 38 | anno | 0,0629 | 0,0155 | 4,05× | 16 108 | 0,0532 | 2,62× | −0,011 |
| **F120 Ulmer Wundarznei** (bloky) | dipl | **0,1238** | 0,0172 | **7,18×** | 18 589 | **0,1192** | **5,50×** | **+0,034** |
| **F120** | anno | **0,1252** | 0,0171 | **7,31×** | 18 589 | **0,1229** | **5,68×** | **+0,037** |
| **F292 Wundarznei** (bloky) | dipl | **0,0750** | 0,0118 | **6,37×** | 24 477 | **0,0673** | **4,35×** | **+0,028** |
| **F292** | anno | 0,0747 | 0,0114 | 6,55× | 24 477 | 0,0669 | 4,47× | +0,028 |
| **F292ms** (rekonstruované řádky) | dipl | **0,0767** | 0,0129 | **5,96×** | 22 019 | **0,0726** | **4,05×** | **+0,023** |
| **F292ms** | anno | 0,0766 | 0,0126 | 6,08× | 22 019 | 0,0725 | 4,14× | +0,023 |
| F008 Tafeln | dipl | 0,0388 | 0,0136 | 2,86× | 21 710 | 0,0357 | 2,24× | −0,016 |
| F008 | anno | 0,0396 | 0,0136 | 2,92× | 21 710 | 0,0369 | 2,32× | −0,015 |
| F019 Rationale | dipl | 0,0479 | 0,0098 | 4,87× | 31 578 | 0,0350 | 2,55× | −0,001 |
| F019 | anno | 0,0503 | 0,0095 | 5,27× | 31 578 | 0,0363 | 2,74× | +0,003 |
| Voynich ZL3b, celý | — | 0,1315 | 0,0079 | 16,6× | 33 081 | 0,1152 | 12,9× | +0,065 |
| Voynich ZL3b, Currier B | — | 0,1721 | 0,0077 | 22,5× | 19 203 | 0,1523 | 18,2× | +0,137 |
| Voynich ZL3b, Currier A | — | 0,1076 | 0,0146 | 7,4× | 13 878 | 0,0991 | 6,0× | +0,063 |

**Fakt, který z tabulky plyne:**

- **Rozepsání zkratek vazbu neoslabí ani v jednom rukopisu.**
  Rozdíly dipl vs. anno jsou ve všech čtyřech případech do 0,0025 natu
  (F120 +0,0014; F292ms −0,0001; F008 +0,0008; F019 +0,0024) — stejně
  jako u Cgm 38 (−0,0005). Kritérium z protokolu §7 pro podporu
  operátorové hypotézy (MI po rozepsání klesne o ≥ 50 %) není splněno
  nikde.
- **Absolutní MI lékařských textů je na úrovni Voynicha.**
  F120 (0,1238) je v absolutní MI prakticky stejná jako Voynich jako
  celek (0,1315) a silnější než Currier A (0,1076); po odstranění TOP10
  i formulí je F120 (0,1192) dokonce o něco silnější než Voynich jako
  celek (0,1152). F292ms (0,0767) je silnější než Cgm 38 (0,0634).
  Naopak kontroly F008 (0,0388) a F019 (0,0479) jsou slabší než Cgm 38.
  V poměru k vlastní baseline zůstává Voynich nejsilnější (16,6× celý
  korpus, 22,5× Currier B) proti F120 7,18× a F292ms 5,96× — ale
  poměr k baseline závisí i na N a na počtu kategorií, takže
  absolutní MI a poměr je třeba číst spolu, ne jeden bez druhého.
- **Vazba přetrvá po odstranění TOP10 i formulí všude**, nejsilněji
  u lékařských textů: F120 klesne jen o ~4 % (0,1238 → 0,1192),
  F292ms o ~5 % (0,0767 → 0,0726), Voynich o ~12 % (0,1315 → 0,1152),
  Cgm 38 o ~15 % (0,0634 → 0,0541), F019 o ~27 %, F008 o ~8 %.
  Vazba tedy není nesena jen nejčastějšími slovy ani jen ustálenými
  bigramy s frekvencí ≥ 20 — v žádném z pěti historických korpusů.
  (Delší ustálené obraty a bigramy s frekvencí < 20 filtr nechytá;
  to platí pro všechny strany stejně.)
- **Held-out test ostře rozlišuje lékařské texty od kontrol.**
  F120 +0,034 / +0,037 (oba směry kladné: +0,013/+0,054 dipl),
  F292ms +0,023 / +0,023 (oba směry kladné: +0,031/+0,014 dipl),
  Voynich +0,065 (celý), +0,137 (B), +0,063 (A) — proti F008 −0,016,
  F019 −0,001/+0,003, Cgm 38 −0,011. Pravidlo P(začátek | koncovka)
  se tedy přenáší na neviděná folia u receptářů a u Voynicha, ne
  u encyklopedie, katechismu ani liturgické příručky.

### 4.2 Zkratky jako operátory? Binární příznak a zkrácené vs. plné koncovky

| Korpus | MI "předchozí je zkrácené" → začátek (dipl) | Baseline | Poměr | TVD zkr. vs. plná | MI jen po zkrácené (poměr k baseline) | MI jen po plné (poměr) |
|---|---|---|---|---|---|---|
| Cgm 38* | 0,0018 | 0,0008 | 2,25× | 0,091 | 0,2209 (1,39×) | 0,0682 (4,13×) |
| **F120** | **0,0079** | 0,0007 | **11,26×** | **0,141** | 0,1777 (**2,09×**) | 0,1399 (**7,00×**) |
| **F292ms** | **0,0031** | 0,0006 | **5,16×** | **0,113** | 0,1645 (**1,52×**) | 0,0814 (**6,01×**) |
| F008 | 0,0012 | 0,0006 | 2,02× | 0,067 | 0,1258 (1,37×) | 0,0425 (2,83×) |
| F019 | 0,0013 | 0,0007 | 1,79× | 0,077 | 0,1588 (1,73×) | 0,0516 (4,85×) |

\* Cgm 38: hodnoty z `test-zkratky-historicke.md` §4 (baseline mícháním přes
celý vzorek, ne uvnitř folia) — poměr není přímo srovnatelný s novými
čísly, uvádím ho jen orientačně.

**Fakt:** Ve všech čtyřech nových rukopisech je MI koncovka → začátek
**jen mezi páry se zkráceným předchozím** vůči vlastní baseline
**slabší** než jen mezi páry s plným předchozím (F120 2,09× vs. 7,00×;
F292ms 1,52× vs. 6,01×; F008 1,37× vs. 2,83×; F019 1,73× vs. 4,85×).
Absolutní MI po zkrácených je vyšší (0,13–0,18) jen proto, že je tam
malé n a mnoho kategorií koncovek — rozhodující je poměr k baseline,
ne absolutní číslo (stejná výhrada jako u Cgm 38).

**Fakt, který je nový proti Cgm 38:** binární příznak "předchozí slovo
je zkrácené" nese o začátku dalšího slova v lékařských textech víc
informace než v Cgm 38 (F120 MI 0,0079, 11,26× baseline, TVD 0,141;
F292ms 0,0031, 5,16×, TVD 0,113; Cgm 0,0018, TVD 0,091; kontroly
F008/F019 0,0012/0,0013, TVD 0,067/0,077). Rozdělení začátků po
zkráceném a po plném slově se tedy v receptářích liší víc než
v encyklopedii. **To ale není důkaz operátorů** — viz §6 a kontrola
v §4.4: část signálu nese pozice v řádku a část nejspíš to, která
konkrétní slova se zkracují (viz nejčastější zkrácené útvary níže),
ne samotná zkratka jako operátor.

Nejčastější zkrácené útvary (dipl → anno, n): F120 `itm̄`→`item` 80,
`Dan̄`→`Dan` 75, `wan̄`→`wan` 43, `o͗ch`→`och` 36, `den̄`→`den` 33,
`odˢ`→`oder` 32, `vn̄`→`vnd` 31, `aínē`→`ainen` 30; F292ms
`wu͗nden`→`wunden` 92, `au͗ß`→`auß` 62, `ſu͗nſt`→`sunst` 38,
`ku͗nſt`→`kunst` 31, `mu͗ſtu`→`must u` 31; F008 `dˢ`→`der` 76,
`odˢ`→`oder` 68, `vn̄`→`vnd` 65; F019 `dˢ`→`der` 140, `dı͗`→`di` 119,
`wı͗ rt`→`wirt` 114. Hustota zkratek (úzká definice): F120 15,4 %
(2 918 z 18 977 útvarů), F008 9,7 %, F292ms 8,6 %, F019 7,4 %,
Cgm 38 6,9 %. Značky: F120 macron 1 920 (kombinující 1 296 +
nad samohláskou 624), superscript s 687, superscript ostatní 497,
ꝑ 246, ꝰ 3; F292ms superscript ostatní 1 908 (z toho většina ͗ nad
samohláskou jako značka délky/dvojhlásky — viz poznámka níže),
macron 191, superscript s 77.

Poznámka k F292 (fakt, důležité pro interpretaci značek): v F292 je
naprostá většina "zkratek" podle úzké definice superscript ͗
(např. `wu͗nden`, `au͗ß`, `ku͗nſt`) — značka, která se v modernizované
vrstvě nerozepisuje přidáním písmen, ale jen normalizací (`wunden`,
`auß`, `kunst`). Na rozdíl od Cgm 38, kde superscript s znamená "er",
tu ͗ funguje spíš jako délková/diakritická značka nad samohláskou.
Úzká definice z Cgm 38 se tu proto chová jinak: "zkrácených" útvarů
je 8,6 %, ale skutečných zkratek ve smyslu "chybějící písmena"
je méně. Pro F292ms to znamená, že binární příznak "zkrácené"
zahrnuje i slova, která zkrácená nejsou — a jeho MI 0,0031 je
proto horní odhad, ne přesné číslo. (U F120, F008, F019 je
definice přiměřená: macron a superscript s tam skutečně přidávají
písmena.)

### 4.3 Páry přes hranici jednotky (řádku) — vazba mizí, jako dřív

| Korpus | MI přes hranici (dipl) | Baseline | Poměr | N |
|---|---|---|---|---|
| Cgm 38 | 0,2527 | 0,2250 | 1,12× | 676 |
| F120 (bloky) | 0,4616 | 0,4222 | 1,09× | 387 |
| F292ms (skutečné řádky) | 0,0896 | 0,0640 | 1,40× | 2 884 |
| F008 | 0,3799 | 0,2484 | 1,53× | 850 |
| F019 | 0,2200 | 0,1744 | 1,26× | 1 174 |
| Voynich ZL3b celý | 0,0369 | 0,0282 | 1,31× | 4 961 |

**Fakt:** Přes hranici jednotky je vazba ve všech korpusech jen těsně
nad baseline (1,09–1,53×), zatímco uvnitř jednotky 2,86–7,31×.
U F120/F292 (bloky) je absolutní MI přes hranici zdánlivě vysoká
(0,46/0,43), ale baseline je stejně vysoká — při malém N a mnoha
kategoriích je to výběrový šum plug-in odhadu, stejně jako u Cgm 38
(0,25 vs. baseline 0,225). Na rekonstruovaných řádcích F292ms je
poměr 1,40× — o něco vyšší než u Cgm/Voynicha, ale pořád řádově
slabší než uvnitř řádku (5,96×). Vazba je tedy vnitrořádková
(resp. vnitrobloková) i v nových korpusech.

### 4.4 Doplňující kontrola (dodatečná): nese signál "zkrácené" pozice v řádku?

Hypotéza k ověření (moje): binární příznak "předchozí je zkrácené"
může nést informaci o začátku dalšího slova jen proto, že zkratky
jsou hustší na konci řádku a začátky slov se podél řádku mění.
Test (dodatečný, zjednodušené spojování přes konec řádku — jen
značená dělení): MI příznaku → začátek jen na párech z prostředku
řádku (předchozí ve střední třetině řádku), kde poziční efekt
nepůsobí.

| Korpus | Všechny páry: poměr k baseline (TVD) | Jen prostředek řádku: poměr (TVD) |
|---|---|---|
| F120 | 10,72× (0,140) | 3,36× (0,117) |
| F292ms | 5,31× (0,112) | 2,04× (0,121) |
| F008 | 1,94× (0,066) | 1,11× (0,080) |
| F019 | 1,68× (0,077) | 1,19× (0,080) |

**Fakt:** Omezení na prostředek řádku signál příznaku výrazně zeslabí
(F120 10,72× → 3,36×; F292ms 5,31× → 2,04×; kontroly na ~1,1–1,2×),
ale u lékařských textů zbytkový signál zůstává (3,36× a 2,04×),
zatímco u kontrol téměř zmizí. Pozice tedy část signálu vysvětluje,
ne všechnu. (Moje interpretace: zbytkový signál může nést to, která
konkrétní slova se zkracují — např. ve F120 `itm̄` "item" 80×,
`Dan̄` 75× — ale přímý test této myšlenky selhal: po `itm̄` následuje
`wer` 12×, `aín` 11×, `iſt` 11×, `für` 7×, `Das` 6× — žádný
jediný dominantní následovník, který by signál nesl. Zdroj zbytkového
signálu je proto otevřený; není to důkaz operátoru, protože
specifické zkrácené koncovky nejsou prediktivnější než plné, §4.2.)

### 4.5 Pozice zkratek v řádku (fakt)

Podíl zkrácených útvarů podle pozice (úzká definice):

| Korpus | První slovo jednotky | Prostředek | Poslední slovo jednotky | Jednotek končících děleným slovem |
|---|---|---|---|---|
| Cgm 38 | 4,2 % | 6,6 % | 15,7 % | 490/693 = 70,7 % |
| F120 | 15,2 % | 15,0 % | 35,7 % | 305/390 = 78,2 % |
| F292ms | 2,7 % | 8,8 % | 13,4 % | 197/3 029 = 6,5 %* |
| F008 | 6,2 % | 9,9 % | 8,3 % | 52/851 = 6,1 % |
| F019 | 4,2 % | 7,2 % | 16,4 % | 773/1 177 = 65,7 % |

\* U F292ms je jmenovatel počet rekonstruovaných řádků; 197 je počet
rekonstruovaných řádků končících značeně děleným slovem. U F292 na
blocích je to 197/342 = 57,6 % (stejný čitatel — značená dělení leží
na koncích rekonstruovaných řádků, ne bloků).

**Fakt:** Poslední slovo řádku je zkrácené častěji než první ve všech
korpusech kromě F008 (F120 35,7 % vs. 15,2 %; F292ms 13,4 % vs. 2,7 %;
F019 16,4 % vs. 4,2 %; Cgm 15,7 % vs. 4,2 %). Poziční efekt
zkracování (písař zkracuje tam, kde mu dochází místo) je tedy obecný,
ne vlastnost jednoho rukopisu. U F008 je efekt obrácený/žádný
(8,3 % vs. 6,2 %) — výjimka, jejíž příčina není z těchto dat známa.

## 5. Ověření jednotky "řádku" — nejdůležitější metodický nález této zprávy

### 5.1 F120: folio-popisky a "řádky" ReF neodpovídají rukopisu (ověřeno na snímcích)

**Fakt (ověřeno 10. 12. 2026 proti snímkům e-codices, Gen. 26):**
Stáhl jsem snímky ff. 50r, 50v a 51r z IIIF (manifest
https://e-codices.ch/metadata/iiif/sbs-gen0026/manifest.json; snímky
`https://media.e-codices.ch/iip/sbs/sbs-gen0026/sbs-gen0026_0050r.jp2/full/1600,/0/default.jpg`
a analogicky 0050v, 0051r) a porovnal je slovo od slova s přepisem ReF.

- Rukopisná strana 50r má ~21 řádků po ~5–8 slovech (celkem ~120 slov);
  popis rukopisu v e-codices uvádí písmové pole 14 × 10 cm, 22–25 řádků
  na stranu. Začíná incipitem *"Hienauch stat vnnd volget ain nutzlich
  matery von menigerlay usserwelten kostlichen salben…"*.
- Přepis ReF "050r,01" začíná týmž incipitem a obsahuje řádky 1–2
  rukopisné strany (`HIenauch ſta͗t vnnd volget aín nutzlich matery von
  menígerlay vſſer=`).
- Přepis ReF "050r,03–04" obsahuje recept na *fyltzlaus* (hnidy) a začátek
  receptu na *krebs/fistel*, které jsou v rukopisu na straně **50v**
  (snímek: rubrika *"Ain gut salb zu den fyltzlysen"*, *"Ain salb für
  den Krebs vnd füstel"*).
- Přepis ReF "050r,07–10" obsahuje recepty *für geschwulst* a *Des
  künges salb von Engelland*, které jsou v rukopisu na straně **51r**
  (snímek ověřen).
- Přepis ReF "050r" jako celek má 1 052 whitespace tokenů; rukopisná
  strana 50r má ~120 slov. Přepis "050v" má 1 138 tokenů; rukopisná
  strana 50v má ~85 slov (3 recepty po ~5 řádcích).

**Z toho plyne (fakt):** referenční jednotky ReF pro F120 ("Blatt,
Zeile") nejsou folio a řádky rukopisu, jak jsou popsané. Jedna
referenční jednotka seskupuje několik řádků rukopisu (na 50r: jednotky
01–03 pokrývají ~21 rukopisných řádků, tj. průměrně ~7 řádků na
jednotku) a hranice jednotek padají na konce rukopisných řádků
(jednotky končí uprostřed děleného slova: `vſſer=`, `wín=`, `glo=` —
vždy na konci rukopisného řádku). Folio-popisky postupují mnohem
pomaleji než foliace rukopisu. **Mechanismus neznám** — nepodařilo se
mi zjistit, proč tomu tak je. (Hypotéza, ne fakt: ReF přepis může
používat sekundární foliaci — poznámky k F292 výslovně uvádějí
"Sekundärzählung" od Bl. 011; nebo se "Blatt" počítá jinak než
rukopisné folio. Tuto hypotézu jsem neověřil a neuvádím ji jako
zjištění.)

**Důsledek pro čísla (moje interpretace, opatrná):** Párový test dipl
vs. anno je platný beze změny — bloky jsou v obou vrstvách totožné,
stejné páry, liší se jen forma. Absolutní MI z F120 (0,1238) je ale
měřena na blocích (medián 39 tokenů), ne na skutečných řádcích:
~10 % párů uvnitř bloku překračuje skutečnou hranici řádku
a ředí tak vazbu uvnitř řádku (páry přes hranici mají MI na úrovni
baseline, §4.3). Skutečná MI uvnitř řádku je proto spíš o něco
**vyšší** než naměřených 0,1238, ne nižší. Jak velký je efekt bloků
v praxi, ukazuje kalibrace na F292 (§5.2): +2 % (0,0750 → 0,0767).
I kdyby byl u F120 efekt větší (bloky jsou tam delší než u F292),
hlavní závěr §1.4 — že receptář má absolutní MI na úrovni Voynicha —
tím není ohrožen, spíš posílen.

### 5.2 F292: skutečné řádky se podařilo rekonstruovat (hypotéza "/" = konec řádku)

**Hypotéza:** Značka "/" v přepisu F292 značí konec řádku rukopisu.
**Evidence (fakt):**

- Počet "/" se shoduje v diplomatické i modernizované vrstvě na všech
  342 referenčních jednotkách (0 rozdílů) — "/" je tedy strukturální
  značka, ne interpunkce jedné vrstvy.
- Po rozdělení jednotek na "/" vznikne 3 029 segmentů o mediánu 6 tokenů
  (průměr 8,3; p90 17) — přesně velikost skutečného řádku rukopisu
  (srov. F120: ~5–8 slov na řádek ze snímků; Cgm 38: ~24 tokenů na
  řádek ve dvou sloupcích je jiný formát, ale řádově stejný).
- Dělená slova končí na konci segmentu značeně (`können ſch=` na konci
  segmentu, pokračování `lecht…` na začátku dalšího) — přesně jako
  dělení na konci řádku.
- Po rozdělení se kvalita zarovnání dipl vs. anno zlepší z průměrného
  absolutního rozdílu tokenů 9,18 na 0,16 (max. rozdíl 54 → 13) —
  segmenty se tedy zarovnávají jako skutečné řádky, zatímco bloky
  se nezarovnávaly.
- Příklad (fakt, z přepisu): jednotka 011r,01 se dělí na `Leben` /
  `wen ſolche ſcheden` / `das von dem kömpt` / `können ſch=` — v obou
  vrstvách stejně.

**Výsledek (fakt):** Na rekonstruovaných řádcích (F292ms) je MI dipl
0,0767 (baseline 0,0129, poměr 5,96×, N = 22 019) proti 0,0750 na
blocích (poměr 6,37×, N = 24 477); anno 0,0766 proti 0,0747. Rozdíl
je +2 % v absolutní MI. Held-out +0,023 (oba směry kladné) proti
+0,028 na blocích. **Blokový efekt je tedy malý** — a to je kalibrace,
kterou používám i pro F120 (§5.1). Protože rekonstrukce není ověřena
proti snímkům rukopisu (veřejné snímky Hallesche HS se nepodařilo
najít), uvádím v této zprávě OBĚ čísla — na blocích i na
rekonstruovaných řádcích — a F292ms označuji jako hypotézu, ne fakt.

**Proč "/" ve F120 nefunguje (fakt):** Ve F120 se "/" vyskytuje jen
v 95 z 390 jednotek (celkem 485 segmentů, medián 29 tokenů) — je to
oddělovač v seznamech ingrediencí a množství (`Oleū Roſarū/ o/ o/ or`),
ne obecná značka konce řádku. Ve F008/F019 se "/" prakticky
nevyskytuje vůbec (852 segmentů na 851 jednotek; 1 178 na 1 177).
Rekonstrukce řádků dělením na "/" je proto možná jen u F292.

## 6. Co to znamená pro operátorovou hypotézu (interpretace)

**Shrnutí faktů:** (a) Vazba koncovka → začátek po rozepsání zkratek
nezmizí ani v jednom z pěti historických korpusů (Cgm 38 + 4 nové).
(b) Zkrácené koncovky nejsou prediktivnější než plné — v žádném
z pěti korpusů. (c) Absolutní MI historických textů pokrývá široké
rozmezí 0,039–0,124 a lékařské receptáře (F120 0,124; F292ms 0,077)
jsou na úrovni Voynicha (0,132) nebo nad Cgm 38 (0,063).
(d) Held-out přenositelnost mají receptáře a Voynich, ne kontroly.

**Moje interpretace (opatrná, oddělená od faktů):**

1. Operátorová hypotéza v testované podobě — "zkratka jako operátor,
   který nastavuje následující slovo" — je **na pěti historických
   rukopisech nepodpořena**: dvakrát by se musel objevit efekt
   (vazba po rozepsání zeslábne; zkrácené koncovky jsou silnější
   než plné) a neobjevil se ani jednou z deseti možností
   (5 rukopisů × 2 efekty). To hypotézu pro Voynicha nevyvrací —
   Voynich může mít jiný mechanismus než těchto pět rukopisů —
   ale ukazuje, že samotná existence silné vazby ve Voynichovi
   by operátory nedokazovala: stejně silnou vazbu mají i receptáře,
   kde zkratky operátory prokazatelně nejsou (v testované podobě).
2. Nový a důležitý vzorec je (d): přenositelnost pravidla přes folia
   mají právě receptáře a Voynich. **Hypotéza k dalšímu testování**
   (ne zjištění): přenositelnost může nést **formulovost receptů**
   — opakující se sekvence "vezmi X množství Y, udělej Z" se stejnými
   přechody na mnoha foliích — spíše než cokoli o zkratkách nebo
   o jazyce. Receptář je z podstaty věci seznam opakujících se
   úkonů se stejnými ingrediencemi a množstvími; encyklopedie,
   katechismus a liturgická příručka takovou repetitivní strukturu
   nemají. Pokud je to tak, pak je voynichská přenositelnost
   slučitelná i s tím, že Voynich je (nebo obsahuje) formulový/
   repetitivní text — a to je alternativa, kterou je třeba testovat
   přímo (odstranění receptových formulí delších než bigram;
   srovnání s nereceptářským textem stejného žánru jako Voynich —
   pokud se žánr Voynicha dá určit, což zatím nelze).
3. Absolutní MI sama o sobě nerozlišuje "běžný" a "výjimečný" text:
   rozpětí mezi historickými kontrolami je 3× (0,039 F008 až 0,124
   F120) a Voynich (0,132) leží těsně nad horním okrajem tohoto
   rozpětí, ne několikanásobně nad ním. Poměr k baseline je
   citlivější (Voynich 16,6× vs. historické 2,86–7,18×), ale i ten
   závisí na N a na počtu kategorií. Pro příští srovnání doporučuji
   — stejně jako v `srovnani-voynich-cgm38.md` — primárně poměr
   k baseline a held-out Δ log-likelihood, absolutní MI jen jako
   doplněk, a hlavně **kontrolní skupinu stejného žánru**
   (receptáře proti receptářům), ne libovolné historické texty.
4. Vnitrořádkovost vazby (§4.3) platí i v nových korpusech: ať už je
   mechanismus jakýkoli, působí uvnitř řádku, ne přes jeho konec.
   Pro operátor přes hranici slov by to znamenalo operátor, který
   se na konci řádku "vypíná" — což je možné (řádek jako jednotka
   opisování), ale je to další předpoklad, který by bylo třeba
   doložit, ne předpokládat. (Toto je otázka pro úsek 3 — záhada
   hranic řádků — ne pro tento úsek.)

## 7. Co se nepodařilo / near-misses (přiznání)

### 7.1 Staženo, ale pro párový test nepoužitelné

**F002 — Runtingerbuch (1383–1407), Regensburg, Stadtarchiv,
Histor. II,1.** Obchodní kniha rodiny Runtingerů, severní bavorština,
próza, rukopis. Diplomatický Lesetext
https://www.linguistics.rub.de/ref/pub/texts/F002_dipl.pdf (HTTP 200,
117 047 bajtů, 11 stran, md5 `f42b35dff66ee0430a37ea7f40a38fdb`);
modernizovaný Lesetext
https://www.linguistics.rub.de/ref/pub/texts/F002_anno.pdf (HTTP 200,
104 625 bajtů, 12 stran, md5 `69c42d6cfccd45708f9f61af45748994`).
Hlavička slibuje 13 553 slovních forem; stažený soubor obsahuje jen
28 referenčních jednotek (001,01–002,03), 13 523 dipl tokenů.
**Důvod nepoužití (fakt):** jedna "jednotka" je celý účetní zápis —
až 3 204 tokenů v jediné jednotce (001,01) — ne řádek rukopisu.
Páry "uvnitř řádku" by tu znamenaly páry uvnitř celého zápisu
o stovkách slov a nebyly by srovnatelné s Cgm 38 ani s Voynichem.
Netestoval jsem na tom nic. (Navíc je to obchodní kniha, ne lékařský
text, a zkratky jsou tam převážně měny/míry: `dn⑩`, `guld̄`, `tukat`.)

### 7.2 V ReF existují, ale mimo zadaný rozsah 13.–15. století

- **F167 Kräuterbuch/Rezeptsammlung**, 1511, rukopis, ripuarština
  (KraeRez) — herbář/receptář s dipl+anno, ale až 16. století.
- **F015 Hausbuch Prell**, 1. čtvrtina 16. stol., Heidelberg cpg 229,
  "Realientexte (Hausbuch, Rezeptbuch)", 18 433 slovních forem —
  receptář, ale 16. století.
- **F081 Feldbuch der Wundarznei** (Hans von Gersdorff), 1517, **tisk**,
  ne rukopis — Wundarznei, ale 16. století a tisk.
- **F151 Arzneibuch** (Oswald Gabelkover), 1603, tisk — mimo rozsah.
- **F292** je z 1495–1505, tj. na samém konci 15. století — zahrnuto,
  ale s touto výhradou. **F137 Buch aller verbotenen Kunst**
  (Johannes Hartlieb, c. 1465, alchymie/magie, Heidelberg cpg 478)
  má dipl+anno a je z 15. století — nestáhl jsem ho v tomto úseku
  (není lékařský, je to alchymie/mantika); je to kandidát pro
  příští rozšíření.

### 7.3 Latinské lékařské texty, herbáře a receptáře — párová data se nezískala

Výchozí zpráva z 10. 12. 2026
(`research_notes/medieval-medical-manuscripts-abbreviatio-20261210-0838/report.md`)
našla pět rukopisů se snímky + tištěnou edicí, ale párová stažitelná
data (diplomatický + rozepsaný přepis) jen u Cgm 38. V tomto úseku
jsem znovu ověřil:

- **OVI (Egerton 2020, Carrara Herbal, *Serapiom*):** text Ineichenovy
  edice je v OVI jen k prohlížení a hledání; hromadné stažení textů
  je výslovně zakázáno ("Brief citations may be downloaded for
  research purposes, but it is prohibited to download the texts"
  — Scuola Normale Superiore, přehled italských korpusů).
  A i kdyby se text stáhnout dal, je to jen rozepsaná vrstva —
  diplomatický přepis Egerton 2020 neexistuje. **Párový test
  neproveditelný bez ručního přepisu ze snímků.**
- **e-codices:** TEI je jen metadata a popisy rukopisů, ne přepisy
  textů (ověřeno rešerší 10. 12. 2026; výjimky jako Ženevské
  Ms. lat. 55 bis jsou novověké faksimile, ne středověké lékařské
  texty). Pro tento úsek byly e-codices užitečné jinak: snímky
  Gen. 26 umožnily ověřit foliaci F120 (§5.1). **Párový test
  neproveditelný.**
- **DigiVatLib (Pal. lat. 1317, Guy de Chauliac) a BL IIIF
  (Egerton 747, Egerton 2020, Sloane 4016):** jen snímky; tištěné
  edice (McVaugh 1997, Ventura 2009, Ineichen 1962–1966) nejsou
  volně ke stažení jako text. **Párový test by vyžadoval ruční
  přepis ukázky ze snímků a zarovnání s tištěnou edicí — práce
  na dny, ne součást tohoto úseku.** Nic jsem na vymyšlených
  datech netestoval.
- **ReM (Referenzkorpus Mittelhochdeutsch, 1050–1350):** má stejnou
  párovou strukturu jako ReF (diplomatický + modernizovaný +
  normalizovaný Lesetext) a pokrývá 13. století — je to reálný
  kandidát pro příští rozšíření (např. lékařské texty 13. století,
  pokud tam jsou). V tomto úseku jsem ho už nestihl projít celý;
  uvádím ho jako otevřenou možnost, ne jako ověřený nález.

**Shrnutí §7:** Jediným zdrojem párových stažitelných dat zůstává
rodina referenčních korpusů (ReF, případně ReM/ReN/ReA). Latinský
lékařský rukopis s oběma vrstvami ke stažení se v tomto úseku
nepodařilo získat — přiznávám to otevřeně; nové kontroly jsou
německé, ne latinské. To je omezení kontrolní skupiny, ne chyba
metody.

## 8. Omezení (upřímně)

- **Čtyři nové korpusy, jeden jazyk** (němčina), jedno století
  převažuje (15. stol.; F019 je 1384, F292 1495–1505). Latinská
  kontrola chybí (§7.3). Žádný z nových korpusů není herbář
  v užším smyslu; nejblíž jsou receptáře (F120, F292).
- **F120 má nespolehlivé folio-popisky a blokovou jednotku** (§5.1).
  Jeho absolutní MI se smí srovnávat jen s touto výhradou; kalibrace
  blokového efektu na F292 (+2 %) je jen jeden případ.
- **F292ms je hypotéza** ("/" = konec řádku), ne fakt ověřený na
  snímcích. Uvádím proto obě čísla.
- **F008/F019: jednotka neověřena proti snímkům.** Jejich medián
  tokenů na jednotku (19/23) je srovnatelný s Cgm 38 (~24), takže
  je pravděpodobné, že jde o skutečné řádky — ale "pravděpodobné"
  není "ověřeno".
- **MI závisí na počtu kategorií a na N.** Počty kategorií jsou
  srovnatelné (25–27 koncovek × 25–27 začátků u všech nových
  korpusů; Cgm 24×24; Voynich 25×22), N se liší (18 589–31 578
  párů u nových korpusů vs. 33 081 u Voynicha a 16 108 u Cgm 38).
  Baseline to zohledňuje, ale absolutní MI je přesto hrubší měřítko
  než poměr k baseline a held-out. Verdikt v §1 je proto rozlišený
  podle měřítka.
- **Definice "zkratky"** je převzata z Cgm 38 (německý systém
  s macronem a superscript s). Ve F292 se většina "zkratek" podle
  této definice chová jako délková značka (§4.2) — binární příznak
  je tam horní odhad. V latinských textech by byl systém jiný
  (Cappelli: suspenze, kontrakce, znaky p, Tironian *⁊*), takže
  definice by se musela přizpůsobit — další důvod, proč latinská
  kontrola chybí.
- **Formule** jsou definovány jen jako bigramy s frekvencí ≥ 20.
  Delší ustálené obraty (typické pro recepty: "Nym X lot Y, thuo
  es zuo Z") filtr nechytá. To je zvlášť důležité pro interpretaci
  §6.2 — receptová formulovost může nést víc vazby, než filtr
  odstraní.
- **Diplomatický přepis je kódování značek v Unicode, ne inkoust**
  (stejná výhrada jako u Cgm 38). Pro F120 to platí dvojnásob:
  přepis navíc neodpovídá foliaci rukopisu (§5.1).
- **F002 nebyl testován** (jednotka = účetní zápis, §7.1).
- **Held-out u F120/F292** má jen 20 resp. 11 folií; u F292ms
  11 folií. Malý počet folií znamená, že split na poloviny je
  hrubý; oba směry jsou ale kladné, což výsledek posiluje.

## 9. Soubory

- Zpráva: `~/workspace/voynich/rozsireni-historicke.md` (tento soubor)
- Skript: `~/workspace/voynich/test_rozsireni_historicke.py`
  (reprodukovatelný; seed 42, 200 permutací, alpha 0,1)
- Výsledky: `~/workspace/voynich/rozsireni_historicke.json`
- Data: `~/workspace/voynich/data-historicke/` —
  `F120_dipl.pdf`, `F120_anno.pdf`, `F008_dipl.pdf`, `F008_anno.pdf`,
  `F019_dipl.pdf`, `F019_anno.pdf`, `F292_dipl.pdf`, `F292_anno.pdf`,
  `F002_dipl.pdf`, `F002_anno.pdf` (+ extrahované `.txt`)
- Snímky ke kontrole F120 (dočasně v `/tmp`, nejsou součástí
  pracovních dat): `gen0026_50r.jpg`, `gen0026_0050v.jpg`,
  `gen0026_0051r.jpg` (e-codices, CC0); IIIF manifest
  `/tmp/gen0026_manifest.json`
- Vstupní protokol: `~/workspace/voynich/test-zkratky-historicke.md` §7
- Předchozí srovnání: `~/workspace/voynich/srovnani-voynich-cgm38.md` +
  `srovnani_voynich_cgm38.json`
- Zdroje k §7: `~/workspace/research_notes/medieval-medical-manuscripts-abbreviatio-20261210-0838/report.md`;
  ReF detaily: https://www.linguistics.ruhr-uni-bochum.de/ref/corpus/details.html;
  ReM detaily: https://www.linguistics.ruhr-uni-bochum.de/rem/corpus/details.html
