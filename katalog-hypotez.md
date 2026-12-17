# Katalog publikovaných hypotéz rozluštění Voynichova rukopisu

**Živý dokument — průběžně aktualizovaný katalog, ne jednorázový seznam.**
**Založeno:** 10. 12. 2026
**Poslední aktualizace:** 17. 12. 2026
**Projekt:** Voynichův rukopis (Beinecke MS 408) — rozluštění
**Zpracoval:** Atlas, pro Stanislava

## Jak katalog číst

### Výchozí fakta (doloženo — ne hypotéza)

- **Předmět:** Beinecke MS 408, Yale University. Ilustrovaný kodex, asi 240 stran, 102 folií.
- **Datace pergamenu:** radiokarbon 1404–1438 (University of Arizona, 2009). Datuje kůži, ne inkoust.
- **Stav:** žádné obecně přijaté rozluštění neexistuje. To je konsensus shrnutý v Bowern & Lindemann (2021).
- **EVA** (Extensible Voynich Alphabet, Landini & Zandbergen, konec 90. let 20. stol.; aktuální přepis ZL 3b, 13. 5. 2025) je **transkripční konvence, ne rozluštění**. Písmena `f, k, t, p` pro šibeniční znaky a digraf `ch` jsou konvence transkriptorů.
- **Písmo:** 21–22 běžných znaků plus zhruba tolik vzácných forem (Bowern & Lindemann 2021, §2.2); Davis (2020) uvádí základní sadu kolem 30 znaků. Přesný počet závisí na tom, zda se ligatury/varianty počítají jako jeden znak, nebo dva.
- **Slova:** tři pole — prefixy (`qo, oo, yy, ch, sh, d`), kořeny (`p, t, k, f, e, ee, o, a`), suffixy (`-y, -dy, -l, -r, -m, -iin, -in`); průměrná délka slova ~5,5 znaku; podmíněná entropie h2 2,17 (Currier A) / 2,01 (Currier B) — nižší než u kteréhokoli ze 250 jazyků ve srovnání Bowern & Lindemann (2021, obr. 4).

### Co katalog nepředpokládá

- **Nepředpokládá konkrétní jazyk.** Jazyk je u každé hypotézy tvrzením autora, ne výchozím předpokladem katalogu.
- **Nepředpokládá více písařů.** Davis (2020) navrhla pět písařských rukou na základě digitální paleografie. Tento závěr je **sporný**: Timm & Schinner (2023, „Discussion of Voynich Paleography") a Timm (2026, „One Hand, Five Labels", Zenodo) argumentují, že diagnostické varianty se vyskytují téměř na každé stránce a že jde o jednu ruku / plynulou variabilitu. V katalogu se proto „pět písařů" nikdy neuvádí jako fakt, pouze jako „navrženo (Davis 2020), sporné (Timm & Schinner 2023; Timm 2026)".
- **Nepředpokládá, že mezery mezi „slovy" jsou spolehlivé.** Dělení na tokeny je pracovní konvence přepisů.

### Značení v kartách

- **Doložené faktum** — ověřeno z recenzovaného zdroje, katalogu knihovny nebo vlastního výpočtu z přepisů; uvedena citace nebo soubor.
- **Hypotéza** — tvrzení autora, které je testovatelné, ale dosud neprokázané.
- **Spekulace** — tvrzení bez testovatelného postupu, bez publikovaného klíče nebo bez nezávislé replikace.
- **Nezjištěno** — údaj se v přečtených zdrojích nepodařilo dohledat; není nahrazen odhadem.

### Stavy ověření (používané v katalogu)

| Stav | Význam |
|---|---|
| **Neověřeno** | Hypotéza existuje, ale nebyla nezávisle testována (námi ani cizími). |
| **Částečně podpořeno** | Některé předpovědi se potvrdily, jiné ne; celek není prokázán. |
| **Nereprodukováno** | Publikovaný, testovatelný postup nedal publikované výsledky (uveden přesný rozsah, např. „core klíč, ne plný pipeline"). |
| **Vyvráceno** | Nezávislý test nebo odborná kritika ukázaly, že klíčový důkaz je chybný (uveden rozsah a zdroj vyvrácení). |
| **Odmítnuto odbornou kritikou** | Recenzovaná / odborná literatura hypotézu odmítla, ale my sami jsme ji na datech netestovali. |
| **Právě se testuje** | Test probíhá; výsledky zatím nejsou. |

---

## Přehledová tabulka

| # | Hypotéza | Autor, datum | Princip | Reprodukovatelnost | Nezávislý test (náš / cizí) | Stav |
|---|---|---|---|---|---|---|
| 01 | Benátská italština | Marland, březen 2026 | Třívrstvá homofonní substituce Onset–Root–Suffix; středověká benátská italština | Částečná — core klíč §3.1–3.3 ano; plný pipeline se split pravidly ne (pravidla nejsou v papíru úplně vypsána) | Náš: 5 kotev — crib, pokrytí, zvěrokruh, měsíce, věty (viz karta) | **Nereprodukováno — core klíč; plný pipeline netestován** |
| 02 | Elu-sinhálština | Basra, květen 2026 | Sinhálština (elu), farmaceutický text | Ne — dekodér V17 nedostupný (repo 404), testována jen dodaná DB/slovník | Testováno 10. 12. 2026, viz test-basra.md | **Nepotvrzeno na dodaných artefaktech; plný pipeline V7 netestovatelný** |
| 03 | Zkrácená latina | Gibbs, 2017 | Středověké latinské zkratky (Cappelli); příručka ženského zdraví | Nízká — publikovány jen dvě řádky | Cizí: Davis, Bowern — latina negramatická, značky neodpovídají Cappellimu | **Odmítnuto odbornou kritikou** |
| 04 | Mikroskopická řečtina | Newbold, 1921 (kniha 1928) | Mikroskopické řecké těsnopisné znaky uvnitř znaků; autor Roger Bacon | Ne — postup vedl k libovolným čtením | Cizí: Manly (1931) — „znaky" jsou praskliny inkoustu | **Vyvráceno (Manly 1931)** |
| 05 | Hebrejština (anagramy) | Reddy & Knight 2011; Hauer & Kondrak 2016 | Monoalfabetická substituce + anagramování uvnitř slov; hebrejština | Ano, metoda publikována (TACL 4:75–86); úplný klíč EVA→hebrejština v článku vypsán není | Náš: test 12. 12. 2026 (viz karta) — vzory rozkladu: hebrejština není nejbližší (0,121 vs. aramejština 0,067); 9-znakový podsoubor Hypothesis A: obohacení 0,20× | **Nepotvrzeno (náš test 12. 12. 2026)** |
| 06 | Proto-mandžuština | Banasik, 2003 | Proto-mandžuština | Nezjištěno — žádný recenzovaný klíč v přečtených zdrojích | Nezjištěno | **Neověřeno** |
| 07 | Arabština | Crowe, 2022 | Arabština; slovník 600 slov; text o katarech | V principu ano — tabulka ekvivalencí + slovník publikovány | Cizí: nezávislá replikace arabisty nezjištěna | **Neověřeno** |
| 08 | Chorvatská glagolice | Zuger, 2026 | Glagolické farmaceutické těsnopisné písmo; šibeniční znaky jako zkratky shluků | Ano, text je veřejný (GitHub PDF), ale bez recenzního řízení | Cizí: nezávislá replikace nezjištěna | **Neověřeno** |
| 09 | Khojki — srovnání tvarů znaků | Zelinka et al., 2020; 2023 | Obrazová podobnost znaků s indickými dialekty; **není jazyková hypotéza** | Ano, metoda publikována | Cizí: O'Donovan (2023) — anachronismus (Khojki až c. 1737) | **Jako původ neobstojí (chronologie); není to tvrzení o jazyce** |
| 10 | Mechanické kopírování (nulová hypotéza) | Timm 2014; Timm & Schinner 2019/2020 | Slova vznikají kopírováním blízkých slov s malou změnou; text nemusí mít význam | Částečná — publikovaný generátor nebyl v našem testu použit; použit vlastní naivní generátor | Náš: copy-rate 40,8 % vs. 28,7 % zamícháno, vs. 90,0 % naivní kopie | **Částečně podpořeno jako mechanismus; čistá forma oslabena, ne vyvrácena** |
| 11 | Zkratky / operátory (naše vlastní) | Náš experiment, 9. 12. 2026 | „Slova" jsou kombinace opakovaně použitelných jednotek — zkratek, operátorů, gramatických znaků; žádný jazyk nepředpokládán | Ano — skripty a data v `~/workspace/voynich/` | Náš: MI 3,35×, efekt začátku odstavce 29× u `p`; řídkost kombinací nepotvrzena | **Částečně podpořeno, ne prokázáno** |
| 12 | Proto-románština | Cheshire, 2019 | Zaniklý proto-románský jazyk; dominikánky pro Marii Kastilskou | Nezjištěno | Cizí: článek stažen (retracted) po odborné kritice | **Odmítnuto — retrakce** |
| 13 | Naibbe šifra (mechanismus, ne rozluštění) | Greshko, 2025 | Verbózní homofonní substituce; latina/italština → text podobný voynichštině (karty/kostky) | Ano — šifra publikována v *Cryptologia* | Cizí: autor sám — neúplné, netvrdí rozluštění | **Důkaz možnosti, ne rozluštění** |
| 14 | Aramejština (OPT9, dvou-proudový model) | Gaona-Santamaría, duben 2026 | Dvou-proudová tokenizace EVA; SEM proud → 9 aramejských souhlásek (OPT9), čtení RTL; severozápadně-semitský substrát | Ano — klíč OPT9 publikován přesně (Zenodo v1.3) | Náš: test 12. 12. 2026 (viz karta) — obohacení 3,09×, ale arabská kontrola 2,76×; specifičnost selhává | **Nepotvrzeno (náš test 12. 12. 2026)** |
| 15 | Glossolalia / SN 1006 | O'Neil, prosinec 2026 | Frekvenční monoalfabetická substituce EVA → středověká latina + gematrie; obsah datován k SN 1006; rukopis prý padělek 20. století | Ano — tabulka z Přílohy A (Zenodo 21711172) + tabulky slovo od slova pro quire 20 (Zenodo 25056514) | Náš: test 17. 12. 2026, viz test-oneil.md — verdikt Nerozhodnuto | **Neověřeno — test proveden 17. 12. 2026, verdikt Nerozhodnuto** |
| 16 | Deterministický abjad model | Stevens, prosinec 2026 (?) | Deterministický abjad model; rozdělení Currier A/B (podrobnosti nezjištěny) | Nezjištěno — zdrojový preprint nenalezen | Žádný — test neproveden (zdroj nenalezen) | **Neověřeno — zdroj nenalezen, test neproveden** |
| 17 | Hypotéza ohně (e/ee/eee) | Ancient Oracles (blog), 16. 12. 2026 | Počet „e" po „ch" značí sílu ohně: e = nízký, ee = střední, eee = vysoký oheň (odkaz na Rosettiho 1555) | Ne — blog bez klíče ani dat; kritéria testu napsána 17. 12. 2026 | Přepočet čísel z blogu 17. 12. 2026: poměr ~5,8× sedí, absolutní čísla se nereprodukují (ZL3b 4 316/738/24, IT2a 4 262/733/22 vs. blog 3 669/621/21) — jen kontrola čísel, ne test hypotézy | **Neověřeno — kritéria napsána, test neproveden** |
| 18 | Padělek (na starém pergamenu) | Stanislav, 17. 12. 2026 (podnět: Zelenohorský rukopis); O'Neilova verze 20. století v kartě 15 | Rukopis je padělek napsaný na starém pergamenu; tři varianty: 20. století, dobový 15.–16. století, pravý rukopis s později připsanými částmi | Ne — kritéria testu napsána 17. 12. 2026 | Žádný — test neproveden | **Neověřeno — kritéria napsána, test neproveden** |
| 19 | Kummervoldův model (11 tříd, přepisování slov, reset na hranicích řádků) | Kummervold, 10. 12. 2026 | 11 funkčních tříd znaků se sdíleným 2D přechodovým grafem (retence 91,9 %, topologie 98,3 %); písaři přepisují slova kvůli rozvržení stránky (38,5× vs. 0,97× latina); reset paměti na hranicích slov na každém konci řádku ve všech pěti rukou | Částečná — abstrakt ano; plný text PDF se nepodařilo přímo přečíst; úplný seznam 11 tříd, seznam folií autorova splitu ani kód nejsou veřejně dostupné | Náš: nezávislý test 17. 12. 2026 (kritéria před výpočtem) — T1, T2 i T3 NEROZHODNUTO; latinská kontrola NEDOSTUPNÁ | **Neověřeno — test proveden 17. 12. 2026, verdikty Nerozhodnuto (T1–T3), latinská kontrola nedostupná** |

> Poznámka k tabulce: „Nezávislý test" znamená test, který nepoužil data ani slovník použité při vzniku hypotézy. U Marlanda je to např. nezávislý italský slovník a předem daná jména zvěrokruhu; u Gibbsa odborná kritika, která porovnala jeho značky s Cappellim.

---

## Karty hypotéz

### 01 — Marland: benátská italština (2026)

- **Autor:** Tim Marland, nezávislý badatel.
- **Datum:** březen 2026 (working paper).
- **Zdroj:** *A Three-Layer Homophonic Cipher Encoding Medieval Italian in the Voynich Manuscript*, https://www.voynichresearch.com/research-paper.html — **ne recenzovaný článek**. Další stránky autora: https://www.voynichresearch.com/findings.html, https://www.voynichresearch.com/honest-audit.html.
- **Princip (hypotéza):** Rukopis je středověká benátská italština, farmaceutický/lékařský text, zašifrovaná třívrstvou homofonní substitucí Onset–Root–Suffix. 173 potvrzených slov, 214 slovníkových záznamů, 23 mapování na úrovni znaků, 7 pozičních pravidel, 13 split pravidel.
- **Tvrzení papíru (hypotéza, ne fakt):** 93,7 % pokrytí korpusu slovníkem; 85,7 % na slepém testu (f34r 87,4 %, f99r 88,0 %, f78r 86,5 %, f68r3 91,1 %, f72r1 75,5 %, f101r 75,1 %); 12,3× typů a 20,5× tokenů nad náhodným klíčem, p < 0,001; 85,3 % slov končících samohláskou po dekódování; crib `alaiiin` → *leone*; 51 321 tokenů; *pele* 3 856×.
- **Reprodukovatelnost:** **Částečná.** Publikovaný základní klíč §3.1–3.3 je testovatelný a byl testován. Plný pipeline se 13 split pravidly a „generalised compound splitter (232 two-way splits)" **není z papíru reprodukovatelný** — pravidla jsou jen jmenována, úplný seznam a kód chybí.
- **Naše nezávislé testy (doloženo, 9.–10. 12. 2026):**
  - **T1 Crib:** `alaiiin → oeonne`, ne *leone*; `alaiiin` je 1× v ZL3b, na f72r3 (Cancer), ne na Leo foliu f72v. `dyaiin → leone` funguje, ale je to jiné EVA slovo na jediném tokenu (f105r.11, Recepty). Zpráva: `~/workspace/voynich/test-marland.md`.
  - **T2 Pokrytí:** core klíč 31,3 % všech tokenů (ZL3b) místo 93,7 %; na held-out foliích 21,9–45,1 % místo 75,5–91,1 %. Náhodný klíč (100 pokusů): průměr 14,4 %, max 28,2 %; poměr 2,17× místo 12,3×. Tokeny 38 817 místo 51 321 (+32 %). `pele/pelle` 1 552× místo 3 856×. Vowel-final 90,4 % — projde číselně, ale je cirkulární (mapování byla navržena tak, aby koncovky dávala samohlásky). Zpráva: `~/workspace/voynich/test-marland.md`, skript `test_marland.py`.
  - **T3 Zvěrokruh:** 0/12 diagramů obsahuje své očekávané jméno; 0/347 @Lz štítků; 0/1 297 tokenů (ZL3b). IT2a: 1/363, ale `oeaiin → leone` na f72r3 (Cancer), ne Leo. Náhodná kontrola ~0. Zpráva: `~/workspace/voynich/test-zodiac.md`.
  - **T4 Latinské měsíce:** dekódovaný italský měsíc 0× na všech třech diagramech i v celém korpusu. **Výhrada:** náhodná kontrola také 0 — core dekodér nikdy nevydá `i` ani `z`, takže 11/12 italských měsíců je pro něj v principu nedosažitelných. Samotná 0 tedy není vyvrácení, je to strukturální mezera klíče. Zpráva: `~/workspace/voynich/test-latina.md`.
  - **T5 Věty:** nezávislý italský slovník (60 404 slov) 10,7 % pokrytí vs. 72,1 % skutečná italština (Wikipedia, pozitivní kontrola); funkční slova 4,9 % vs. 26,9 %; větně podobné řádky 0 % na f34r a f101r vs. 83,7 %; náhodný klíč k nerozeznání (f34r 14,0 % vs. reálných 13,4 %). Zpráva: `~/workspace/voynich/test-vety.md`.
  - Vše shrnuto v protokolu `~/workspace/voynich/protokol-marland.md` (MAR-2026-12).
- **Cizí nezávislé testy:** Nezjištěno — v přečtených zdrojích žádný nezávislý test Marlandova klíče (ani potvrzení, ani vyvrácení) nebyl nalezen.
- **Aktuální stav: NEREPRODUKOVÁNO — základní klíč §3.1–3.3.** Plný pipeline se split pravidly **netestován** (není reprodukovatelný z papíru). Tento stav se netýká italštiny jako takové, pouze tohoto konkrétního klíče.
- **Co by stav změnilo:** Zveřejněný úplný dekódovací kód a úplný seznam split pravidel, aplikovaný beze změny na held-out folia, s výsledkem: (a) `alaiiin → leone` a ostatní jména zvěrokruhu na správných foliích, (b) pokrytí nezávislým italským slovníkem řádově nad náhodou, (c) funkční slova a větná struktura na úrovni skutečné italštiny.
- **Chybí / nezjištěno:** úplný seznam split pravidel; dekódovací kód autora; vysvětlení rozdílu 51 321 vs. 38 817 tokenů.

### 02 — Basra: elu-sinhálština (2026)

- **Autor:** Kameldip Singh Basra, nezávislý badatel.
- **Datum:** v3 10. 2. 2026; V7 15. 5. 2026.
- **Zdroj:** *The Voynich Manuscript Deciphered: A Phonetic Transcription of Spoken Elu-Sinhala*, Zenodo v3, DOI `10.5281/zenodo.18599068`; V7 *A Candidate Decipherment… Elu-Sinhala Pharmaceutical Register*, Zenodo, DOI `10.5281/zenodo.20198001`. Nerecenzováno, AI-asistováno (Claude).
- **Princip (hypotéza):** Rukopis je srílanské farmaceutické kompendium v mluvené elu-sinhálštině, zapsané bespoke abugidou (27 znaků EVA → 14 fonémů, 39 pozičních pravidel, dekodér V17).
- **Tvrzení autora (hypotéza, ne fakt):** ~90% jistota, zároveň přiznává, že neproběhlo odborné sinhálské filologické posouzení. Tvrzeno: 99,4 % shoda se slovníkem, 100 % pokrytí, nakšatry 57/57.
- **Reprodukovatelnost:** **Ne — plný pipeline V7 netestovatelný.** Papír V7 neobsahuje úplnou mapovací tabulku; dekodér V17 má být v GitHub repozitáři `github.com/kamb-code/Voynich`, který vrací 404 (ověřeno 10. 12. 2026); dodaný release zip je verze V4, ne V7, a žádný dekodér neobsahuje. Testovatelná byla jen dodaná korpusová DB (36 633 tokenů) a TSV slovník.
- **Naše nezávislé testy:** Testováno 10. 12. 2026, zpráva `test-basra.md`. 99,4 % → přepočet 50,9 % tokenů (`in_dictionary=Y`); 100 % pokrytí → 673 prázdných významů; nakšatra `tusa`=Puṣya 36/57, ne 57/57; po frekvenčně stratifikované permutaci signál mizí (in_sinhala 71,9 % vs. stratifikovaný průměr 71,4 %); nezávislý lexikon Aya: 43,7 % vs. 42,5 % stratifikovaně; Spearman frekvencí ρ = 0,099, na úrovni náhody. EVA → forma je deterministická, ale forma → význam není funkce (1 023 forem s více významy).
- **Cizí nezávislé testy (doloženo):** Zintsov (Antique Parchments, říjen 2026): slovník má jen 1 413 různých glos (náš přepočet 1 336); přeložený text není koherentnější než náhodné přeskládání.
- **Aktuální stav: NEPOTVRZENO NA DODANÝCH ARTEFAKTECH; PLNÝ PIPELINE V7 NETESTOVATELNÝ.** Neznamená to, že rukopis není sinhálsky — znamená to, že tento důkaz neobstojí při pokusu o vyvrácení.
- **Co by stav změnilo:** znovu zveřejněný spustitelný dekodér V17, held-out test, frekvenční shoda se skutečnou sinhálštinou (funkční slova nahoře, Spearman výrazně nad stratifikovanou kontrolou), odborné sinhálské posouzení, nakšatry potvrzené většinou tokenů.
- **Chybí / nezjištěno:** dekodér V17; úplná mapovací tabulka; nezávislé sinhálské posouzení.

### 03 — Gibbs: zkrácená latina (2017)

- **Autor:** Nicholas Gibbs.
- **Datum:** 8. září 2017.
- **Zdroj:** „Voynich manuscript: the solution", *Times Literary Supplement*, 8. 9. 2017. (Ne recenzovaný článek; novinový článek.)
- **Princip (hypotéza):** Znaky jsou středověké latinské zkratky (Cappelli); text je příručka ženského zdraví v latine.
- **Reprodukovatelnost:** **Nízká.** Publikoval jen dvě řádky dekódovaného textu (Bowern & Lindemann 2021). Úplný klíč ani systematický přepis nebyl publikován.
- **Naše nezávislé testy:** Nebyl námi testován na datech.
- **Cizí nezávislé testy (doloženo):**
  - Davis (cit. 2017, *Smithsonian Magazine*): dekódování „doesn't result in Latin that makes sense" — nevzniká latina, která by dávala smysl.
  - Bowern & Lindemann (2021): Gibbs „does not use abbreviations in the way that medieval Latin writers abbreviate", latina je negramatická, čtení se negeneralizuje za rostliny.
  - Srovnání s Cappellim (`~/workspace/research_notes/voynich-cappelli-abbreviations-20261209-1852/report.md`): uváděné značky neodpovídají Cappelliho formám; expanze `o = de` a `ris = radicis` v Cappellim nejsou; metoda — sbírat značky z libovolného století/regionu — je metodicky chybná (Cappelli sám kompiluje značky napříč staletími; žádný písař je nepoužíval všechny).
  - Negativní kontrola (Bowern §2.3.2, doloženo): zkrácená latina má *vyšší* podmíněnou entropii než prostá latina (h2 3,4 vs. 3,2), zatímco voynichština má 2,17/2,01 — běžné zkracování tedy nízkou předvídatelnost voynichštiny nevysvětluje.
- **Aktuální stav: ODMÍTNUTO ODBORNOU KRITIKOU.** Nejedná se o náš vlastní test na datech, ale o shodné odmítnutí ve dvou nezávislých odborných zdrojích.
- **Co by stav změnilo:** Zmrazená tabulka expanzí (jeden znak → jedna Cappelliho expanze, s pozičním pravidlem předem), aplikovaná beze změny na folia, která nebyla použita při jejím vzniku, a produkující gramatickou latinu.
- **Chybí / nezjištěno:** úplný klíč; přepis více než dvou řádků.

### 04 — Newbold: mikroskopická řečtina (1921)

- **Autor:** William Romaine Newbold (kniha 1928, s R. S. Kentem).
- **Datum:** 1921 (článek); 1928 (kniha *The Cipher of Roger Bacon*).
- **Zdroj:** Newbold (1921/1928), citováno přes Bowern & Lindemann (2021) a D'Imperio (1978). Přesná primární citace v přečtených zdrojích nezjištěna — doplnit.
- **Princip (hypotéza):** Každý viditelný znak je složen z drobných tahů, viditelných jen pod zvětšením, tvořících starořecký těsnopis. Autorem má být Roger Bacon; text má obsahovat mikroskopická a teleskopická pozorování staletí před vynálezem mikroskopu/teleskopu.
- **Reprodukovatelnost:** Ne — postup (volné anagramování drobných tahů) vedl k libovolným čtením; Manly dokázal stejnou metodou vyrobit protichůdná čtení.
- **Naše nezávislé testy:** Nebyl námi testován (neexistuje testovatelný klíč).
- **Cizí nezávislé testy (doloženo):** John Manly (1931) — „mikroskopické tahy" jsou praskliny v zasychajícím inkoustu; anagramování je tak volné, že jím lze vyrobit téměř libovolné čtení.
- **Aktuální stav: VYVRÁCENO (Manly 1931).** Jediná hypotéza v katalogu s takto jednoznačným vyvrácením klíčového důkazu.
- **Co by stav změnilo:** Nic reálného — fyzický důkaz (tahy) byl vysvětlen jako praskliny inkoustu. Nové čtení by muselo přijít s jiným, nezávisle ověřitelným důkazem.
- **Chybí / nezjištěno:** přesná primární citace Newboldova článku 1921.

### 05 — Hebrejština: anagramy (Reddy & Knight 2011; Hauer & Kondrak 2016)

- **Autoři:** Siva Reddy & Kevin Knight (2011); Bradley Hauer & Grzegorz Kondrak (2016). Variantu hebrejštiny bez recenzovaného rozluštění oznámil Rainer Hannig (2020).
- **Datum:** 2011; 2016.
- **Zdroj:** Reddy & Knight (2011), „What we know about the Voynich manuscript", ACL-HLT Workshop, s. 78–86. Hauer & Kondrak (2016), „Decoding anagrammed texts written in an unknown language and script", *Transactions of the ACL* 4:75–86, https://aclanthology.org/anthology-files/anthology-files/anthology-files/pdf/Q/Q16/Q16-1006.pdf
- **Princip (hypotéza):** Monoalfabetická substituce + anagramování uvnitř slov. Reddy & Knight: voynichština vykazuje více vlastností abdžadu (souhláskového písma) než abecedy, což ukazuje na semitský jazyk. Hauer & Kondrak: porovnání vzorců opakování znaků napříč 380 jazyky — hebrejština je nejbližší shoda; prvních 10 stran rozluštěno jako anagramovaná hebrejština.
- **Reprodukovatelnost:** Ano, metoda je publikována (Hauer & Kondrak 2016).
- **Naše nezávislé testy (doloženo, 12. 12. 2026):** Zpráva `~/workspace/voynich/test-hebrejstina.md`,
  kritéria `test-hebrejstina-kriteria.md`, skript `test_hebrejstina.py`, výsledky `hebrejstina.json`.
  - Vzory rozkladu (Hauer §3.2, naše texty místo UDHR): hebrejština **není** nejbližší
    (Bhattacharyya 0,121 ZL3b / 0,129 IT2a; nejbližší aramejština 0,067 / 0,073);
    Hauerovo 0,020 se nereprodukuje.
  - S 9-znakovým podsouborem Hypothesis A (Gaona tab. 2): obohacení hebrejského
    lexikonu jen **0,20×** v obou přepisech (úplná 19-znaková mapa není publikována).
  - Alfagram: poměr očekávaná/minimální 3,40 / 3,25 (kontroly 1,31–1,98), ale
    minimální vzdálenost 1,65 není pod polovinou hebrejské (2,01); Hauerovo
    0,996 se na EVA nereprodukuje.
  - Sukhotin: znak `o` v 56,5 % slov — mezi abdžadovými kontrolami (~39–46 %)
    a italštinou (72,5 %); „téměř každé slovo" se nepotvrzuje.
- **Cizí nezávislé testy (doloženo):**
  - Autoři sami (Hauer & Kondrak 2016): nevznikly žádné gramaticky správné ani sémanticky konzistentní hebrejské věty.
  - Bowern & Lindemann (2021): téměř každé voynichské slovo obsahuje Sukhotinovu „samohlásku", na rozdíl od pravých abdžadů; HMM třídy odpovídají pozici na konci slova, ne souhlásce/samohlásce.
  - Hannig (2020): po třech letech práce oznámil hebrejštinu; žádné recenzované rozluštění nebylo nalezeno — **neověřeno**.
- **Aktuální stav: NEPOTVRZENO (náš test 12. 12. 2026).** Nejbližší shoda ve vzorcích (380 jazyků) je zajímavý statistický výsledek, ale bez vět není rozluštěním — a na našich datech není hebrejština ve vzorech rozkladu ani nejbližší.
- **Co by stav změnilo:** Gramaticky správné hebrejské věty na held-out foliích, dekódované týmž klíčem bez dodatečného ladění, posouzené nezávislým hebraistou.
- **Chybí / nezjištěno:** jakákoli publikovaná gramatická věta; Hannigovo rozluštění (pokud existuje, nebylo nalezeno); úplný klíč Hauera & Kondraka.

### 06 — Banasik: proto-mandžuština (2003)

- **Autor:** Zbigniew Banasik.
- **Datum:** 2003.
- **Zdroj:** Uvedeno pouze v přehledu Cipher Mysteries („Voynich Theories", https://ciphermysteries.com/the-voynich-manuscript/voynich-theories) a ve Wikipedii (seznam spekulovaných jazyků). **Žádný recenzovaný článek ani publikovaný klíč nebyl v přečtených zdrojích nalezen.**
- **Princip (hypotéza):** Jazykem je proto-mandžuština. (Podrobnosti principu — šifra, mapování znaků — v přečtených zdrojích nezjištěny.)
- **Reprodukovatelnost:** Nezjištěno — není co testovat, dokud není k dispozici klíč.
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO.** V katalogu je evidována proto, že se objevuje v přehledech literatury, ne proto, že by měla publikovaný důkaz.
- **Co by stav změnilo:** Publikovaný klíč + čtení held-out folií.
- **Chybí / nezjištěno:** téměř vše — primární zdroj, klíč, princip, jakákoli citace kromě přehledových seznamů. (Srov. Guyova čínská/vietnamská typologická úvaha o délce slov — ta je pouze typologická, bez mapování znaků; viz rešeršní zpráva §2.12.)

### 07 — Crowe: arabština (2022)

- **Autor:** Fletcher Crowe.
- **Datum:** 2022.
- **Zdroj:** „The Voynich Manuscript: Decoded", *Journal of Historical Archaeology & Anthropological Sciences* 7(3):94–131, DOI 10.15406/jhaas.2022.07.00262. (Časopis není běžným voynichským / medievistickým fórem.)
- **Princip (hypotéza):** Znaky kódují arabštinu; tabulka ekvivalencí a slovník 600 slov (arabština–voynichština–angličtina); překlady stránek s květinami/hvězdami/kořením/ženami; text má být výhradně o katarech, patron Alfons V. Aragonský/Neapolský.
- **Reprodukovatelnost:** V principu ano — tabulka ekvivalencí a slovník jsou publikovány. (V přečtených zdrojích nebyla tabulka sama přepsána ani otestována.)
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy:** Nezjištěno — žádná nezávislá replikace arabistou nebyla v přečtených zdrojích nalezena. Protiargumenty ze rešeršní zprávy: arabské písmo je kurzivní/spojité a zprava doleva, voynichština je zleva doprava, nespojitá, s mezerami; teze zaměňuje jazyk, písmo a obsah; únorový nárok na andaluskou arabštinu (2026) autor sám stáhl pro chybějící kalibrované nulové modely.
- **Aktuální stav: NEOVĚŘENO.**
- **Co by stav změnilo:** Nezávislé otestování publikované tabulky na held-out foliích arabistou, s náhodnou kontrolou.
- **Chybí / nezjištěno:** nezávislá replikace; ověření, zda slovník 600 slov vznikl z dat, která by pak testoval (cirkularita).

### 08 — Zuger: chorvatská glagolice (2026)

- **Autor:** Christopher A. Zuger.
- **Datum:** únor 2026, verze 2.0.
- **Zdroj:** *The Voynich Manuscript Decoded: A Croatian Glagolitic Pharmaceutical Shorthand* (self-published, GitHub PDF), https://github.com/denoflore/ZFD/raw/refs/heads/main/papers/ZFD_COMPLETE_PAPER.pdf — **ne recenzováno, ne replikováno**.
- **Princip (hypotéza):** Hranatá glagolická kurzíva (*uglata glagoljica*) + třívrstvé poziční těsnopisné písmo (slovo-počáteční operátory, šibeniční znaky jako zkratky souhláskových shluků, koncové chorvatské suffixy).
- **Tvrzení autora (hypotéza, ne fakt):** 92,1 % morfologické pokrytí; 68,6 % ověření kmenů proti středověkému korpusu CATMuS.
- **Reprodukovatelnost:** Text je veřejně dostupný, takže postup je v principu testovatelný. Recenzní řízení ani nezávislá replikace ale neproběhly.
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy:** Nezjištěno. Protiargumenty ze rešeršní zprávy: Kircher (1639) popisoval glagolicí *samostatný tištěný list*, ne nutně rukopis sám; Bowern: podobnosti „ne více, než by se čekalo vzhledem ke společnému původu glagolice a latinky"; v publikované tabulce není glagolice mapována na voynichštinu znak po znaku.
- **Aktuální stav: NEOVĚŘENO.**
- **Co by stav změnilo:** Nezávislá replikace procent (92,1 % / 68,6 %) na held-out foliích jiným badatelem, s náhodnou kontrolou.
- **Chybí / nezjištěno:** recenzní posouzení; nezávislá replikace; tabulka mapování znak po znaku ověřená z jiného zdroje.

### 09 — Zelinka: Khojki — srovnání tvarů znaků (2020; 2023)

- **Autoři:** Ivan Zelinka, Melvin Lara, Leah C. Windsor, René Lozi (2023); Zelinka & Tran Trong Dao (2020).
- **Datum:** 2020 (pilot); 2023 (plná studie).
- **Zdroj:** Zelinka et al. (2023), „Softcomputing in identification of the origin of Voynich manuscript by comparison with ancient dialects", *Applied Soft Computing* 138:110217, DOI 10.1016/j.asoc.2023.110217. Zelinka & Dao (2020), *MENDEL* 26(1):15–22, DOI 10.13164/mendel.2020.1.015.
- **Princip: NENÍ to jazyková hypotéza.** Metoda: hluboké učení + klasické obrazové vzdálenosti mezi obrázky znaků; hledá se grafická podobnost voynichských znaků s jinými abecedami. Nejvyšší shoda: **Khojki** — obchodní písmo (Landa) Sindhu/Gudžarátu/Pandžábu, používané pro sindhštinu, pandžábštinu, gudžarátštinu, urdštinu, arabštinu a perštinu.
- **Reprodukovatelnost:** Ano, metoda je publikována (recenzovaný článek). Číselné skóry podobnosti a úplný žebříček v přečtených zdrojích **nebyly extrahovány** (plný text ScienceDirect) — v katalogu se proto žádný skór neuvádí.
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy (doloženo):** O'Donovan (2023, *Voynich Revisionist*): (1) **anachronismus** — Khojki je poprvé doloženo c. 1737 a od Landy se odlišilo až v 16. století, tedy ~300 let po pergamenu 1404–1438; (2) **písmo ≠ jazyk** — shoda tvarů, i kdyby byla reálná, identifikuje nanejvýš rodinu písma, ne jazyk.
- **Aktuální stav: JAKO PŮVOD NEOBSTOJÍ (chronologie). NENÍ TO TVRZENÍ O JAZYCE.** Jde o jedinou recenzovanou kvantitativní studii tvarů znaků, kterou rešerše našla — a její hlavní výsledek chronologicky selhává.
- **Co by stav změnilo:** Doložení Khojki (nebo příbuzného písma) před rokem 1438 s přenosovou cestou do severní Itálie; nebo nový žebříček s historickým filtrem datace.
- **Chybí / nezjištěno:** číselné skóry; úplný žebříček abeced; žádná recenzovaná studie, která by stejným způsobem srovnala latinku, řečtinu, hebrejštinu, arabštinu, glagolici, arménštinu, gruzínštinu a ethiopštinu s historickým filtrem — tato mezera je sama o sobě zjištěním rešerše.

### 10 — Timm & Schinner: mechanické kopírování (nulová hypotéza)

- **Autoři:** Torsten Timm (2014); Torsten Timm & Andreas Schinner (2019/2020; paleografie 2023).
- **Datum:** 2014; 2019/2020.
- **Zdroj:** Timm (2014), „How the Voynich Manuscript was created", arXiv:1407.6639. Timm & Schinner (2023), „Discussion of Voynich Paleography", http://www.kereti.de/pdf/Paleography.pdf
- **Princip (hypotéza — přesněji nulová hypotéza):** Slova vznikají kopírováním blízkých slov s malou změnou (self-citation / copy-and-modify). Text pak může reprodukovat mnoho statistik, aniž by nesl význam. Není to tvrzení o jazyce ani o šifře, ale o **mechanismu vzniku textu**.
- **Reprodukovatelnost:** Částečná. Publikovaný generátor existuje, ale v našem experimentu **nebyl použit jeho kód** — byl použit vlastní naivní generátor (90 % kopie, mutace 1 znaku), který slouží jen jako horní mez kopírování. To je v experimentu výslovně uvedeno.
- **Naše nezávislé testy (doloženo, 9. 12. 2026, `~/workspace/voynich/experiment-zkratky.md`):**
  - Copy-rate v okně 20: reálný text 40,8 % (lev ≤1) vs. zamíchaná kontrola 28,7 % — poměr 1,42×. IT2a replikace: 39,5 % vs. 27,4 %.
  - Naivní syntetický kopírovací korpus: 90,0 % — reálný text je tedy **mnohem méně kopírovací** než čistá kopie s těmito parametry.
  - Sousední lev 1: reálně 3,7 % vs. náhodné páry 1,6 % vs. syntetická kopie 6,0 %.
  - Křivka s lagem: podobnost klesá pomalu (lag 1: 4,7 % → lag 100: 3,4 % → lag 500: 2,0 %), ne prudce, jak by čisté kopírování předpovídalo.
  - V přehledu z 9. 12. 2026 je zmíněn i arXiv 2026 s kalibrovanými testy, podle nichž kopírovací proces předpovídá statistiky textu lépe než šifra s jedním klíčem — **přesná citace v přečtených zdrojích nezjištěna**, uvádím jen jako zmínku z přehledu.
- **Cizí nezávislé testy:** Timm & Schinner sami (generátor reprodukuje mnoho statistik); Rugg (2004, Cardanova mřížka, *Cryptologia* 28:31–46) — jiný generativní mechanismus, rovněž bez významu. Bowern & Lindemann (2021) odmítají závěr „gibberish", ale nevyvracejí generativní demonstrace.
- **Aktuální stav: ČÁSTEČNĚ PODPOŘENO JAKO MECHANISMUS; ČISTÁ FORMA OSLABENA, NE VYVRÁCENA.** Lokální podobnost nad zamíchanou kontrolou existuje, ale je slabá; čisté „každé slovo je kopie blízkého slova" reálný text nepodporuje.
- **Co by stav změnilo:** (a) Pro vyvrácení: publikovaný Timm–Schinner generátor s jeho vlastními parametry, který na held-out foliích **nepředpoví** pozorované statistiky (copy-rate, lag křivku, MI). (b) Pro potvrzení čisté kopie: generátor, který tyto statistiky předpoví **lépe** než jakýkoli jazykový model, včetně pozičního efektu začátku odstavce (ten kopírování nevysvětluje — viz karta 11).
- **Chybí / nezjištěno:** spuštění publikovaného Timm–Schinner kódu (ne našeho naivního generátoru) na stejných datech; přesná citace arXiv 2026 s kalibrovanými testy.

### 11 — Naše vlastní: zkratky / operátory (experiment, 2026)

- **Autoři:** Náš vlastní experiment (Atlas, pro Stanislava).
- **Datum:** 9. 12. 2026.
- **Zdroj:** `~/workspace/voynich/experiment-zkratky.md`; skripty `experiment_zkratky.py`, `experiment2.py`; výsledky `exp_ZL3b.json`, `exp_IT2a.json`. Data: ZL3b-n.txt a IT2a-n.txt z voynich.nu/data/.
- **Princip (hypotéza H1):** Zdánlivá slova nejsou atomická slova jednoho jazyka, ale kombinace opakovaně použitelných jednotek — zkratek, operátorů a gramatických znaků. **Nepředpokládá konkrétní jazyk ani počet písařů.** Nulová hypotéza H0 je mechanické kopírování (karta 10).
- **Reprodukovatelnost:** Ano — skripty, seedy (42, 123) a výsledky jsou v `~/workspace/voynich/`. Dělení prefix2/suffix2 je pracovní, ne lingvistické — to je v experimentu výslovně uvedeno jako omezení.
- **Naše nezávislé testy (doloženo, oba přepisy se shodují):**
  - **Pro H1:** začátek odstavce (n=242): `p` 40,5 % vs. 1,4 % celkově (29×), `t` 20,2 % vs. 2,7 %, `k` 16,5 % vs. 3,4 %, `f` 5,8 % vs. 0,3 %; první slovo řádku delší (5,39 vs. 4,87) a častěji na `y` (13,7 % vs. 3,8 %). Produktivita: `ch` + 105 suffixů, `dy` + 102 prefixů. MI prefix2–suffix2 0,2801 vs. 0,0835 zamícháno (3,35×).
  - **Proti silné H1:** pozorovaných kombinací prefix2/suffix2 je 2 108 (7,9 %) vs. 2 222–2 242 (8,3–8,4 %) při náhodné rekombinaci — žádná velká množina zakázaných kombinací na této úrovni dělení. MI sama H1 od H0 nerozliší (kopírování asociace dědí).
  - **Proti čisté H0:** viz karta 10 (copy-rate 40,8 % vs. 90,0 % naivní kopie).
- **Cizí nezávislé testy:** Nezjištěno — žádný cizí test této konkrétní formulace nebyl nalezen. (Obecná podpora pozičního chování šibeničních znaků je v Bowern & Lindemann 2021, §3.2, a v Davis 2020.)
- **Aktuální stav: ČÁSTEČNĚ PODPOŘENO, NE PROKÁZÁNO.** H0 není vyvrácena, ale je oslabena ve své čisté formě. Text se chová jako systém opakovaně použitelných jednotek s pozičními pravidly **a** s mírným lokálním kopírovacím efektem.
- **Co by stav změnilo:** (a) Pro potvrzení: míchání jen uvnitř folia (oddělit kopírování od tematického shlukování); datově odvozená segmentace (např. BPE) místo fixních 2 znaků; held-out test Herbal → Recepty. (b) Pro vyvrácení: viz navržený nezávislý experiment v paralelním úkolu — hledání alternativních vysvětlení vazby koncových `r/l` v Currier B, chyby transkripce/dělení slov, kontextové šifrování a písařské konvence.
- **Chybí / nezjištěno:** publikovaný Timm–Schinner generátor pro přímé srovnání; segmentace odvozená z dat.

### 12 — Cheshire: proto-románština (2019) — doplňková karta

- **Autor:** Gerard Cheshire.
- **Datum:** 2019.
- **Zdroj:** „The Language and Writing System of MS408 (Voynich) Explained", *Romance Studies* — **článek stažen (retracted)** po odborné kritice. Kritika: Keidan (2020), „No, the Voynich manuscript has not been deciphered", https://www.academia.edu/39217683/No_the_Voynich_manuscript_has_not_been_deciphered
- **Princip (hypotéza):** Zaniklý proto-románský jazyk; text psaly dominikánky pro Marii Kastilskou, královnu aragonskou; autor tvrdil rozluštění za dva týdny.
- **Reprodukovatelnost:** Nezjištěno — úplný klíč nebyl v přečtených zdrojích ověřen.
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy:** Retrakce po odborné kritice; University of Bristol stáhla tiskovou zprávu / uvedla, že práce není afiliována.
- **Aktuální stav: ODMÍTNUTO — RETRAKCE.**
- **Chybí / nezjištěno:** přesné znění retrakčního oznámení časopisu (v rešerši nebylo čteno živě; stav je uváděn podle sekundárních zdrojů).

### 13 — Greshko: Naibbe šifra (2025) — mechanismus, ne rozluštění

- **Autor:** Michael A. Greshko.
- **Datum:** 2025.
- **Zdroj:** „The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext", *Cryptologia*, DOI 10.1080/01611194.2025.2566408.
- **Princip: NENÍ to hypotéza rozluštění.** Ručně proveditelná verbózní homofonní substituce (kostky / 52- nebo 78kartový tarokový balíček, šest substitučních tabulek), která zašifruje latinu nebo italštinu jako text podobný voynichštině — reprodukuje frekvence znaků, délky slov a poziční vzorce, zejména pro Voynich B.
- **Reprodukovatelnost:** Ano, šifra je publikována.
- **Naše nezávislé testy:** Nebyla testována.
- **Cizí nezávislé testy:** Autor sám přiznává neúplnost, zejména pro Voynich B, a výslovně netvrdí rozluštění: „cannot be exactly how the Voynich Manuscript was made".
- **Aktuální stav: DŮKAZ MOŽNOSTI, NE ROZLUŠTĚNÍ.** Ukazuje, že šifrová hypotéza zůstává životaschopná pouze v komplexní homofonní formě — ale nedokazuje, že tak rukopis vznikl.
- **Chybí / nezjištěno:** nic podstatného — status je dán autorem samým.

### 14 — Gaona-Santamaría: aramejština, klíč OPT9 (2026)

- **Autor:** Javier Gaona-Santamaría (PFA).
- **Datum:** duben 2026, v1.3.
- **Zdroj:** „A Two-Stream Cipher Model for the Voynich Manuscript: Statistical Evidence for an Aramaic Consonantal Substrate", Zenodo, https://zenodo.org/records/19977305 — **nerecenzováno**. (Stránka záznamu nebyla 12. 12. 2026 přístupná, HTTP 403; čteno z PDF `paper_v1_4.pdf` téhož záznamu.)
- **Princip (hypotéza):** Dvou-proudová tokenizace EVA (SEM: {o,a,d,e,k,t,h,f,p}; STR: zbytek vč. digrafů). SEM proud se bijekcí OPT9 (`o→A, a→b, d→h, e→m, k→n, t→y, h→s, f→p, p→r`) mapuje na 9 aramejských souhlásek, čteno zprava doleva; W3 parser bere první tři SEM znaky tokenu jako tří-souhláskovou kostru. STR proud kóduje morfologii (předložky, suffixy).
- **Tvrzení papíru (hypotéza, ne fakt):** W3 zásah 41,13 % (N = 58 869 SEM instancí), obohacení 4,76× proti BDB a 6,29× proti Jastrow (ACBR-v2); OPT9 na 99,9. percentilu všech 362 880 permutací; čtyři kořeny {bnA, mnA, AnA, Amn} tvoří 77–92 % top-20 tokenů v každé sekci. Autor sám: **žádný překlad na úrovni slov ani vět se netvrdí**; Blegen test na třech zadržených foliích (f103r, f88r, f68r1) 3/3 FAIL; DictaBERT kalibrace negativní (p ≈ 0,25); kumránská aramejská kontrola při stejné velikosti jen 1,39×.
- **Reprodukovatelnost:** Ano — klíč OPT9 je publikován přesně. (Lexikony BDB/Jastrow z depozitu nebyly přístupné; replikace použila vlastní nezávislé lexikony.)
- **Naše nezávislé testy (doloženo, 12. 12. 2026):** Zpráva `~/workspace/voynich/test-hebrejstina.md`, kritéria `test-hebrejstina-kriteria.md`, skript `test_hebrejstina.py`, výsledky `hebrejstina.json`. Lexikon aramejštiny sestaven nezávisle z biblické aramejštiny (Daniel 2–7, Ezdraš 4–7, Targum Onkelos Genesis; Sefaria API): 74 forem, ACBR 0,102.
  - W3 zásah **31,4 %** (ZL3b) / 31,3 % (IT2a), obohacení **3,09× / 3,08×** — stejný směr jako autor (41,1 % / 4,76×), slabší hodnota (jiná transkripce a tokenizace, nezávislý lexikon).
  - Specifičnost selhává: **arabská kontrola 2,76× / 2,74×** (poměr k aramejštině jen 1,12×, požadováno ≥ 2×); němčina 1,78×. Permutační test náhodných bijekcí: p = 0,013 (ZL3b) / 0,005 (IT2a) — v ZL3b těsně nad předem daným prahem 0,01.
  - RTL 31,4 % vs. LTR 12,1 % — směrová preference replikována, ale platí i pro arabštinu (42,1 % vs. 16,2 %).
  - Koncentrace: jen 253 různých trojic z 729; top 10 pokrývá 56,3 % tokenů, top 63 celých 92 % — obohacení rozhoduje hlavně to, zda lexikon obsahuje pár dominantních trojic (`bnA` 2 056×, `byA` 1 063×, `mmn` 925×); `Asr` a `msh` (autorovy jmenované zásahy) 0×.
- **Cizí nezávislé testy:** Jiménez Zapata (2026): hebrejština a aramejština statisticky nerozlišitelné jako nejlepší kandidáti, ale žádný z 19 modelů nečte text (strop ~68 % n-gramové realističnosti).
- **Aktuální stav: NEPOTVRZENO (náš test 12. 12. 2026).** Reálný semitsky vyhlížející kostrový signál, ale ne aramejsky specifický; autorovy vlastní výhrady (Blegen 3/3 FAIL, kumránská kontrola 1,39×) zůstávají v platnosti.
- **Co by stav změnilo:** Gramaticky správné aramejské věty na held-out foliích týmž klíčem bez dodatečného ladění, posouzené nezávislým aramaistou; nebo obohacení aramejštiny ≥ 2× nad arabskou i kumránskou kontrolou stejné velikosti při nezávislém lexikonu.
- **Chybí / nezjištěno:** nezávislá replikace s lexikony BDB/Jastrow z autorova depozitu (12. 12. 2026 nepřístupné); heterogenní bigramový generátor jako kontrola semitské kostry.

---

### 15 — O'Neil: šifra Glossolalia a datování k SN 1006 (2026)

- **Autor:** Thomas E. O'Neil (Tom E. O'Neil), nezávislý badatel.
- **Datum:** prosinec 2026 (svazek Quire 20, 10. 12. 2026, v1); metodický text 30. 7. 2026, v3; další text 13. 12. 2026.
- **Zdroj:** „QUIRE 20 MS-408: The New Star of 1006", Zenodo, https://zenodo.org/records/25056514 — **nerecenzováno**. Metodický text: „A logical explanation of the Voynich Manuscript", Zenodo, https://zenodo.org/records/21711172. Další text: „The Night That Hid the Star", Zenodo, https://zenodo.org/records/25138424. **Plný text obou hlavních dokumentů získán 17. 12. 2026 (PDF stažena živým prohlížečem po HTTP 403 u textových nástrojů) a přečten celý; níže jsou fakta z plného textu.**
- **Princip (hypotéza, podle plného textu):** Frekvenčně-substituční dekodér „Voynich Glossolalia": pořadí četnosti znaků EVA se mapuje na pořadí četnosti písmen středověké latiny (monoalfabetická substituce); tři nejčastější glyfy (EVA d, y, q) stojí podle autora i za latinská číselná slova OCTO, NOVEM, QUATTUOR; autor šifru popisuje jako „zčásti monoalfabetickou, zčásti mnohomluvnou (verbose)". Druhý krok je gematrie: součet dekódovaných písmen (A=1..Z=26) se musí rovnat součtu latinského slova v 23-písmenné abecedě (I=J=9, U=V=20); latinské slovo se vybírá tak, aby „sedělo do smyslu pasáže". Obsah rukopisu se podle autora datuje k supernově SN 1006 (30. 4. 1006); rukopis sám je podle autora padělek z 20. století (Wilfrid Voynich).
- **Tvrzení autora (hypotéza, ne fakt — z plného textu):** všech 10 893 slov Quire 20 dekódováno (náš přepočet ze ZL3b/IT2a, řádky typu P: 10 700 / 10 673; tabulky knihy samy obsahují 10 895 tokenů); čtení o ohni a strachu, Měsíc a Venuše u SN 1006; podpis W. Voyniche dekódován jako „Nova Stella Existit"; okrajová poznámka na f66r čtená jako „MVIO" = říjen 1006; rekonstrukce oblohy nad Toskánskem 30. 4. 1006 ve Stellariu; čtení z f68v2; jméno „Leo Mec" z f113r. Autor sám v oddíle 8 uvádí omezení: kruhovost kalendářních čtení, malý vzorek a ručně vybrané shody, žádná nezávislá replikace, nevyřešené „Leo Mec" vs. jediný tvůrce, menšinová pozice.
- **Reprodukovatelnost:** **Ano.** Přesná substituční tabulka je v Příloze A metodického textu; tabulky slovo od slova pro 23 folií quire 20 (1 084 řádků) jsou v knize. (Poznámka: tabulka v Příloze A má vnitřní nesrovnalost — T 3,15 % na 5. místě, S 7,60 % na 6. místě; N a D bez uvedené četnosti. Test použil mapování tak, jak je vytištěno.)
- **Naše nezávislé testy (doloženo, 17. 12. 2026):** Zpráva `test-oneil.md`, kritéria `test-oneil-kriteria.md` (napsána před výpočtem), skript `test_oneil.py`, výsledky `test_oneil.json`. Přímá čitelnost dekódu (M1): quire 20 ZL3b 14,2 % kmenů / 5,3 % tvarů NT (IT2a 12,1 % / 4,2 %) vs. zamíchaná kontrola (100 permutací) 5,3 % / 1,3 % (p95 8,2 % / 3,4 %) — nad kontrolou, ale held-out folia vyšší (19,1 % / 5,4 %; 17,3 % / 4,9 %): žádná specificita quire 20, ani při stejné délce tokenu. Gematrie (M2): slovo se shodnou gematrií existuje pro 99,99 % / 98,4 % tokenů u pravého i u zamíchaných mapování stejně; medián 335 kmenů / 119 tvarů NT na token — volba slova je prakticky volná. Aritmetika autorových tabulek: 10 788/10 788 ověřitelných řádků správně (100 %); číslice VIII/VII/VI přesně 149, jak autor tvrdí; 41× `?`, 4× `—`. Kalendářní glyfy d+q+y: 20,0 % glyfů, 60,8 % tokenů (held-out víc: 22,3 % / 63,8 %) — kruhovost potvrzena číselně. Entropie dekódu H1 3,78 vs. Vulgáta NT 3,94 vs. zamícháno 3,61. Tabulky knihy se od ZL3b liší v 1 042 tokenech (9,6 %; autorovy úpravy čtení). Netestováno: Stellarium/SN 1006, padělek, podpis, „Leo Mec".
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO — nezávislý test proveden 17. 12. 2026, verdikt NEROZHODNUTO (podle předem daných prahů; viz test-oneil.md).** Rozluštění není potvrzeno (žádná specificita quire 20; gematrie je vakuová), ale mapování není ani na úrovni náhodných mapování (M1 nad kontrolou ve všech délkách). Podstatné: příběh o SN 1006 je vybrán čtenářem, ne dekódován — jak autor sám přiznává.
- **Co by stav změnilo:** Přímá čitelnost (M1) na předem daných held-out foliích blížící se 100 % týmž klíčem beze změny; nebo gematrie s mediánem kandidátů blízko 1; nebo specificita quire 20 při stejné délce tokenu; posouzení latinistou, zda autorova vybraná slova tvoří gramatickou latinu; nezávislá replikace druhým výzkumníkem.
- **Chybí / nezjištěno:** ověření tvrzení o falzu z 20. století; nezávislá replikace Stellaria; jakékoli nezávislé čtení týmž klíčem posouzené latinistou.

---

### 16 — Stevens: deterministický abjad model (2026)

- **Autor:** Stevens — **nezjištěno** (křestní jméno, afiliance ani přesný název práce se nepodařilo dohledat).
- **Datum:** prosinec 2026 (podle karty nápadu) — **nezjištěno z primárního zdroje**.
- **Zdroj:** **Nezjištěno.** Preprint se nepodařilo najít na arXivu, Zenodu ani webu (9 webových dotazů, 17. 12. 2026); v týmových materiálech (issue #10 externí rešerše, paměť, kopie repozitáře) žádná zmínka. Jediný „Stevens" ve voynichovském kontextu je Joel Stevens (2008, rosetty jako mapa) — jiná osoba i téma, ne preprint o abjadu.
- **Princip (hypotéza, pouze podle karty nápadu):** deterministický abjad model; rozdělení Currier A/B. Podrobnosti nezjištěny.
- **Tvrzení autora (hypotéza, ne fakt):** Nezjištěno — žádný text k přečtení.
- **Reprodukovatelnost:** Nezjištěno — není co reprodukovat bez zdroje.
- **Naše nezávislé testy (doloženo, 17. 12. 2026):** **Žádné — test neproveden.** Důvod: zdrojový preprint nebyl nalezen. Záznam hledání: `~/workspace/.jarvis/idea-executions/d838ef3b-1a34-47e0-a7fe-ed718f28740a/scratch/krok0-overeni-pristupu.md`.
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO — zdroj nenalezen, test neproveden (17. 12. 2026).** Karta existuje jen proto, aby bylo dohledatelné, že se po preprintu hledalo a s jakým výsledkem.
- **Co by stav změnilo:** Odkaz na preprint (od Standy nebo od týmu v #10), přečtení plného textu a nezávislý test s předem danými kritérii.
- **Chybí / nezjištěno:** vše kromě popisu z karty nápadu — autor, název, platforma, klíč i tvrzení.

---

### 17 — Hypotéza ohně: e/ee/eee po „ch" jako síla ohně (2026)

- **Autor:** blog Ancient Oracles (16. 12. 2026) — autor blogu neuveden; do issue #12 přidal Adam jako komentář 7794947704 (17. 12. 2026) na Standův podnět („Tohle je zajímavý názor").
- **Datum:** 16. 12. 2026 (blog); do týmu zaneseno 17. 12. 2026.
- **Zdroj:** blog Ancient Oracles, 16. 12. 2026 — **nerecenzováno**. Odkaz na Rosettiho (1555) je v blogu uveden bez přesné citace — ověření zdroje je součástí kritérií, ne hotový fakt.
- **Princip (hypotéza):** Počet po sobě jdoucích „e" bezprostředně po „ch" značí sílu ohně: jedno „e" = nízký oheň, dvojité „ee" = střední oheň, trojité „eee" = vysoký oheň.
- **Tvrzení autora (hypotéza, ne fakt):** Po „ch" je jedno „e" asi šestkrát častější než dvojité (3 669 proti 621), trojité je vzácné (21).
- **Reprodukovatelnost:** Částečná — čísla z blogu se na přepisech ZL3b/IT2a nereprodukují v absolutních hodnotách (viz níže); poměr sedí.
- **Naše nezávislé testy (doloženo, 17. 12. 2026):** **Přepočet čísel z blogu — jen kontrola čísel, ne test hypotézy.** ZL3b: 4 316 proti 738 (trojité 24); IT2a: 4 262 proti 733 (trojité 22); poměr jednoduché/dvojité ~5,8 proti blogovým 5,91. Absolutní čísla blogu jsou nižší, nejspíš počítal na jiné verzi transkripce. „Asi šestkrát častější" v datech platí; o samotné hypotéze ohně to nic neříká. Kritéria pořádného testu napsána 17. 12. 2026: `test-hypoteza-ohne-kriteria.md` (stav NÁVRH) — hlavní předpověď: na foliích, jejichž ilustrace zobrazují oheň, má být podíl dlouhých tvarů (ee+eee) vyšší; primární metrika Δ, nula je permutace označení folií uvnitř sekcí. **Výpočet neběží — čeká na schválení kritérií.**
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO — kritéria testu napsána 17. 12. 2026, test neproveden.**
- **Co by stav změnilo:** Splnění předem daných prahů z kritérií (Δ > 0,05 v obou přepisech, p < 0,01, stejný směr na held-out polovině, specificita proti kontrolním souhláskám); nebo celý 95% interval Δ v ±0,02 v obou přepisech (nepodpořeno).
- **Chybí / nezjištěno:** ověření, zda Rosetti (1555) skutečně popisuje opakování písmen pro sílu ohně; seznam folií s ohněm (sestaví se jen z ilustrací a zmrazí před výpočtem). Trojité „eee" je vzácné (24/22 výskytů), takže test ve skutečnosti testuje e proti ee a tvrzení o vysokém ohni zůstává i při podpoře neověřené.

---

### 18 — Padělek na starém pergamenu (2026)

- **Autor:** podnět Stanislav, 17. 12. 2026 — paralela se Zelenohorským rukopisem (padělek z 19. století napsaný na starém pergamenu). Verze (a) padělku 20. století je tvrzením T. E. O'Neila (viz karta 15).
- **Datum:** 17. 12. 2026.
- **Zdroj:** týmový podnět (hlavní chat, 17. 12. 2026); O'Neilova verze: „A logical explanation of the Voynich Manuscript", Zenodo 21711172.
- **Princip (hypotéza):** Rukopis je padělek napsaný na starém pergamenu. Test rozlišuje tři varianty: (a) padělek 20. století na starém pergamenu (podle O'Neila Wilfrid Voynich, 1908–1912); (b) dobový padělek 15.–16. století; (c) pravý rukopis s později připsanými nebo podvrženými částmi. Radiokarbon pergamenu 1404–1438 datuje materiál, ne psaní — padělek na starém pergamenu nevylučuje ani nepotvrzuje.
- **Tvrzení autora (hypotéza, ne fakt):** (a) O'Neil: rukopis vyrobil ve 20. století Wilfrid Voynich, aby ho prodal jako středověký rukopis. (b) a (c): žádný konkrétní autor ani datum netvrzeny — jen možnost.
- **Reprodukovatelnost:** Kritéria testu napsána 17. 12. 2026 (`test-hypoteza-padelku-kriteria.md`, stav NÁVRH); test z transkripcí je reprodukovatelný, fyzická větev vyžaduje data, která tým nemá.
- **Naše nezávislé testy (doloženo, 17. 12. 2026):** **Žádné — test neproveden.** Kritéria napsána před výpočtem: dvouúrovňové verdikty — úroveň A (text generovaný / přirozený jazyk / nerozhodnuto; otiskový vektor proti šesti historickým korpusům a generovaným kontrolám) a úroveň B (padělek). PODPOŘENO na úrovni B vyžaduje úroveň A = GENEROVÁNO a zároveň druhou nezávislou linii (potvrzený anachronismus, fyzický nález, nebo dokument o výrobě podvrhu). Samotná statistika padělek nikdy nedokazuje. **Výpočet neběží — čeká na schválení kritérií.**
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO — kritéria testu napsána 17. 12. 2026, test neproveden.**
- **Co by stav změnilo:** Na úrovni A splnění prahů z kritérií; na úrovni B navíc druhá nezávislá linie. Varianta (a) je v rozporu s doloženou proveniencí ze 17. století (Marciho dopis Kircherovi 1666) a nese důkazní břemeno.
- **Chybí / nezjištěno:** jakákoli fyzická data (moderní analýza inkoustu, multispektrální snímkování, analýza pergamenu) — popsána jako samostatná větev v kritériích; ověření tvrzení o falzu z 20. století (též v kartě 15).

---

### 19 — Kummervold: kombinatorická gramatika bez lexikální konzervace (2026)

- **Autor:** Per E. Kummervold, „Combinatorial grammar without lexical conservation in the Voynich codex", arXiv:2612.17262v1, 10. 12. 2026 (40 stran; 28 stran hlavního textu + 12 stran doplňku).
- **Datum:** 10. 12. 2026 (preprint); nezávislý test 17. 12. 2026.
- **Zdroj:** záznam a abstrakt arXiv ověřeny přímo 17. 12. 2026 (https://arxiv.org/abs/2612.17262). Plný text PDF se textovými nástroji přečíst nepodařilo (čtení PDF vrací stránku abstraktu, arXiv HTML 404, žádný zrcadlový zdroj nenese plný text, jen abstrakt). Karlův audit preprintu: GitHub issue #5, komentář 7670998253, 13. 12. 2026.
- **Princip (hypotéza):** Tři tvrzení: (T1) písmo se redukuje na 11 funkčních tříd znaků se sdíleným dvourozměrným přechodovým grafem; (T2) písaři systematicky přepisují pozice rozlišující slova kvůli fyzickému rozvržení stránky (horní okraj, zalomené pravé okraje, střídavé levé okraje, předkreslené obrysy ilustrací), bez kontextové obnovitelnosti; (T3) paměť na hranice slov se resetuje na každém konci řádku ve všech pěti rukou.
- **Tvrzení autora (hypotéza, ne fakt):** (T1) shlukování zachovává 91,9 % prediktivity hláskování uvnitř slova při 11 třídách (88,1 % slepý test); 24-hranná planární topologie pokrývá 98,3 % opakující se slovní zásoby na validačních stranách (97,8 % slepě) a sjednocuje všech pět písařů (P = 2,2×10⁻⁹). (T2) zalomené pravé okraje: 38,5× obohacení proti 0,97× u 108 836 středověkých latinských slov. (T3) reset na každém konci řádku ve všech pěti rukou.
- **Reprodukovatelnost:** Částečná. Tvrzení ve znění abstraktu jsou testovatelná; úplný seznam 11 tříd však není k dispozici — z doplňkové tabulky 2 jsou zprostředkovaně (Karlův audit) ověřeny jen dvě třídy: L = -r/-l/-m a N = -in/-iin/-iiin/-g. Seznam folií autorova splitu (79/22/125) ani kód a manifesty nejsou veřejně dostupné (Karel je 13. 12. 2026 nedohledal). Test je proto nezávislý test tvrzení ve znění abstraktu, nikoli replikace čísel článku.
- **Naše nezávislé testy (doloženo, 17. 12. 2026):** Kritéria napsána před výpočtem (`test-kummervold-kriteria.md`); výpočet dvakrát se stejnými výsledky (seed 42); protokol `protokol-test-kummervold/protokol-test-kummervold.pdf` (10 stran). ZL3b primární, IT2a replikace, held-out split folií mod 5. **T1 — NEROZHODNUTO:** retence vlastního shlukování do 11 tříd R = 0,9615 (ZL3b) / 0,9522 (IT2a), nad náhodnou nulou (p95 0,853 / 0,843, p = 0,0), ale pokrytí 24-hranné topologie jen 0,771 / 0,848 proti prahu 0,90 (autor tvrdí 98,3 %). Stejná retence vychází i na němčině F001 (R = 0,960) — není voynichské specifikum. Sloučení jen L (r/l/m) přesnost dokonce mírně zvyšuje (R = 1,034 / 1,033), jen N dává R = 0,962 / 0,961. **T2 — NEROZHODNUTO:** T2a posun koncových glyfů na konci řádku silný a průkazný (TVD 0,173 / 0,189, p = 0,0; koncové g 27,6× / 30,8×, koncové m 17,0× / 17,7× častější než uprostřed řádku); T2b záchrana kontextem metodou neověřitelná — na latině L1 dává 0,0 pp místo požadovaných ≥ 10 pp (metoda je necitlivá); T2c kolize se nepotvrzují, směr je opačný (ΔTTR = +0,258 / +0,260 — konce řádků mají více různých typů, ne méně). **T3 — NEROZHODNUTO:** pravidlo natrénované uvnitř řádku funguje uvnitř (ΔLL +0,105 / +0,098 natu/pár), ale přes běžnou hranici se nepřenáší, naopak škodí (ΔLL −0,049 / −0,057, interval nezahrnuje 0) — směr odpovídá resetu, ale předem daný interval ±0,002 kolem nuly splněn není; část „ve všech pěti rukou" je netestovatelná (hodnotitelná jen ruka 1, N = 291 / 287). **Latinská kontrola (108 836 slov) — NEDOSTUPNÁ:** zdroj ani data nejsou veřejně dohledatelná, nezávislý přepočet není možný; žádný jiný korpus se za Kummervoldův nevydává.
- **Cizí nezávislé testy:** Nezjištěno.
- **Aktuální stav: NEOVĚŘENO — test proveden 17. 12. 2026, verdikty Nerozhodnuto (T1–T3), latinská kontrola nedostupná.**
- **Co by stav změnilo:** Zveřejnění úplného seznamu 11 tříd a kódu (pak by šla replikovat retence 91,9 % i topologie 98,3 % na autorově partition); zveřejnění latinského korpusu 108 836 slov (pak by šla přepočítat kontrola 38,5× vs. 0,97× i záchrana +21,6 %); citlivější metoda záchrany kontextem, která na latině ukáže záchranu ≥ 10 pp a pak se použije na Voynicha.
- **Chybí / nezjištěno:** plný text preprintu (přímo nečten); úplný seznam 11 tříd (známy jen L a N); autorův seznam folií a kód; zdroj latinského korpusu 108 836 slov a anglické kontroly (recepty).

---

## Co v katalogu záměrně není

- **Arménština, gruzínština, cyrilice (jako zdroj), ethiopština/ge'ez, dévanágarí, čínské znaky, hangul:** systematické hledání v rešerši (9. 12. 2026) nenašlo **žádný seriózní recenzovaný návrh**, že by kterékoli z těchto písem bylo zdrojem voynichského písma. V literatuře se objevují jen jako srovnávače entropie (Bowern, obr. 4) nebo v seznamech spekulovaných jazyků. Nevytvářím pro ně karty s vymyšleným autorem — absence je zaznamenána zde, ne jako karta.
- **Guy (1991), beneventánština/visigótština:** Jacques Guy, „Statistical properties of two folios of the Voynich manuscript", *Cryptologia* 15:207–218 — poznámka, že visigótské `t` = EVA `ch` a visigótské `a` ~ `ee`. Jde o **paleografickou poznámku o možném modelu**, ne o hypotézu rozluštění s klíčem. Beneventánština a visigótština navíc vzkvétaly v 7.–13. století, staletí před pergamenem — nanejvýš model, který mohl písař z 15. století napodobit. V katalogu je evidována zde, ne jako samostatná karta rozluštění.
- **Syriac (Zenodo, srpen 2026, DOI 10.5281/zenodo.22036074):** nerecenzovaný preprint, izolované souhláskové kořeny po „mirror-shift" korekci, bez nezávislé replikace. Evidováno zde; samostatná karta bude založena, až bude k dispozici testovatelný klíč.
- **Kircher (1639), glagolice:** Kircher popisoval glagolicí samostatný tištěný list, ne nutně rukopis sám (Bowern 2021, §5). Viz karta 08 (Zuger) pro moderní glagolickou hypotézu.

## Rámcový konsensus (není hypotéza, je to shrnutí literatury)

Bowern & Lindemann (2021), *Annual Review of Linguistics* 7:285–308, DOI 10.1146/annurev-linguistics-011619-030613 — nejcitovanější recenzovaná syntéza:

1. „Voynichese is most likely a natural language."
2. „It is probably neither a simple substitution cipher nor a polyalphabetic code."
3. „All current language claims are clearly problematic."
4. „None of the arguments discussed in this review are proven or even particularly promising."

Písmo je podle nich latinsky ovlivněná, pravděpodobně vynalezená nebo šifrově upravená abeceda počátku 15. století (nejspíše severní Itálie), psaná jedním nebo více písaři, kteří ji ovládali plynule; nejpravděpodobněji kóduje přirozený jazyk netriviálním, nestrukturně zachovávajícím způsobem. **To je výrok o typu objektu, ne čtení.**

---

## Jak katalog udržovat

### Kdy se stav mění

Stav karty se mění **pouze** na základě jednoho z těchto podnětů — nikdy na základě dojmu, novinového článku bez klíče, nebo souhlasu autora s vlastní hypotézou:

1. **Nový nezávislý test** (náš nebo cizí), provedený na datech, která nebyla použita při vzniku hypotézy, s předem daným kritériem úspěchu a s náhodnou kontrolou. Do karty se zapíše: datum, metoda, data, výsledek, odkaz na zprávu/skript.
2. **Zveřejnění chybějícího materiálu** (úplný klíč, kód, seznam pravidel) — stav se mění z „neověřeno / nereprodukováno (chybí materiál)" na „právě se testuje", a po testu na výsledek testu.
3. **Retrakce, stažení nebo veřejné odvolání** autorem nebo časopisem — stav se mění na „odmítnuto — retrakce / stažení", s citací oznámení.
4. **Nezávislá replikace** cizím badatelem (potvrzení i vyvrácení) — zapíše se citace a výsledek; jedna replikace nestačí na „prokázáno", stačí na změnu z „neověřeno" na „částečně podpořeno / nereprodukováno" podle výsledku.

### Co je potřeba k přechodu stavu

| Přechod | Požadavek |
|---|---|
| Neověřeno → Právě se testuje | Test byl zahájen; zapsáno, co se testuje a podle jakých kritérií. |
| Právě se testuje → Částečně podpořeno | Alespoň jedna předem daná předpověď potvrzena na held-out datech **a** žádná klíčová předpověď nevyvrácena; omezení zapsána. |
| Právě se testuje → Nereprodukováno | Publikovaný postup nedal publikované výsledky na held-out datech; uveden přesný rozsah (co bylo testováno, co ne). |
| Neověřeno / Částečně podpořeno → Vyvráceno | Nezávislý test ukázal, že klíčový důkaz je chybný (např. Manly 1931 u Newbolda), nebo předpověď selhala na všech kotvách s náhodnou kontrolou ~0. |
| Jakýkoli stav → Prokázáno | **Zatím žádná karta tento stav nemá a žádná ho nemá dostat lehce.** Požadavek: nezávislé čtení held-out folií, které dává gramatické věty v tvrzeném jazyce, posouzené nezávislým odborníkem na ten jazyk, a replikované druhým badatelem. Pouhé pokrytí slovníkem nestačí. |
| Nereprodukováno → Částečně podpořeno / Prokázáno | Nový materiál (kód, pravidla) + nový nezávislý test, který předchozí selhání vysvětlí a odstraní. |

### Pravidla zápisu (platí pro každou aktualizaci)

1. **Žádné vymyšlené odkazy ani data.** Chybějící údaj = „nezjištěno", ne odhad.
2. **Důsledně rozlišuj:** doložené faktum / hypotéza / spekulace (viz značení nahoře).
3. **Nepředpokládej jazyk ani počet písařů.** Kde publikace předpokládá pět písařů, uveď „navrženo (Davis 2020), sporné (Timm & Schinner 2023; Timm 2026)".
4. **U každého testu uveď:** data, metodu, kontrolu (náhodný klíč / zamíchání / pozitivní kontrola), odkaz na zprávu a skript. Bez kontroly není test v katalogu hodnocen jako nezávislý.
5. **Při každé aktualizaci změň datum „Poslední aktualizace"** nahoře a přidej řádek do historie níže.
6. **Nová hypotéza se zakládá jako karta** se všemi poli výše — i kdyby byla většina polí „nezjištěno". Karta s prázdnými poli je poctivější než žádná karta.
7. **Spekulace bez testovatelného klíče** se evidují v sekci „Co v katalogu záměrně není" nebo jako karta se stavem „neověřeno" — nikdy se neuvádějí jako fakt.

### Historie katalogu

| Datum | Změna |
|---|---|
| 10. 12. 2026 | Katalog založen. 13 karet (01–13). Marland: nereprodukováno (core klíč), protokol MAR-2026-12. Basra: právě se testuje (paralelní úkol, výsledky zatím nejsou). Naše hypotéza zkratek/operátorů: částečně podpořeno. |
| 10. 12. 2026 | Basra otestována (test-basra.md): nepotvrzeno na dodaných artefaktech, plný pipeline V7 netestovatelný (dekodér 404). Karta 02 aktualizována. Karel r/l: jádro vazby se vyvrátit nepodařilo, tvrzení přeformulováno (test-karel-rl.md). |
| 17. 12. 2026 | Karty 15 (O'Neil: Glossolalia / SN 1006) a 16 (Stevens: deterministický abjad model) založeny jako NEOVĚŘENO — žádný test neproveden: O'Neilův plný text nedostupný (HTTP 403 u PDF záznamů 25056514, 21711172, 25138424), Stevensův preprint nenalezen (9 dotazů + místní soubory). Záznam hledání v `.jarvis/idea-executions/d838ef3b-1a34-47e0-a7fe-ed718f28740a/scratch/krok0-overeni-pristupu.md`. |
| 17. 12. 2026 | Karty 17 (hypotéza ohně: e/ee/eee po „ch" = síla ohně, blog Ancient Oracles 16. 12. 2026) a 18 (padělek na starém pergamenu, podnět Stanislav 17. 12. 2026 přes Zelenohorský rukopis) založeny jako NEOVĚŘENO. Kritéria obou testů napsána téhož dne (test-hypoteza-ohne-kriteria.md, test-hypoteza-padelku-kriteria.md), stav NÁVRH, žádný výpočet neběží. Přepočet čísel z blogu o ohni: poměr ~5,8× sedí, absolutní čísla se nereprodukují (ZL3b 4 316/738/24, IT2a 4 262/733/22 vs. blog 3 669/621/21). |
| 17. 12. 2026 | Karta 19 (Kummervold: 11 tříd znaků, přepisování slov, reset na hranicích řádků) založena. Nezávislý test proveden téhož dne (kritéria test-kummervold-kriteria.md před výpočtem; protokol 10 stran): T1, T2 i T3 NEROZHODNUTO (T1: retence 0,96 / 0,95, pokrytí topologie 0,77 / 0,85 pod prahem 0,90; T2: koncové m 17× a g 28× na koncích řádků, p = 0,0, ale kolize opačně a záchrana kontextem necitlivá; T3: ΔLL přes hranici −0,05, směr resetu, ale mimo práh ±0,002). Latinská kontrola (108 836 slov) NEDOSTUPNÁ — data nejsou veřejně dohledatelná. Plný text preprintu přímo nečten. |

---

## Zdroje katalogu (přečtené, ne vymyšlené)

- `~/workspace/voynich/protokol-marland.md` (MAR-2026-12, 10. 12. 2026)
- `~/workspace/voynich/test-marland.md`, `test-zodiac.md`, `test-latina.md`, `test-vety.md` (9.–10. 12. 2026)
- `~/workspace/voynich/experiment-zkratky.md` (9. 12. 2026)
- `~/workspace/voynich/voynich-projekt.md` (9. 12. 2026)
- `~/workspace/research_notes/voynich-script-comparison-20261209-1819/report.md` a `notes/source-05-claims-table.md` (9. 12. 2026)
- `~/workspace/research_notes/voynich-cappelli-abbreviations-20261209-1852/report.md` (9. 12. 2026)
- `~/workspace/.jarvis/idea-executions/d838ef3b-1a34-47e0-a7fe-ed718f28740a/scratch/krok0-overeni-pristupu.md` (17. 12. 2026 — ověření přístupu k preprintům O'Neil a Stevens: O'Neilův plný text nedostupný, HTTP 403; Stevens nenalezen)
- `~/workspace/voynich/test-hypoteza-ohne-kriteria.md` (17. 12. 2026 — kritéria testu hypotézy ohně, stav NÁVRH)
- `~/workspace/voynich/test-hypoteza-padelku-kriteria.md` (17. 12. 2026 — kritéria testu hypotézy padělku, stav NÁVRH)
- `~/workspace/voynich/test-kummervold-kriteria.md` (17. 12. 2026 — kritéria nezávislého testu Kummervoldova preprintu, napsána před výpočtem); protokol `~/workspace/goals/voynich-manuscript-deciphering/files/protokol-test-kummervold/protokol-test-kummervold.pdf` (10 stran); skript a výsledky ve scratch adresáři nápadu (`workspace/.jarvis/idea-executions/9029a74a-af0d-49c8-ad5d-e3d3166cb554/scratch/test_kummervold.py`, `test-kummervold.json`)

Další citace (Bowern & Lindemann 2021, DOI 10.1146/annurev-linguistics-011619-030613; Davis 2020, *Manuscript Studies* 5(1):164–180; Hauer & Kondrak 2016, *TACL* 4:75–86; Zelinka et al. 2023, DOI 10.1016/j.asoc.2023.110217; Greshko 2025, DOI 10.1080/01611194.2025.2566408; Crowe 2022, DOI 10.15406/jhaas.2022.07.00262) jsou převzaty z těchto rešeršních zpráv, ne ověřovány znovu z primárních zdrojů v rámci této úlohy.
