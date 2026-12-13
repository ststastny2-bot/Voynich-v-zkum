# Rozšířené srovnání Voynich vs. historické kontroly — souhrnná zpráva

**Program:** Navazující výzkum zadaný Dášou, 10. 12. 2026 — vybudovat dostatečně kvalitní historickou kontrolní skupinu, aby bylo možné rozlišit běžné vlastnosti středověkých textů od skutečně neobvyklých vlastností Voynichova rukopisu.
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas (koordinace pěti úseků, každý s vlastní zprávou, skriptem a JSON)
**Status:** Hotovo — pět úseků dokončeno, verdikt je rozlišený po částech (viz §1).

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§7 je spočítáno z níže uvedených souborů nebo ověřeno proti snímkům/katalogům; čísla uvádím s N a baseline.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako operátory ve středověkých systémech zkracování — zakončení (zkráceného) slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1 a §8. Žádný jednotlivý výsledek sám o sobě nepřisuzuji jazyku ani zápisu — podle Dášina upřesnění může přetrvání vazby po rozepsání znamenat skladbu, ustálené formule nebo četnost slov, stejně jako jazyk; vymizení by vliv zápisu jen podpořilo, ne dokázalo. Nepředpokládám konkrétní jazyk Voynicha ani více písařů.
- **Metodické pravidlo (Dáša):** Nová kritéria se stanovují před zahájením výpočtů; původní kritéria se zpětně nemění. Pokud potřebná historická data nelze získat, přiznává se to otevřeně a reálné výsledky se nenahrazují odhady.

## 1. Souhrn — nová kritéria, hlavní verdikt po částech, co zůstává nezodpovězeno

### Nová kritéria K1–K5 (zapsaná v úseku 2 před jakýmkoli výpočtem)

Původní kritéria ze §7 `srovnani-voynich-cgm38.md` se **nemění ani zpětně neupravují** — jsou citována v úseku 2, §1. Nová kritéria jsou dodatečná:

- **K1 — stejně velké vzorky:** srovnatelné = poměr absolutních MI Voynich/Cgm < 2 na všech N (5k/10k/16k) a překryv 95% intervalů alespoň na dvou úrovních; výjimečné = poměr ≥ 3 všude bez překryvu; mezi tím hraniční.
- **K2 — přebytek nad baseline:** srovnatelné = poměr přebytků E = MI − baseline < 2 a poměr poměrů R = MI/baseline < 2; výjimečné = obojí ≥ 3 s nepřekrývajícími se intervaly; mezi tím hraniční; rozchod E vs. R se uvádí rozlišeně.
- **K3 — poziční baseline:** permutace zachovávající pozici útvaru v řádku; podíl vazby vysvětlený pozicí P < 0,25 = málo, P > 0,50 = většina; srovnatelnost po poziční korekci podle E_pos.
- **K4 — predikční přínos:** výjimečná přenositelnost = 95% interval ΔLL Voynicha celý > 0 a Cgm celý ≤ 0 a ΔLL(Voynich) ≥ +0,05 natu/pár.
- **K5 — robustnost:** verdikt smí být označen za robustní jen tehdy, drží-li přes N, přes vyhlazování α = 0,01/0,1/0,5/1,0 a alespoň ve 2 ze 3 schémat splitu trénink/test.

### Hlavní verdikt po částech

| Otázka | Verdikt |
|---|---|
| Je historická kontrolní skupina teď dostatečná? | **Ne — je lepší, ale pořád německá a žánrově nevyvážená.** Pět historických korpusů místo jednoho (Cgm 38 + F120, F292, F008, F019), z toho dva lékařské receptáře. Latinský lékařský rukopis s párovými daty se získat nepodařilo (§2). |
| Je voynichská vazba v absolutní MI výjimečná? | **Ne.** Proti Cgm 38 je 1,6–2,1× při stejném N (K1 hraniční); proti receptáři F120 je v absolutní MI prakticky stejná (0,1315 vs. 0,1238; po filtrech F120 dokonce 0,1192 vs. 0,1152). Tvrzení "několikanásobně silnější než historické texty" po rozšíření **neplatí**. |
| Je voynichská vazba výjimečná vůči náhodě? | **Hraniční až výjimečná podle měřítka.** Přebytek nad baseline 2,6× proti Cgm (K2 hraniční, stabilní vůči N); poměr k baseline 4,1× při plném N, ale jen 2,8× při stejném N — citace 4,1× bez udání N je zavádějící. Proti F120 je poměr 16,6× vs. 7,18× (2,3×). |
| Přenáší se voynichské pravidlo na nová folia? | **Ano, a to je nejsilnější rozdíl proti Cgm 38 — ale ne výsada Voynicha.** Voynich +0,065 (B +0,137), Cgm −0,011; K4 je však formálně závislá na volbě bootstrapového intervalu (percentilový: výjimečná; basic: hraniční). Receptáře F120 (+0,034) a F292 (+0,023) se přenášejí také; kontroly F008/F019 ne. |
| Vysvětluje pozice v řádku vazbu? | **Ne.** Poziční baseline vysvětluje P ≈ 0 u obou korpusů (K3). |
| Je zeslabení přes hranici řádku běžné? | **Ano, ve všech pěti historických korpusech** (uvnitř 2,86–7,31× nad baseline, přes hranici 1,09–1,53×). Ve Voynichovi je hranice "tvrdší" (běžný konec řádku přebytek přesně 0), ale rozdíl proti Cgm (0,028) je na hranici měřitelnosti. |
| Slábne vazba už před koncem řádku? | **Ne.** Pokles je skokový na hranici, ne postupný; poslední pár v řádku je stejně silný jako páry daleko od konce. |
| Je rozsah Cgm 38 "17 folií"? | **Ne — oprava.** Vzorek je 17 sloupců, 5 folií (009ra–013ra, 693 řádků). Viz §6. |
| Je dělení Currier A/B správné? | **Přibližné, míchá 12 folií (23 stran).** Přepočet podle IVTFF `$L` ale čísla téměř nemění (B 0,1721 → 0,1672). Doporučeno primární dělení podle `$L` podle stránky. Viz §6. |
| Předpovídají zkrácené koncovky začátek dalšího slova silněji než plné? | **Ne — v žádném z pěti historických korpusů.** Poměry 1,37–2,09× po zkrácených vs. 2,83–7,00× po plných. Operátorová hypotéza v testované podobě se na historických datech nepotvrzuje. |
| Vysvětluje některá testovaná alternativa rozdíl Voynich vs. Cgm celý? | **Ne.** Gramatické kolokace, formule, místní opakování, písařské konvence ani naivní kopírování rozdíl celé nevysvětlují; po nejpřísnějších filtrech zůstává Voynich 5–14× nad baseline, Cgm 1,3–2,6×. Jediný model, který reprodukuje celý voynichský otisk (MI, poměr, held-out, mizení přes řádek), je slovní bigram s resetem na začátku řádku — ten ale nerozlišuje "generování z bigramů" od "jazyka". |

### Co zůstává nezodpovězeno

1. **Latinská kontrola** — žádný latinský lékařský rukopis s párovými stažitelnými přepisy se nepodařilo získat; všechny nové kontroly jsou německé (ReF).
2. **"Běžná úroveň" historických textů obecně** — pět korpusů, jeden jazyk, převaha 15. století; žánr (receptář vs. encyklopedie) ovlivňuje výsledky víc než se čekalo.
3. **Mechanismus voynichské vazby** — operátory, syntax, formule, frekvence ani bigramové generování nejsou rozlišeny; G1 s resetem je dostačující, ne prokázaný mechanismus.
4. **Nesrovnalost metadat ReF** ("ca. 17 100 WF" pro tři bloky, přičemž vzorek 17 sloupců už obsahuje ~16 800 útvarů) a chybějící bloky Cgm 38 (101va, 204rb).
5. **Folio 51** jako jediná anomálie Currierova dělení (markery B-like, literatura jednotně A, malé n).

## 2. Úsek 1 — Rozšíření historického srovnání

**Dílčí zpráva:** `rozsireni-historicke.md` · **Skript:** `test_rozsireni_historicke.py` · **Výsledky:** `rozsireni_historicke.json` · **Data:** `data-historicke/` (F120/F008/F019/F292/F002 dipl+anno PDF i TXT)

Čtyři nové párové korpusy z Referenzkorpus Frühneuhochdeutsch (ReF), všechny se stažitelným diplomatickým i modernizovaným Lesetextem:

| Sigla | Rukopis / dílo | Datace | Jazyk | Téma | Rozsah stažených dat |
|---|---|---|---|---|---|
| F120 | Schaffhausen, Cod. Gen. 26 — Ulmer Wundarznei | 4. čtvrtina 15. stol. | němčina (schwäbisch) | lékařství: receptář (salby, rány) | ref 050r,01–059v,15; 390 jednotek; 18 589 párů |
| F292 | Halle, 23 G, 38 — Wundarznei (Heinrich von Pfalzpaint) | 1495–1505 | němčina (slezština) | lékařství: chirurgie | ref 011r,01–016r,12; 342 jednotek; 24 477 párů na blocích; 3 029 rekonstruovaných řádků (F292ms), 22 019 párů |
| F008 | BSB cgm 234 — Tafeln christlicher Weisheit | c. 1448 | němčina | katechismus (kontrola) | ref 124va,01–130ra,23; 851 jednotek; 21 710 párů |
| F019 | ÖNB CVP 2765 — Rationale divinorum officiorum | 6. 4. 1384 | němčina | liturgická příručka (kontrola 14. stol.) | ref 001ra,01–006vb,27; 1 177 jednotek; 31 578 párů |

Hlavní tabulka MI koncovka → začátek (páry uvnitř referenční jednotky, baseline mícháním uvnitř folia, 200×, seed 42):

| Korpus | MI dipl | MI anno | Poměr dipl | MI bez TOP10+formule | Held-out ΔLL/pár |
|---|---|---|---|---|---|
| Cgm 38 | 0,0634 | 0,0629 | 4,05× | 0,0541 | −0,011 |
| **F120** | **0,1238** | 0,1252 | **7,18×** | **0,1192** | **+0,034** |
| **F292ms** | **0,0767** | 0,0766 | **5,96×** | **0,0726** | **+0,023** |
| F008 | 0,0388 | 0,0396 | 2,86× | 0,0357 | −0,016 |
| F019 | 0,0479 | 0,0503 | 4,87× | 0,0350 | −0,001 |
| Voynich ZL3b celý | 0,1315 | — | 16,6× | 0,1152 | +0,065 |
| Voynich Currier B | 0,1721 | — | 22,5× | 0,1523 | +0,137 |
| Voynich Currier A | 0,1076 | — | 7,4× | 0,0991 | +0,063 |

Fakta: (a) Vazba po rozepsání nezmizí ani v jednom rukopisu (rozdíly dipl vs. anno do 0,0025 natu). (b) Zkrácené koncovky nejsou prediktivnější než plné nikde (F120 2,09× vs. 7,00×; F292ms 1,52× vs. 6,01×; F008 1,37× vs. 2,83×; F019 1,73× vs. 4,85×). (c) Historické rozpětí absolutní MI je 0,039–0,124 — Voynich (0,132) leží těsně nad horním okrajem, ne několikanásobně nad ním. (d) Held-out rozlišuje receptáře (F120, F292) a Voynicha od kontrol (F008, F019, Cgm).

Metodické varování (ověřeno na snímcích e-codices, ff. 50r–51r): referenční jednotky ReF u F120 nejsou řádky rukopisu, ale bloky o několika řádcích (přepis "050r" má 1 052 tokenů, rukopisná strana ~120 slov); folio-popisky neodpovídají foliaci rukopisu. Párový test tím není dotčen (bloky jsou v obou vrstvách totožné), kalibrace na F292 ukazuje blokový efekt jen +2 % MI. U F292 se skutečné řádky podařilo rekonstruovat dělením na "/" (F292ms) — hypotéza, ne fakt ověřený na snímcích; uvádějí se obě čísla.

Nepodařilo se: latinský lékařský rukopis s párovými daty (OVI zakazuje hromadné stahování a má jen rozepsanou vrstvu; e-codices, DigiVatLib a BL IIIF jen snímky + tištěné edice bez volného textu). F002 Runtingerbuch stažen, ale nepoužitelný (jedna jednotka = celý účetní zápis o 3 204 tokenech). Kandidáti pro příště: ReM (1050–1350, stejná párová struktura), F137 Hartlieb (alchymie, c. 1465).

## 3. Úsek 2 — Zpřesnění statistického srovnání

**Dílčí zpráva:** `zpresneni-statistiky.md` · **Skript:** `test_zpresneni_statistiky.py` · **Výsledky:** `zpresneni_statistiky.json`

Kritéria K1–K5 viz §1. Výsledky (Voynich vs. Cgm 38, jen tyto dva korpusy):

- **K1 hraniční:** poměr absolutních MI 1,59 (5k) / 1,91 (10k) / 2,14 (16k); roste s N, protože MI Cgm klesá s N rychleji (plug-in bias ~(Kx−1)(Ky−1)/2N ≈ 0,050 při 5k). Intervaly MI se nepřekrývají ani percentilově, ani bias-korigovaně.
- **K2 hraniční / rozlišené:** poměr přebytků E 2,55–2,64×, stabilní vůči N; poměr poměrů R 4,11× při plném N, ale jen 2,76–2,90× při stejném N.
- **K3 — pozice vysvětluje ~0:** P ≈ 0 u obou korpusů ve všech třech pozičních variantách (max. 0,085 v přesné variantě u Cgm, artefakt 14,9 % singletových strat). Po poziční korekci poměr přebytků 2,63–2,82 (celý korpus, hraniční), 3,45–3,78 (Currier B, výjimečný i po korekci).
- **K4 — bodově kvalitativní rozdíl, formálně závislý na intervalu:** Voynich ΔLL +0,065 (chrono) / +0,117 (sudé-liché) / +0,116 (náhodné), kladný ve všech α i schématech; Cgm −0,036 až +0,016, kolem nuly, znaménko se překlápí s α. Percentilový bootstrap CI: V celý > 0, Cgm celý ≤ 0 (→ výjimečná přenositelnost); basic (bias-korigovaný) CI Cgm obsahuje 0 (→ hraniční).
- **K5 částečně robustní:** směr a řád rozdílů drží všude; přesné zařazení závisí na N (K1) a na α (K4, strana Cgm).

Caveat: blokový bootstrap je vychýlený — percentilový 95% interval MI u Cgm neobsahuje bodový odhad (0,0634 < dolní mez 0,0679; posun +0,014), u ΔLL posun −0,033. Proto se uvádějí i basic intervaly. Cgm má jen 17 sloupcových jednotek (viz §6), bootstrap se 17 clustery je hrubý.

Zpřesnění původní rozlišený verdikt neobrátilo, ale zúžilo: nejsilnější tvrzení, které data unesou, je ~2,6× v přebytku nad baseline (stabilně) a přenositelnost na nová folia; v absolutní MI při stejném N jen 1,6–2,1×, tedy ne několikanásobně.

## 4. Úsek 3 — Záhada hranice řádku

**Dílčí zpráva:** `hranice-radku.md` · **Skript:** `test_hranice_radku.py` · **Výsledky:** `hranice_radku.json`

Poznámka k časování: úsek 3 pracoval v době, kdy byl v workspace jen Cgm 38; úsek 1 dodal čtyři další rukopisy později. Níže proto uvádím nálezy úseku 3 pro Voynich vs. Cgm a doplňuji je o cross-line čísla z úseku 1, která "běžnost" posuzují na pěti korpusech.

- **Zeslabení přes hranici je v Cgm 38 stejného směru jako ve Voynichovi** (uvnitř 4,05×, přes hranici 1,12×; Voynich 15,4× → 1,25×). S pěti korpusy z úseku 1: přes hranici 1,09× (F120), 1,40× (F292ms, skutečné řádky), 1,53× (F008), 1,26× (F019) — zeslabení je tedy společné všem testovaným historickým textům, ne voynichská zvláštnost.
- **Konec odstavce není silnější hranicí než běžný konec řádku.** Ve Voynichovi (ZL3b, 736 odstavců podle značek `<%>`/`<$>`): běžný konec řádku přebytek −0,0002 (p = 0,52; IT2a −0,0017), konec odstavce +0,0099 (p = 0,16; IT2a −0,0042) — oba na nule, rozdíl neměřitelný. Nízko-dimenzionální míry (r/l, -dy → qo-) ukazují nulu i tam. V Cgm je odstavec netestovatelný (0× ¶, žádné značky).
- **Žádný gradient před koncem řádku.** Voynich: poslední pár MI 0,149 (přebytek 0,118), d=1: 0,157 (0,130), d≥4: 0,143 (0,129); transfer-test z d≥4 na poslední pár +0,085 ± 0,009. Pokles je skokový na hranici, ne postupný. V Cgm je gradient plochý v rámci širokých intervalů.
- **První slovo odstavce má vlastní pravidla** (p 45 %, t 23 %, k 11 % vs. p 1,3 % u běžných řádků); transfer-test přes konec odstavce proto škodí víc (−0,215) než přes běžný konec (−0,092) — ne proto, že by asociace byla silnější, ale protože marginální rozdělení začátků je jiné.
- **Nový strukturální rozdíl:** v Cgm je vnitrořádková asociace obecná (koncovka→začátek 0,048, začátek→začátek 0,051, koncovka→koncovka 0,045 — stejně silné); ve Voynichovi je koncovka→začátek (0,123) asi 5× silnější než ostatní směry.
- **Měřitelnost:** Cgm přes hranici jen 676 párů při 21×22 kategoriích, plug-in bias ≈ 0,31, přebytek 0,028 je slučitelný s nulou i s polovinou vnitrořádkové síly. Voynich přes hranici odstavce jen 493 párů (bias ≈ 0,13) — plná MI tam neměří nic.

Interpretace (odděleně): řádek je jednotka, odstavec nikoli (pro tuto vazbu). Mechanismus operuje na úrovni řádku, ne proudu slov ani odstavce. Pro operátorovou hypotézu by to znamenalo operátor, který se na konci řádku "vypíná" — další předpoklad k doložení, ne k předpokládání.

## 5. Úsek 4 — Kontrola dosavadních dat

**Dílčí zpráva:** `kontrola-dat.md` · **Skript:** `test_kontrola_dat.py` · **Výsledky:** `kontrola_dat.json`

### (a) Cgm 38: 17 sloupců, ne 17 folií — oprava

Hlavička PDF i stránka ReF uvádějí referenční systém folio (r/v) / sloupec (a/b) / řádek; značka `009ra` = folio 9, recto, sloupec a. Přepočet ze stažených souborů: první/poslední reference 009ra,01 / 013ra,41, 693 řádků bez mezer, **17 sloupců, 5 folií** (9–12 úplná, 13 jen sloupec ra), 41 řádků na sloupec (012ra/rb 39). Opravuje se tím `srovnani-voynich-cgm38.md` (§2, §4, §8) i pole `"n_folios": 17` v JSON (jde o sloupce). Held-out split byl split podle 17 sloupců (8/9), ne folií — výsledek se nemění. Menší oprava: počty tokenů v `test-zkratky-historicke.md` mají být 18 402 / 17 799, ne 18 444 / 17 841 (JSON měl správně).

Nesrovnalost metadat ReF zůstává otevřená: vzorek 17 sloupců obsahuje ~16 800 útvarů, tedy ~98 % z udávaných "ca. 17 100 WF" pro všechny tři bloky (91 sloupců, při této hustotě ~90 000 forem). Buď se údaj vztahuje jen k přepsané části, nebo je chybný, nebo "WF" počítá něco jiného.

### (b) Currier A/B: staré dělení míchá 12 folií, čísla se téměř nemění

Tři zdroje: naše rozsahové dělení (B: 39, 40, 49–56, 75–86, 103–116) vs. IVTFF značky `$L` podle stránky (přímo v datech; ZL3b i IT2a shodné; 114 A / 82 B / 30 bez značky) vs. Currierova ruka podle stránky (Reeds, 133 stran). Liší se na 37 stranách: staré B, ale A podle obou zdrojů: folia 49, 51, 52, 53, 54, 56; staré A, ale B: folia 34, 41, 43, 46, 48 (+ 33v); staré A, ale B podle IVTFF: folia 26, 31, 33r (ruka A), 57r, 66, 94, 95. IVTFF `$L` a Reedsova ruka se liší jen na 5 stránkách (26r/v, 31r/v, 33r — ruka A, jazyk B); markery tam sledují jazyk, ne ruku.

Přepočet MI podle IVTFF: B 0,1721 → **0,1672**, A 0,1076 → **0,0992** (ZL3b); r/l TVD v B 0,310 → 0,309; poměr k Cgm 2,71× → 2,64×. Verdikt se nemění. Jediné folio, kde markery ukazují opačně než oba literární zdroje, je **folio 51** (A; qo- 17,7 %, -dy 14,7 %, P(qo-|-dy) 45 %, malé n = 170 tokenů). Folio 57 je artefakt míchání 57r (B) a 57v. Nové zjištění: v samotném herbalu (Reeds, jen 1–57) je vazba -dy→qo- slabá v obou skupinách a není B-specifická (B 14,0 % vs. 6,6 %; A 16,8 % vs. 6,9 %); silná je až v biologické a receptové části.

Doporučení: primární dělení pro další práci = **IVTFF `$L` podle stránky**; staré rozsahové dělení jen jako aproximace; neznačené stránky (67–73, 65r/v, 57v, 116v) držet mimo A/B.

### (c) Konkrétní dvojice koncovek v Cgm 38

Kontrasty mezi zkracovacími značkami **nejsou průkazné**: macron-final vs. sup-s-final MI 0,0289 proti permutačnímu průměru 0,0179 a maximu 0,0436 (pod maximem náhody), TVD 0,208; macron-n vs. plain-n MI 0,0056 vs. max 0,0071. Kontrasty mezi prostými písmeny reálné jsou (n vs. m TVD 0,293, MI 0,0323, 11,4× nad baseline; n vs. t 9,69×; r vs. t 11,04×) — ale nejsilnější z nich je z poloviny nesen jediným slovem "dem" (323/650), takže jde o kontrast identity frekventovaných funkčních slov, ne o efekt písmene. Voynichské r/l (MI 0,0866, 29,9×, TVD 0,310) přežívá minimální páry; pro Cgm minimální páry netestovány — otevřený bod.

## 6. Úsek 5 — Alternativní vysvětlení

**Dílčí zpráva:** `alternativni-vysvetleni.md` · **Skript:** `test_alternativni_vysvetleni.py` · **Výsledky:** `alternativni_vysvetleni.json`

| Alternativa | Verdikt pro Voynicha | Verdikt pro Cgm 38 |
|---|---|---|
| A. Gramatické kolokace frekventovaných slov | **Oslabena** — po odstranění TOP100 na obou stranách zůstává 5,1× baseline; mezi vzácnými slovy absolutní MI 0,116 z 0,132 | **Potvrzena jako hlavní nositel** — po odstranění TOP100/funkčních slov padá poměr na 1,3–2,0× |
| B. Ustálené formulace (bigramy i trigramy) | **Oslabena** — po odstranění bigramů ≥3 a trigramů ≥3 zůstává 13,7×; opakované trigramy prakticky neexistují (150 párů vs. 675 v Cgm) | **Oslabena** — poměr padá ze 4,05× na 2,6×, ale ne na baseline |
| C. Místní opakování slov (copy efekt) | **Oslabena** — po odstranění opakování ±20 zůstává 12,9× a held-out +0,053 | **Oslabena** — copy-rate je v Cgm vyšší (16,8 % vs. 12,2 %) při slabší vazbě |
| D. Písařské konvence (sekce/folia/pozice) | **Oslabena** — vazba je ve všech sekcích, všech 48 foliích i na všech pozicích řádku | **Oslabena** — vazba je v celém vzorku, nejsilnější ve středu řádku |
| E1. Naivní kopírování | **Vyloučeno** — 2–13 % reálné síly, záporný held-out; původní měření z `test-karel-rl.md` reprodukováno (0,0019/0,0018/0,0036 vs. 0,0015/0,0018/0,0038) | **Vyloučeno** |
| E2. Znakový bigram (G2) | **Vyloučeno** — 0,99× baseline; vnitroslovní MI reprodukuje (1,148 vs. 1,145), délky slov ne | netestováno |
| E3. Slovní bigram + reset na řádku (G1lr) | **Zůstává otevřený** — reprodukuje všechny čtyři headline hodnoty (MI 0,109, poměr 21,6×, held-out +0,094, cross-line 1,03×) | **Částečně** — reprodukuje MI, poměr i cross-line, NE záporný held-out (+0,022 vs. −0,011) |

Interpretace (odděleně): po všech filtrech zůstává poměr k baseline u Voynicha 5–14×, u Cgm jen 1,3–2,6× — rozdíl není artefakt frekventovaných slov, frází, opakování ani jedné sekce. Současně slovní bigramový proces s resetem na začátku řádku reprodukuje voynichský otisk celý — k vysvětlení síly, přenositelnosti i vnitrořádkovosti není potřeba žádný exotický mechanismus. Stejný otisk by ovšem měla i syntaxe přirozeného jazyka. Test proto nerozlišuje "generování z bigramů" od "jazyka" — jen zužuje prostor mechanismů na ty, které jsou v podstatě bigramové uvnitř řádku. Rozlišující testy navrženy v dílčí zprávě §8 (lag-2 MI s baseline, hapaxové bigramy, Herbal A vs. B, held-out po blocích u Cgm).

## 7. Co to znamená pro operátorovou hypotézu — shrnutí po částech

1. **Operátorová hypotéza v testované podobě je na historických datech nepodpořena** — na pěti rukopisech (Cgm 38 + 4 nové): vazba po rozepsání nezmizí nikde a zkrácené koncovky nejsou prediktivnější než plné nikde. To hypotézu pro Voynicha nevyvrací, ale ukazuje, že samotná existence silné vazby ve Voynichovi by operátory nedokazovala.
2. **Voynichská vazba je reálně silnější a stabilnější než historická — ale ne několikanásobně v absolutní MI a ne proti receptářům.** Vůči náhodě ~2,6× v přebytku proti Cgm, ~2,3× v poměru k baseline proti F120; v absolutní MI na úrovni F120. Žánr kontrolní skupiny rozhoduje o tom, jak "výjimečný" Voynich vypadá.
3. **Přenositelnost pravidla není výsadou Voynicha, ale vlastností receptářů.** Hypotéza k dalšímu testování (ne zjištění): přenositelnost může nést formulovost receptů — opakující se sekvence úkonů se stejnými přechody na mnoha foliích. Pokud je to tak, je voynichská přenositelnost slučitelná i s tím, že Voynich je (nebo obsahuje) formulový/repetitivní text.
4. **Řádek je jednotka vazby; odstavec nikoli.** Skokový pokles na hranici při plné síle až do posledního páru zužuje rodinu vysvětlení na mechanismy operující uvnitř řádku s resetem na jeho konci.
5. **Žádná testovaná alternativa rozdíl Voynich vs. Cgm nevysvětluje celý** — ale slovní bigram s resetem na řádku ho reprodukuje celý. Otázka "proč je ve Voynichovi vazba tak silná" zůstává otevřená; odkaz na Cgm 38 ji nezodpovídá a odkaz na receptáře ji zodpovídá jen zčásti.

## 8. Omezení (upřímně, souhrnně)

- **Jeden jazyk** (němčina) ve všech pěti historických korpusech; latinská kontrola chybí. Žádný z nových korpusů není herbář v užším smyslu.
- **Cgm 38 je jen vzorek 009ra–013ra** (5 folií, 17 sloupců, 693 řádků), prolog a začátek knihy I, próza. Blokový bootstrap se 17 sloupcovými jednotkami je hrubý a vychýlený.
- **F120 má blokovou jednotku a nespolehlivé folio-popisky** (§2); F292ms je hypotéza ("/" = konec řádku), ne fakt ověřený na snímcích; F008/F019 jednotka neověřena proti snímkům.
- **MI závisí na počtu kategorií a na N** — absolutní MI bez udání N se nesmí interpretovat; přebytek E je vůči N robustnější, poměr R je citlivý na N.
- **Blokový bootstrap MI a ΔLL je vychýlený** (duplikace folií); percentilové a basic intervaly se rozcházejí u K4 — verdikt je tam závislý na volbě intervalu.
- **Formule** definovány jen jako bigramy s frekvencí ≥ 20 (v úseku 5 až ≥ 3) a trigramy ≥ 3; delší ustálené obraty filtr nechytá — zvlášť důležité pro interpretaci receptové formulovosti.
- **Diplomatický přepis je kódování značek v Unicode, ne inkoust**; pro Voynicha je EVA totéž — interpretace znaků, ne inkoustu.
- **Currier A/B** je pracovní dělení z literatury, ne fakt z rukopisu; doporučeno primární dělení podle IVTFF `$L`.
- **Voynich nemá POS anotaci** — syntax obecně zůstává otevřená; test A testoval jen frekventované gramatické kolokace.
- **Simulace jsou modely, ne důkaz mechanismu** — G1lr ukazuje dostačitelnost, ne vznik textu.

## 9. Soubory

- Souhrnná zpráva: `~/workspace/voynich/srovnani-rozsirene.md` (tento soubor)
- Dílčí zprávy: `rozsireni-historicke.md`, `zpresneni-statistiky.md`, `hranice-radku.md`, `kontrola-dat.md`, `alternativni-vysvetleni.md`
- Skripty: `test_rozsireni_historicke.py`, `test_zpresneni_statistiky.py`, `test_hranice_radku.py`, `test_kontrola_dat.py`, `test_alternativni_vysvetleni.py`
- Výsledky (JSON): `rozsireni_historicke.json`, `zpresneni_statistiky.json`, `hranice_radku.json`, `kontrola_dat.json`, `alternativni_vysvetleni.json`
- Data: `~/workspace/voynich/data/ZL3b-n.txt`, `IT2a-n.txt`; `~/workspace/voynich/data-historicke/` (F001, F120, F008, F019, F292, F002 dipl+anno PDF i TXT)
- Východisko: `test-zkratky-historicke.md`, `srovnani-voynich-cgm38.md`, `test-karel-rl.md`, `test-dy-qo.md`; rešerše `~/workspace/research_notes/medieval-medical-manuscripts-abbreviatio-20261210-0838/report.md`

## 10. Doporučené další kroky

1. Kontrolní skupinu stavět podle žánru (receptáře proti receptářům); primárně poměr k baseline a held-out ΔLL, absolutní MI jen jako doplněk s udáním N.
2. Získat latinskou kontrolu — buď ručním přepisem ukázky ze snímků (Pal. lat. 1317, Egerton 2020/747) zarovnaným s tištěnou edicí, nebo přes ReM (1050–1350) a F137 Hartlieb.
3. Získat bloky Cgm 38 (101va, 204rb) a vyjasnit metadata ReF ("ca. 17 100 WF").
4. Otestovat hypotézu receptové formulovosti: delší obraty než bigramy, hapaxové bigramy, held-out po blocích u Cgm.
5. Rozlišit G1lr od jazyka: lag-2 MI s baseline, Herbal A vs. B, srovnání stejné sekce napříč Currier A/B.
6. Nové testy používat dělení Currier A/B podle IVTFF `$L` podle stránky; rozsah Cgm 38 uvádět jako "009ra–013ra, 5 folií, 17 sloupců, 693 řádků".
