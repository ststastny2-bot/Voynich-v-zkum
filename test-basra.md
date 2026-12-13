# Test Basrovy sinhálské hypotézy (Elu-Sinhala)

**Datum:** 10. 12. 2026
**Zpracoval:** Atlas, pro Stanislava
**Status:** Testováno na publikovaných artefaktech. Hypotéza jako rozluštění **nepotvrzena**; klíčové důkazy po kontrole frekvence mizí. Plný V7 pipeline nebyl testovatelný, protože jeho dekodér není v dodaných datech.

## 1. Zdroj

| Položka | Údaj |
|---|---|
| Autor | Kameldip Singh Basra, nezávislý badatel (independent researcher) |
| Původní publikace (v3) | *The Voynich Manuscript Deciphered: A Phonetic Transcription of Spoken Elu-Sinhala*, Zenodo, 10. 2. 2026, verze v3, DOI `10.5281/zenodo.18599068`, https://zenodo.org/records/18599068 |
| Aktuální verze (V7) | *A Candidate Decipherment of the Voynich Manuscript: Evidence for a Spoken Elu-Sinhala Pharmaceutical Register (V7)*, Zenodo, 15. 5. 2026, verze 7.0, DOI `10.5281/zenodo.20198001`, https://zenodo.org/records/20198001 (concept DOI `10.5281/zenodo.18598229`) |
| Teze | Rukopis (Beinecke MS 408, 1404–1438) je srílanské farmaceutické kompendium v mluvené elu-sinhálštině, zapsané bespoke fonetickou abugidou; není šifrované, jen komprimovaně zapsané. Sedm sekcí = komponenty ájurvédské farmakopée (HERBAL, ASTRO, COSMO, BALNEO, Rosette, PHARMA, RECIPE). |
| Uváděná jistota | „~90 % confidence" pro širokou identifikaci (srílanské, farmaceutické, elu-sinhálské). Autor sám uvádí: **„No specialist Sinhala/Elu philological review of decoded prose has been conducted."** |
| Metoda | AI-asistovaná: „Computational pipeline, vocabulary analysis, and statistical validation were developed with AI coding assistance (Anthropic Claude)" (abstrakt V7); za v4/v5 „using Anthropic Claude Sonnet as an AI coding and analytical assistant" (poděkování). Není recenzováno. |

**Důležitá nesrovnalost v samotném záznamu v3:** abstrakt v3 slibuje „complete 4,591-entry decoded vocabulary (TSV)", ale soubor `decoded_vocabulary.tsv` v tomtéž záznamu má **8 493 řádků** (staženo 10. 12. 2026, md5 `a4a2c00087a646eb5f8298480c029922`). Soubor tedy neodpovídá popisu v abstraktu — je to zjevně novější stav slovníku. Všechny počty níže jsou ze skutečně staženého souboru, ne z abstraktu.

## 2. Metoda podle autora

- **Abugida:** každý znak EVA kóduje souhlásku s inherentní krátkou samohláskou /a/; `e`/`ee` modifikují samohlásku; `i`-sekvence kódují délku. 27 znaků EVA → 14 sinhálských fonémů (v3); ve V7 „39 aktivních pozičních pravidel" (47 dokumentovaných ID pravidel, 8 zastaralých/okrajových).
- **Klíčové rozhodnutí (R31, abugida)** má podle autora vysvětlovat 97,9 % chování tokenů; zbytek jsou zpřesňující pravidla.
- **q-/ch- alomorfy:** `q-` před souhláskovými bázemi, `ch-` před samohláskovými bázemi; jeden deiktický morfém; 5 328 / 4 762 tokenů.
- **Dekodér V17** je kanonický (od 3. 5. 2026); V20 = slučování NL-kompoundů v korpusu; V21 = opravy významů 26 frekventovaných typů; V28 = finální čištění.
- **Tiers důkazů (V7):** A slovníkově doloženo 11 %, B fonologicky podloženo 14 %, C pravidly generováno 36,5 %, D kontextově odvozeno 38,5 %. Tedy **74 % tokenů není slovníkově doloženo** — to je autorovo vlastní přiznání, ne můj výpočet.
- **Tvrzení V7 (výběr):** 100% pokrytí (0 prázdných dekódovaných forem i významů); 27-korpusový turnaj: srílanské kontroly 66,67 % vs. soupeři ≤0,5 % („locked-anchor" metrika, 95× rozdíl); 45/50 TOP slov se shlukuje podle sekcí (p<0,001); BM formule ≥4: 137 shod (p=0,018); 24/24 „Team B" bran; 5 potvrzených nakšater (Aśvinī, Anurādhā, Māghā, Kṛttikā, Puṣya); 98/110 identifikací rostlin; 101,2× farmaceutické shlukování (v3); „99,4 % matching Sinhala dictionary" (v3); 90,9 % tokenů glosovatelných do angličtiny (v3, 32 646 / 35 916).
- **Přiznaná rizika (autor):** mezera počátečních /b/, /v/ (téměř chybí); sesterské jazyky nerozlišitelné; rostlinné a nakšatra identifikace čekají na slepé odborné posouzení.

## 3. Co je a co není reprodukovatelné

| Artefakt | Stav (ověřeno 10. 12. 2026) |
|---|---|
| Papír V7 (`paper_v7.md`, 233 kB) | Stažen ze Zenoda. Obsahuje **pouze slovní popis** mapování (§3.3: „Full mapping in the supplementary decoder files") — **úplná mapovací tabulka v papíru není**. |
| Dekodér V17 (`Paper/scripts/v17_decoder.py`) | Papír §15.1 ho uvádí jako součást GitHub repozitáře. **Repozitář https://github.com/kamb-code/Voynich vrací 404** (ověřeno prohlížečem i curlem 10. 12. 2026; uživatelská stránka `github.com/kamb-code` existuje, repozitář Voynich ne). Dekodér tedy **není dostupný**. |
| Release zip V4 (`voynich_v4_release.zip`, 183 683 085 B, md5 `7ab2ef3e61301c69cd4048e1e81c55cf` — souhlasí se záznamem) | Stažen a ověřen. 161 souborů, **ale neobsahuje žádný dekodér** (ani adresář `Paper/`, ani `v17_decoder.py`). Obsahuje korpusovou DB, supplementary a Team B skripty. Pozor: zip je **release V4, ne V7** — data v něm jsou stav ze 9. 5. 2026, zatímco papír V7 je z 15. 5. 2026. |
| Korpusová DB (`translation/voynich_v20_corpus.db`, 36 633 tokenů) | **Testovatelný artefakt.** Tabulky `tokens` (folio, sekce, řádek, pozice, EVA, `decoded_v17`, `meaning_fixed`, `evidence_tier`, `in_sinhala`, `in_pali`, `in_sanskrit`, `in_hindi`, `in_tamil`), `decoded_types`, `bigrams`. |
| Slovník v3 (`decoded_vocabulary.tsv`, 8 493 řádků) | Testovatelný artefakt (EVA → decoded, význam, confidence, kategorie, `in_dictionary`). |
| „Frozen decoder" specifikace | Pouze slovní odrážky (q-/ch- zachováno, `ii` = /ī/, `ee` = /ē/, šibenice = aspirované/retroflexní). **Není z ní sestavitelný dekodér.** |
| Turnaj 27 korpusů, Team B suite, BM formule | Skripty jsou v zipu, ale vyžadují 27 externích korpusů a autorovy kontrolní datové sady, které jsem v rámci tohoto testu nereprodukoval. Výsledky přebírám jako autorova tvrzení, ne jako ověřená. |

**Důsledek:** Papír V7 jako celek **není reprodukovatelný z publikace samotné** — chybí dekodér. Testovat lze jen (a) dodanou DB a TSV slovník (stav V4 / v3) a (b) tvrzení, která se dají ověřit z těchto artefaktů. To jsem udělal. Pokud autor dekodér znovu zveřejní, test lze zopakovat přesně.

## 4. Metodika mého testu

- **Data:** ZL3b-n.txt (primární, N=38 817 v parsování podle `test_marland.py`), IT2a-n.txt (replikace, N=37 759). Parsování stejné jako v Marlandových testech.
- **Nezávislý sinhálský korpus:** Hugging Face `Miniruwan/aya_romanized_sinhala` — romanizovaná (latinkou psaná) sinhálština, 1 002 531 tokenů, 87 479 typů, staženo 10. 12. 2026. Použit jako nezávislý lexikon a frekvenční kontrola. **Omezení:** je to moderní mluvená sinhálština v ad-hoc romanizaci, ne elu-sinhálština 15. století — testuje tedy, zda dekódované formy vůbec vypadají jako sinhálská slova a zda jejich frekvence odpovídají frekvencím skutečné sinhálštiny, ne zda jde přesně o elu tvary.
- **Kontroly:** (1) náhodné klíče — permutace dekódovaných forem / významů / tierů mezi EVA typy, 100 pokusů, seed 11; (2) **frekvenčně stratifikovaná permutace** — permutace jen uvnitř frekvenčních vrstev EVA typů (log-frekvenční decily). Stratifikace je klíčová: dekodér byl laděn tak, aby frekventované typy dostaly slovníkové formy, takže naivní permutace míchá i frekvenční strukturu a nadhodnocuje signál. Stratifikovaná kontrola odpovídá na otázku: „přiřazuje klíč *konkrétním* slovům *konkrétní* významy lépe než náhoda, nebo jen frekventovaným slovům slovníkové tvary?" (3) Spearmanova korelace frekvencí; (4) větný test (řádky, kde ≥50 % tokenů je tier A/B); (5) opakované bigramy významů; (6) externí nezávislý test Zintsov 2026 (viz §6.8).
- **Kritérium úspěchu (předem):** správné mapování musí (a) porazit stratifikovanou náhodnou kontrolu, (b) dát dekódované tvary, jejichž frekvenční profil odpovídá skutečné sinhálštině (funkční slova nahoře), (c) potvrdit konkrétní kotvy (nakšatry) většinou tokenů, ne jednotlivými exempláři.

## 5. Výsledky

### 5.1 Audit dodané DB (stav V4, 36 633 tokenů) — tvrzení V7 se v dodaných datech nepotvrzují

| Tvrzení papíru V7 | Pozorováno v DB | Verdikt |
|---|---|---|
| Tiers A 11 % / B 14 % / C 36,5 % / D 38,5 % | A 4 015 (11,0 %), B 5 117 (14,0 %), C 13 077 (35,7 %), D 13 963 (38,1 %), X 461 (1,3 %) | **Souhlasí** (stav zmrazený 9. 5.) |
| „100% coverage, 0 blank decoded_v17, 0 blank meaning_fixed" (V28) | Prázdných `decoded_v17`: **24** tokenů; prázdných `meaning_fixed`: **673** tokenů | **Nesouhlasí** — dodaná DB je stav V4, ne V28; tvrzení V7 z dodaných dat neověřitelné |
| „99,4 % matching Sinhala dictionary" (v3) | V TSV: `in_dictionary=Y` jen u 2 070 / 8 493 typů (**24,4 %**); tokenově na ZL3b 19 774 / 38 817 (**50,9 %**). V DB: `in_sinhala=1` u 25 475 / 36 633 tokenů (**69,5 %**) | **Nesouhlasí** — žádná operacionalizace nedává 99,4 % |
| Sinhala 69,5 % vs. hindština 58,5 % (papír §4.3, test 1, poměr 1,19×) | DB: sinhálština 69,5 %, hindština **58,5 %**, sanskrt 52,4 %, páli 43,1 %, tamil 21,0 % | **Souhlasí číselně, ale poměr je jen 1,19×** — krátké CV tvary se trefují do mnoha slovníků zároveň; to není diskriminace jazyka |
| Dekódovaný text 98,9 % samohláskově finální | 36 201 / 36 609 (**98,9 %**) | **Souhlasí** |

### 5.2 Pokrytí na nezávislých přepisech (ZL3b / IT2a)

**Slovník v3 (TSV) na ZL3b (N=38 817):** v slovníku 36 899 (95,1 %); neprázdný význam 35 593 (91,7 %, blízko autorovým 90,9 %); **skutečný význam** (neprázdný, ne šablona `{dict} + …`, ne „(in dictionary, unidentified)") jen **25 213 (65,0 %)**; `in_dictionary=Y` 19 774 (50,9 %); confidence LOCKED 7 196 (18,5 %); LOCKED+HIGH 21 595 (55,6 %); skutečná lexikální kategorie (podst. jm. / sloveso / funkční slovo / rostlina / …) 16 859 (43,4 %). IT2a replikace stejných řádů (skutečný význam 65,0 %).

**Struktura slovníku (8 493 typů):** 4 085 řádků (**48,1 %**) má význam ve formě šablony `{dict} + …` (např. „{dict} + and/give" u 270 typů, „{dict} + cow-product (ela)" u 237 typů) — to jsou pravidly generované kombinace, ne slovníkové záznamy. 1 248 řádků (14,7 %) má prázdný význam, 449 „(in dictionary, unidentified)". **Skutečných různých glos je jen 1 336** (můj výpočet; Zintsov uvádí 1 413 — rozdíl je v definici čištění, řádově stejné). Kategorie: `compound` 5 897, `unknown` 1 697, tj. **89 % typů není slovníkové slovo, ale kompound nebo neznámý tvar**. LOCKED je jen 164 typů.

**DB mapování na ZL3b:** v DB 36 853 (94,9 %); tier A 4 169 (10,7 %); A+B 9 645 (24,8 %); A+B+C 22 390 (57,7 %); `in_sinhala` 26 426 (68,1 %); neprázdný význam 36 577 (94,2 %). DB je postavena na přepisu blízkém ZL3b (první řádek f1r je identický: `fachys ykal ar ataiin shol…`), ale má o 2 184 tokenů méně (36 633 vs. 38 817) — autorův korpus není totožný se ZL3b.

### 5.3 Konzistence přiřazování (EVA → forma → význam)

- **EVA → dekódovaná forma je deterministická funkce:** 0 typů z 8 407 má více než jednu formu `decoded_v17`. To je poctivá vlastnost mapování.
- **EVA → význam už funkce není:** 237 EVA typů má více než jeden `meaning_fixed` (většinou jednotokenové „sekční varianty", např. „COSMO variant: ena [ok-strip→aiin]").
- **Dekódovaná forma → význam není funkce:** **1 023 dekódovaných forem** má více než jeden význam. Stejné „sinhálské slovo" tedy v různých místech znamená různé věci — význam se přiřazuje per token podle kontextu, ne ze slovníku. Překlad proto není reprodukovatelný z dekodéru + slovníku samotných; vyžaduje autorovy per-tokenové soudy.
- **27,6 % dekódovaných tokenů (10 090 / 36 609) začíná na `q-` nebo `ch-`** (formy jako `q-keda`, `ch-eda`, 1 735 typů). Tyto hyphenované deiktické prefixy nemají protějšek v reálné romanizované sinhálštině — více než čtvrtina „sinhálského" textu jsou tvary, které v sinhálštině jako slova neexistují.

### 5.4 Permutační kontroly — naivní signál existuje, po stratifikaci mizí

| Test | Skutečný klíč | Náhodná permutace (naivní, 100×) | Stratifikovaná permutace (100×) |
|---|---|---|---|
| Tokenově vážená míra `in_sinhala` | **71,9 %** | průměr 45,8 %, max 57,6 %, 0/100 ≥ reálná | průměr **71,4 %**, max 72,5 %, **16/100 ≥ reálná** |
| Větný test: řádky s ≥50 % tier A/B | **9,8 %** (413 / 4 212) | průměr 0,34 %, max 1,0 % | průměr **9,3 %**, max 12,1 % |
| Shlukování významů podle sekcí (max-sekční podíl) | 0,481 | průměr 0,462, max 0,468 | — (efekt je už tak jen +1,3–1,9 bodu) |
| Opakované bigramy významů | 46,8 % | průměr 35,7 %, max 38,7 % | — |

**Interpretace:** Naivní permutace ukazuje silný signál — ale ten je celý vysvětlen frekvenční strukturou: frekventované EVA typy dostaly slovníkové formy a tier A/B, vzácné ne. Jakmile se permutuje jen uvnitř frekvenčních vrstev, **reálný klíč je k nerozeznání od náhody** (16/100 permutací je stejně dobrých nebo lepších u `in_sinhala`; u větného testu je reálných 9,8 % uvnitř permutačního rozptylu 7,2–12,1 %). To je přesně ten mechanismus, který u Marlanda dával 2,17× místo 12,3× — jen tady je poctivá kontrola ještě čistší: signál je **nulový**, ne slabý. Shlukování významů podle sekcí je zhruba z 96 % zděděno ze sekčního shlukování samotných EVA typů (0,462 z 0,481; známá vlastnost rukopisu), ne ze sémantiky. Absolutní úroveň větného testu je navíc nízká: 9,8 % řádků s převahou tier A/B proti 83,7 % u skutečné italštiny v Marlandově pozitivní kontrole.

### 5.5 Nezávislý sinhálský lexikon (Aya, 1 002 531 tokenů)

- Dekódované formy vyskytující se v Aya (tokenově váženo): **43,7 %** vs. naivní permutace 23,1 % (max 28,9 %) — ale **stratifikovaně: 43,7 % vs. průměr 42,5 %, max 44,0 %, 3/100 ≥ reálná**. I nezávislý lexikon tedy po kontrole frekvence **nedává signál**.
- **Spearmanova korelace** frekvence EVA typu (DB) vs. frekvence jeho dekódované formy v Aya (949 typů s frekvencí ≥5): **ρ = 0,099** vs. permutace průměr −0,001, **max 0,101**. Korelace je na úrovni nejlepší náhodné permutace — **frekvenční profil dekódovaného textu neodpovídá frekvencím skutečné sinhálštiny**.
- **TOP 20 dekódovaných forem a jejich výskyt v Aya:** `gena` 1 548, `ula` 54, `ch-eda` 0, `ena` 733, `meda` 51, `ch-ula` 8, `ara` 97, `ura` 29, `ch-ea` 0, `q-kea` 0, `q-keda` 0, `gara` 0, `q-ugena` 0, `mea` 0, `q-kena` 0, `ala` 89, `gala` 63, `ga` 34, `kena` 1. Většina TOP forem se v milionovém korpusu reálné sinhálštiny **nevyskytuje vůbec**.
- **Nejfrekventovanější slova reálné sinhálštiny v dekódovaném textu chybí:** z TOP 100 slov Aya (`yaya` 11 894, `saha` 8 968, `dha` 6 037, `wana` 5 804, `aethi` 5 758, `athara` 5 214, `ve` 5 164, …) se jako dekódovaná forma vyskytuje jen **21 ze 100**; z TOP 1 000 jen **73 z 1 000**. Jen **10,7 % tokenů** se dekóduje na slovo z TOP 1 000 reálné sinhálštiny. Správné rozluštění běžící sinhálské prózy by muselo mít funkční slova (`saha` = a/s, `dha` = …) na špici frekvenčního žebříčku — tady jsou na špici obsahová slova (`gena` = vzít, `ula` = pramen/list, `meda` = tuk).

### 5.6 Kotva: nakšatry (V7: „5 confirmed")

| Forma | Tokenů celkem | Tokenů s významem nakšatry | Podíl |
|---|---|---|---|
| `tusa` = Puṣya #8 | 57 | 36 | **63 %** (papír tvrdí 57/57 = 100 %) |
| `kuda` = Kṛttikā #3 | 144 | 24 | **17 %** (většina: „THE-processed upward" 28, „[bad/inferior] + up/above" 25) |
| `acena` = Aśvinī #1 | 2 | 1 | 50 % |
| `alula` = Anurādhā #17 | 2 | 1 | 50 % |
| `makhea` = Māghā #10 | 11 | 1 | **9 %** (10× „self + {dict} + cow-product") |

„Potvrzené" nakšatry tedy stojí na 1–36 tokenech s daným významem z 2–144 tokenů té formy. Papír sám svůj první test (edit-distance, původně p<0,0001) **stahuje**: po length-matched kontrole je **p=0,916 — nesignifikantní** (§7.5). Zbývá jen obohacení v COSMO, které je — stejně jako u sekčního shlukování výše — z velké části zděděno z distribuce samotných EVA typů.

**Uzávěrka PHARMA f102v2** (papír: „Opener `tusa` + `kuda` v řádku 1 = stejný pár jako v COSMO"): v DB řádek 1 folia f102v2 **nezačíná** `tusa` (opener je `porshols` → `puramulasa`); `kuda` je na pozici 2 (`okody`, význam „PHARMA variant: keda") a `tusa` na pozici 5 (`oteeos`, význam „infused/decoction…"). Ani jedna z forem v tomto řádku **nenese význam nakšatry**. Tvrzení v dodaných datech neplatí.

### 5.7 Ukázkové předpisy (§9.6 papíru) vs. dodaná DB

- **f75r L44** („Ghee+senna"): DB řádek má 11 tokenů, papír 9. `geda` má v DB význam „mung bean (māṣa/mudga)… Also: closed vessel preparation", **ne** „ghee/ghṛta" jako v papíru (papír sám nejednoznačnost přiznává v §14.2). `sena` je v DB „uncertain — possibly siyana (fine grinding); needs reassessment", **ne** „senna". `eta`/`nena` z papíru jsou v DB `uta`/`lena`.
- **f112v L45** („Patient prescription"): DB: `lor` → `lara` (papír `nara`), `chdal` → `dala` = „petal" (papír „having given"), `chaiin` → `ch-ena` (papír `ch-agena`).
- **Závěr:** ukázkové tabulky v papíru **neodpovídají dodané DB** — papír je zjevně psán nad jiným (novějším/starším) stavem dat, než jaký byl zveřejněn. I v rámci autorových vlastních artefaktů je tedy čtení nekonzistentní.

### 5.8 Externí nezávislý test (Zintsov, Antique Parchments, říjen 2026)

Maksim Zintsov, *Trying to Decode the Voynich Manuscript: Pre-Registered Tests* (https://www.antiqueparchments.com/blogs/research-library/trying-to-decode-the-voynich-manuscript): „Basra 2026 (Elu-Sinhala dictionary of 8,493 words) — Dictionary has only 1,413 distinct glosses; translated text is no more coherent than random reshuffles (z 0.8–2.8). Test could detect a 30%-correct dictionary." Můj výpočet skutečných glos (1 336) tento nález replikuje v řádu; můj stratifikovaný test je nezávislou konfirmací jejich „no more coherent than random reshuffles".

## 6. Omezení mého testu

1. **Testoval jsem dodaná data (DB V4 / TSV v3), ne papír V7.** Pokud V28/V7 data existují jinde, než kde je papír uvádí, nemohl jsem je použít. GitHub repozitář je 404; zip je V4.
2. **Nezávislý lexikon je moderní romanizovaná sinhálština, ne elu 15. století.** Nízká shoda sama o sobě by hypotézu nevyvracela — rozhodující je až kombinace: nulová korelace frekvencí + absence TOP funkčních slov + nulový signál po stratifikaci. Elu tvary se od moderních liší, ale funkční slova a frekvenční profil by se lišit neměly v tomto rozsahu.
3. **Permutační test `in_sinhala` používá autorovy vlastní příznaky** (který slovník a jak byla ověřena příslušnost formy, není v DB dokumentováno). Stratifikovaný výsledek je proto spíše horní odhad síly důkazu.
4. **Turnaj 27 korpusů, Team B suite a BM formule jsem nereprodukoval** (vyžadují autorovy externí korpusy). Jejich čísla uvádím jako autorova tvrzení. Poznámka: turnajová metrika („locked-anchor", 66,67 % vs. ≤0,5 %) je jiná metrika než slovníková shoda z §4.3 (69,5 % vs. 58,5 %, poměr 1,19×) — v papíru vedle sebe stojí dvě velmi rozdílné míry téhož, bez vysvětlení, proč se liší o dva řády.
5. **Nejsem sinhálista.** Fonologické argumenty (Wickremasingheho zákony W1–W5, sh→/m/) jsem neověřoval proti primárním zdrojům; testoval jsem dekódování jako celek, ne každý fonologický krok.
6. **Neexistuje held-out test:** slovník i dekodér byly laděny na celém korpusu, takže žádná část rukopisu není „dosud nepřekládaná" ve smyslu nezávislém na ladění. Proto jsem místo held-out použil permutační a frekvenční kontroly, které ladění obcházejí.

## 7. Verdikt

**Basrova hypotéza se jako rozluštění na dodaných artefaktech nepotvrzuje.**

Co obstálo:
- Mapování EVA → dekódovaná forma je deterministická funkce (0 typů s více formami).
- Tierové rozdělení v DB souhlasí s papírem (A 11 % / B 14 % / C 36 % / D 38 %).
- Dekódovaný text je 98,9 % samohláskově finální, jak papír tvrdí.
- Práce je auditovatelná: DB s 36 633 tokeny včetně folio/řádek/pozice je skutečný, stažitelný artefakt — víc, než nabízí většina tvrzení o rozluštění.

Co neobstálo:
1. **Dekodér není reprodukovatelný:** papír neobsahuje úplnou mapovací tabulku; kód je jen v GitHub repozitáři, který je 404; dodaný zip je starší verze V4 bez dekodéru.
2. **„99,4 % matching Sinhala dictionary"** (v3) se z dodaného slovníku nedá získat žádnou operacionalizací (24,4 % typů, 50,9 % tokenů `in_dictionary=Y`).
3. **„100% coverage, 0 blanks"** (V7) neplatí pro dodanou DB (673 prázdných významů, 24 prázdných forem).
4. **Slovníkový signál je frekvenční artefakt:** po stratifikované permutaci je reálný klíč k nerozeznání od náhody (in_sinhala 71,9 % vs. 71,4 % permutovaný průměr; větný test 9,8 % vs. 9,3 %).
5. **Nezávislý sinhálský lexikon nedává signál:** Spearman ρ = 0,099 (na úrovni nejlepší náhodné permutace); TOP funkční slova reálné sinhálštiny v dekódovaném textu chybí (21/100, resp. 73/1 000); jen 10,7 % tokenů se dekóduje na slovo z TOP 1 000.
6. **Nakšatry „confirmed" nejsou potvrzeny** dodanou DB (tusa 36/57, kuda 24/144, makhea 1/11); uzávěrka f102v2 v DB neplatí; autorův vlastní edit-distance test je stažen (p=0,916).
7. **Ukázkové předpisy v papíru neodpovídají dodané DB** (f75r L44, f112v L45).
8. **74 % tokenů je tier C/D** (pravidly generováno / kontextově odvozeno) podle autorova vlastního dělení — tedy většina „překladu" je odvozena, ne doložena.

**Co to neznamená:** Neznamená to, že rukopis není sinhálsky, ani že žádná z 39 pravidel není správná. Znamená to, že **tento konkrétní důkaz pro sinhálštinu, jak je publikován a dodán, neobstojí při pokusu o vyvrácení** — a že jeho nejsilnější čísla (99,4 %, 100 %, 57/57, 95×) se při přepočtu z dodaných dat rozpadají na 50,9 %, 673 prázdných, 36/57 a 1,19×.

**Co by verdikt změnilo:** (a) znovu zveřejněný, spustitelný dekodér V17; (b) held-out test na nezávisle přepsané části korpusu (nebo na datech, která při ladění nebyla použita); (c) frekvenční shoda dekódovaného textu se skutečnou sinhálštinou (funkční slova nahoře, Spearman ρ výrazně nad stratifikovanou kontrolou); (d) odborné sinhálské filologické posouzení dekódované prózy (autor sám ho uvádí jako chybějící); (e) nakšatry a rostlinné identifikace potvrzené většinou tokenů, ne jednotlivými exempláři.

## 8. Reproducibilita — inventář

Vše v `~/workspace/voynich/`:
- Tato zpráva: `test-basra.md`
- Skript: `test_basra.py` (seed 11 pro naivní permutace; stratifikované permutace seed 23/31 v doplňkových výpočtech — výsledky jsou v `basra_ZL3b.json`)
- Výsledky: `basra_ZL3b.json`, `basra_stratified.json`
- Zdroje (staženo 10. 12. 2026): `basra_paper_v7.md` (Zenodo 20198001), `basra_decoded_vocabulary_v3.tsv` (Zenodo 18599068, 8 493 řádků), `basra_voynich_v20_corpus.db` (z `voynich_v4_release.zip`, md5 `7ab2ef3e61301c69cd4048e1e81c55cf`)
- Nezávislý korpus: Hugging Face `Miniruwan/aya_romanized_sinhala` (staženo 10. 12. 2026, 1 002 531 tokenů; soubor nebyl kopírován do workspace, je v `/tmp/basra/aya_sinhala.csv`)
- Nezávislé přepisy: `data/ZL3b-n.txt`, `data/IT2a-n.txt`
- Externí nezávislý test: Zintsov 2026, https://www.antiqueparchments.com/blogs/research-library/trying-to-decode-the-voynich-manuscript

## 9. Související stav projektu

- Marland (benátská italština): uzavřen protokolem MAR-2026-12 (`protokol-marland.md`) — 5 kotev selhalo na core klíči; plný pipeline netestovatelný.
- Basra (elu-sinhálština): uzavřeno tímto testem — viz verdikt výše.
- Otevřené směry: nezávislá kontrola výsledku o koncových `r`/`l` v Currier B (Karel); průběžný katalog hypotéz rozluštění.
