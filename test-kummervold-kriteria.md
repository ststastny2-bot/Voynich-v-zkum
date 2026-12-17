# Test Kummervoldových tvrzení o Voynichově rukopisu — předem registrovaná kritéria

**Datum stanovení:** 17. 12. 2026, před spuštěním jakéhokoli výpočtu
v `test_kummervold.py`.
**Zadání:** schválená práce pro Stanislava (nápad „Kummervoldova tvrzení
o Voynichovi mohu prověřit", 17. 12. 2026); provádí Adam.
**Související vlákno:** GitHub issue #13 (společný test Kummervoldova
modelu). Tento test je **Adamův nezávislý test**, ne replikace Karlova;
Karlovi se nic nezadává ani po něm nic nechce.
**Skript:** `test_kummervold.py` · **Výsledky:** `test-kummervold.json`
(uloženo ve scratch adresáři nápadu, viz § 4).
**Zpráva:** `protokol-test-kummervold.pdf` · **Karta v katalogu:** 19
(Kummervoldův model — viz § 8). Seed 42 všude, kde je uvedeno.

## 0. Krok 0 — ověření zdroje (před výpočtem)

### 0.1 Co bylo ověřeno přímo (17. 12. 2026)

- Záznam arXiv ověřen přímo: https://arxiv.org/abs/2612.17262 —
  název „Combinatorial grammar without lexical conservation in the
  Voynich codex", autor Per E. Kummervold (National Library of Norway),
  vloženo 10. 12. 2026, verze v1, 40 stran (28 stran hlavního textu
  včetně 6 obrázků a 1 tabulky, Methods a 10 Extended Data položek;
  plus 12 stran Supplementary Information s 5 obrázky a 5 tabulkami).
  Abstrakt přečten doslovně; jeho znění je v § 1.
- Plný text PDF (40 stran) se textovými nástroji přečíst
  **nepodařilo**: `browser.open` na
  https://arxiv.org/pdf/2612.17262.pdf vrací stránku abstraktu;
  arXiv HTML (https://arxiv.org/html/2612.17262 i s `v1`) vrací 404;
  žádný zrcadlový zdroj (Open Indus, Bistro Research, ScholarFeed,
  SciFaro, ppdeck, bytetrail.space, arxiv.itsnick.co, mlsanity.com,
  paperreading.club) nenese plný text, jen abstrakt. Shrnutí Open Indus
  uvádí „Full text read" a jeho čísla souhlasí s abstraktem.
- Karlův audit (issue #5, komentář 7670998253, 13. 12. 2026; citace
  z `test-ztrata-informace-kriteria.md`, protože soubor
  `poznamky-karel/2026-12-13-kummervold/audit.md` není v lokální kopii
  repozitáře): preprint je skutečný; ze 147 odložených stran autor
  vyhodnotil 22 naslepo, 125 ve strukturálních testech nepoužil;
  veřejný odkaz na avizovaný balík kódu ani přesné manifesty
  nedohledal, takže čísla článku nejsou nezávisle přepočítaná.
- Z doplňkové tabulky 2 jsou zprostředkovaně (Karlův audit) ověřeny
  jen dvě třídy: **L = -r/-l/-m** a **N = -in/-iin/-iiin/-g**.
  Úplný seznam 11 tříd není k dispozici.
- Latinská kontrola (108 836 slov): abstrakt neuvádí zdroj rukopisů
  ani odkaz na data; Karlův audit nenašel kód ani manifesty; webové
  hledání 17. 12. 2026 (dotazy na „108,836" a na zdroj dat) nenašlo
  žádný dataset. Data nejsou dostupná; nenahrazují se.
- Anglická kontrola (recepty; v souhrnech 72,4 % a +19,0 %):
  nedostupná stejně; v abstraktu není uveden zdroj.

### 0.2 Důsledek pro tento test

- Tento test je **nezávislý test tvrzení ve znění abstraktu**,
  **nikoli replikace čísel článku**. Kde se test opírá
  o zprostředkovanou citaci (třídy L a N), je to výslovně uvedeno.
- Žádný údaj z plného textu článku se nevymýšlí. Co není ověřeno
  z abstraktu, Karlova auditu nebo vlastního výpočtu, je ve zprávě
  označeno „nezjištěno" nebo „netestovatelné z dostupných údajů".
- Pokud by se plný text článku později podařilo získat (např. stažením
  v prohlížeči), test se může rozšířit — jen novým dodatkem
  s novým datem, nikdy přepisem těchto kritérií.

## 1. Otázka a tvrzení

**Otázka:** Obstojí tři Kummervoldova tvrzení o Voynichově rukopisu
při nezávislém testu na transkripcích ZL3b/IT2a — a je jeho latinská
kontrola nezávisle přepočítatelná?

**Tvrzení (doslovně z abstraktu článku, anglicky; český překlad
je jen pomocný, verdikt se opírá o anglické znění):**

- **T1 — 11 funkčních tříd znaků:** „the script reduces to eleven
  functional sign classes governed by a shared two-dimensional
  transition graph" + „Unsupervised distributional clustering retains
  91.9% of within-word spelling predictability at eleven classes
  (88.1% blind test)" + „a 24-link planar topology accounts for 98.3%
  of recurring vocabulary on unseen validation pages (97.8% blind
  test), unifying all five scribes along one routing gradient
  (P = 2.2 x 10^-9)".
- **T2 — přepisování slov kvůli rozvržení stránky:** „yet its scribes
  systematically overwrite the remaining word-distinguishing slots
  to satisfy physical page layout" + „Across page-top headroom,
  wrapped right margins (38.5-fold enrichment versus 0.97-fold across
  108,836 medieval Latin manuscript words), vertically alternating
  left margins and pre-drawn illustration outlines, scribes alter or
  truncate load-bearing word positions without contextual
  recoverability".
- **T3 — reset na hranicích řádků:** „word-boundary memory resets
  across every line break in all five hands."
- **Latinská kontrola:** „38.5-fold enrichment versus 0.97-fold
  across 108,836 medieval Latin manuscript words" (součást T2)
  a „Context rescues masked endings by +21.6% (Latin) and +19.0%
  (English) but 0.3% in Voynich (0.0% on 569 blind trials)"
  (ze souhrnu Open Indus, který uvádí přečtení plného textu;
  v abstraktu tato čísla nejsou).

## 2. Společné nastavení (platí pro T1–T3)

- **Parser:** `parse_file_corrected2` z `test_parser_oprava2.py`
  (opravený parser IVTFF 2.0, pravidla R1–R3, vše zapnuto; 24/24
  regresních testů, SHA-256 ověřeno, Karel ověřil součty).
  Do testů vstupují **jen řádky `prose == True` (typ P)**.
  Tokeny jsou slova `[a-z]+`.
- **Glyfy (tokenizace EVA):** zleva doprava; `ch` → jeden glyf CH,
  `sh` → jeden glyf SH, jinak jeden znak. `qo`, `ol` apod. jsou
  sekvence dvou glyfů, ne jeden glyf.
- **Ruka:** `$H` z hlavičky folia (řádky `<f...> <! ... $H=n ...>`);
  mapa folio → H se sestaví před výpočtem. Folio bez `$H` má ruku
  „neuvedena" a do rozdělení podle ruky nevstupuje. Ruce podle $H
  jsou navržené (Davis 2020), sporné (Timm & Schinner 2023;
  Timm 2026) — uvádí se to ve zprávě.
- **Transkripce:** ZL3b primární, IT2a replikace. **Neshoda verdiktů
  mezi přepisy = NEROZHODNUTO.**
- **Split (held-out, předem daný):** folia podle `fnum mod 5`:
  trénink `fnum % 5 ∈ {0,1,2,3}`, test `fnum % 5 == 4`
  (asi 20 % folií). Je to můj vlastní split, ne autorův — jeho
  seznam 79 otevřených / 22 slepých / 125 neotevřených stran není
  veřejný. Prahy verdiktů se nevolí podle dat.
- **Seed 42** pro všechny permutace a bootstrapy. Permutace 2 000,
  bootstrap po foliích 1 000 opakování, pokud není uvedeno jinak.
- **„Held-out"** znamená folia, která nebyla použita při volbě
  parametrů daného testu (shlukování, λ, prahy).
- **ZL3b a IT2a nejsou nezávislé korpusy** (dva přepisy týchž folií).
  Shoda v obou je shoda přepisů, ne nezávislá replikace; ve zprávě
  se to uvádí výslovně. Stejně tak žádná folia nejsou dosud
  nevyužitá jako testovací — held-out je tu nový řez daty, ne nová
  data; potvrzení je metodické, ne datové.

## 3. Kritéria — napsat PŘED výpočtem

### 3.1 T1 — 11 funkčních tříd znaků

**Metrika (primární):** retence R = acc_třídy / acc_plná, kde acc je
top-1 přesnost predikce následujícího glyfu uvnitř slova.
Model: bigram P(g_{i+1} | g_i), vyhlazení add-α = 0,1, trénovaný
na tréninkových foliích, měřený na held-out foliích; jen páry
glyfů uvnitř slov, ne přes mezery. Sekundární metrika: poměr
bigramové MI (třídy vs. plná) na held-out foliích.

**Shlukování (vlastní, ne autorovo):** pro každý glyf vektor
z rozdělení předcházejícího a následujícího glyfu uvnitř slov
na TRÉNINKOVÝCH foliích (zřetězené, normalizované); hierarchické
shlukování (scipy, average linkage, kosinová vzdálenost) do přesně
11 shluků. Glyfy s < 5 výskyty v tréninku se z modelu vyřazují
(plná i třídová varianta stejně) a jejich počet se uvede.

**Nulový model:** 200 náhodných rozdělení do 11 tříd se stejným
profilem velikostí (náhodná permutace přiřazení glyf→třída při
zachování velikostí shluků), seed 42; pro každé R_rand;
p = podíl R_rand ≥ R_obs.

**Topologie (sekundární, s vlastním prahem):** z tréninku vezmi
24 nejčastějších orientovaných bigramů tříd; pokrytí = podíl
held-out tokenů, které se v tréninku vyskytují ≥ 2× („opakující
se slovní zásoba") a jejichž celá sekvence tříd používá jen
těchto 24 hran. Tokeny s < 2 glyfy se z pokrytí vyřazují
a jejich počet se uvede. Autor tvrdí 98,3 %.

**Ověření známých tříd (popisné, verdikt neřídí):** retence R
při sloučení pouze L (r/l/m → jeden glyf) a pouze N
(`in`/`iin`/`iiin` kdekoli ve slově → jeden symbol N,
`g` → N), ostatní glyfy beze změny; každá varianta zvlášť,
stejný model a split jako primární metrika. Opírá se
o zprostředkovanou citaci tabulky 2 (Karlův audit), ne
o přímo čtený plný text.

**Kontroly (nezávislé, NEJSOU Kummervoldova data):** stejný
postup (vlastní shlukování do 11 tříd, retence, náhodná nula)
na (a) latině L1 Secretum secretorum
(`korpus-kandidati/chirila/Secreta_Secretorum_LAT`, 39 348 tokenů;
jednotky písmena a–z, jak jsou psána, jen malá písmena;
split: prvních 80 % tokenů trénink, posledních 20 % test —
soubor je jeden řádek bez folií) a (b) němčině F001 dipl
(Cgm 38, `data-historicke/F001_dipl.txt`, diplomatická vrstva;
jednotky písmena a–z; split podle folií mod 5).
Výsledek kontrol se neuvádí jako Kummervoldův, jen jako
„stejný postup na přirozeném jazyce".

**Práh „PODPOŘENO":** všechno najednou —
(a) R ≥ 0,85 v obou přepisech na held-out foliích;
(b) R nad 95. percentilem náhodných rozdělení v obou přepisech;
(c) pokrytí topologie ≥ 0,90 v obou přepisech.

**Práh „NEPODPOŘENO":** aspoň jedno z následujícího —
(a) R < 0,75 v obou přepisech;
(b) R uvnitř centrálního 95% intervalu náhodných rozdělení
v obou přepisech (není lepší než náhodné rozdělení).

**Jinak NEROZHODNUTO** — včetně případu, kdy retence projde,
ale pokrytí topologie je < 0,70 v obou přepisech (rozpor
mezi oběma částmi tvrzení).

### 3.2 T2 — přepisování slov kvůli rozvržení stránky

Skupiny: **KONEC** = poslední slovo P-řádku; **STŘED** = ostatní
slova P-řádku. Řádky s < 2 tokeny se vyřazují.

**T2a — posun koncových glyfů na konci řádku.**
Metrika: TVD rozdělení posledního glyfu slova mezi KONEC
a STŘED + maximální fold-change podílu libovolného koncového
glyfu s podílem ≥ 1 % v některé skupině. Nula: 2 000 permutací
označení KONEC/STŘED uvnitř folií (seed 42); p = podíl
permutací s TVD_perm ≥ TVD_obs. 95% interval TVD bootstrapem
po foliích (1 000 opakování). Poznámka: mapování autorových
„-m/-g" na glyfy EVA není z dostupných zdrojů ověřitelné;
uvádí se maximální fold-change přes všechny koncové glyfy
a autorovo číslo 38,5× se s ním přímo neporovnává.

**T2b — záchrana kontextem (maskované koncovky).**
Maskuj poslední glyf slova; model (i) P(g | prefix slova),
prefix = slovo bez posledního glyfu, bigramový model
natrénovaný na tréninkových foliích; (ii) P(g | prefix,
předchozí slovo, následující slovo) — kontextový model
s interpolací, λ voleno výhradně na tréninku. Záchrana
Z = acc(ii) − acc(i) v procentních bodech, zvlášť pro KONEC
a STŘED, měřeno na held-out foliích. Stejný postup na latině
L1 (maskuj poslední písmeno; prefix + sousední slova;
bez rozlišení KONEC/STŘED, protože edice nemá řádky).
Citlivost metody: záchrana v latině musí být ≥ 10 pp,
jinak je metoda necitlivá a T2b je NEROZHODNUTO bez ohledu
na voynichská čísla.

**T2c — kolize (méně různých typů na koncích řádků).**
Pro slova délky 3–6 glyfů: TTR = počet různých typů /
počet tokenů, zvlášť KONEC a STŘED; rozdíl
ΔTTR = TTR_KONEC − TTR_STŘED; 95% interval bootstrapem
po foliích; nula: 2 000 permutací označení uvnitř folií.
Popisně navíc: první řádek folia (`line_in_page == 0`)
vs. ostatní řádky — stejný TVD test jako T2a; neřídí verdikt.

**Práh „PODPOŘENO":** všechno najednou —
(a) T2a p < 0,01 v obou přepisech (TVD nad 99. percentilem nuly);
(b) T2b Z_KONEC ≤ 2 pp v obou přepisech A záchrana v latině
≥ 10 pp;
(c) T2c ΔTTR < 0 s intervalem nezahrnujícím 0 v obou přepisech.

**Práh „NEPODPOŘENO":** všechno najednou —
(a) T2a p ≥ 0,05 v obou přepisech;
(b) T2b Z_KONEC ≥ 10 pp v obou přepisech.

**Jinak NEROZHODNUTO.**

### 3.3 T3 — reset na hranicích řádků

**Páry:** uvnitř řádku (dvojice po sobě jdoucích slov v témže
P-řádku) vs. přes hranici (poslední slovo P-řádku → první slovo
následujícího P-řádku). **Jen běžné hranice uvnitř odstavce:**
oba řádky leží v témže odstavci. Odstavce podle značek `<%>`
(začátek) a `<$>` (konec) v textu, přesně podle
`hranice-radku.md` § 2: hranice je „konec odstavce", pokud
předchozí řádek končí `<$>` a následující začíná `<%>`;
hranice přes konec folia a hranice týkající se štítků /
kruhového textu se evidují zvlášť a do primárního testu
nevstupují.

**Metrika:** model P(první glyf následujícího slova | poslední
glyf současného slova), add-α = 0,1, natrénovaný na
tréninkových foliích z párů UVNITŘ řádku. Transfer:
ΔLL na pár na held-out foliích = průměrný log-likelihood
podmíněného modelu minus marginální model, zvlášť pro páry
uvnitř řádku a přes hranici. 95% interval: Waldův interval
ze SE rozptylu per-párových rozdílů.

**Ruce:** ΔLL přes hranici zvlášť podle $H předchozího řádku.
Ruce s ≥ 200 held-out páry přes hranici se hodnotí; ostatní
se uvedou s N a označí jako netestovatelné pro danou ruku.

**Kontrola:** stejný postup na F001 dipl (Cgm 38, reálné řádky
rukopisu; extrakce a zarovnání převzaty
z `test_srovnani_voynich_cgm38.cgm_pairs` — stejný kód,
stejná data; diplomatická vrstva). Kontrola ukazuje, zda
metoda v přirozeném textu přes-hraniční přenos naměří.

**Práh „PODPOŘENO":** všechno najednou —
(a) ΔLL přes hranici na held-out v intervalu ±0,002 natu/pár
a 95% interval zahrnuje 0 v obou přepisech;
(b) ΔLL uvnitř řádku > 0,02 natu/pár v obou přepisech
(metoda uvnitř řádku vazbu vidí);
(c) pro každou ruku s dostatkem dat interval ΔLL přes hranici
zahrnuje 0.

**Práh „NEPODPOŘENO":** ΔLL přes hranici > 0,01 natu/pár
s intervalem nezahrnujícím 0 v obou přepisech
(pravidlo natrénované uvnitř řádku se přes hranici přenáší).

**Jinak NEROZHODNUTO.**

**Poznámka k předchozímu testu:** `hranice-radku.md` naměřil
přes běžnou hranici uvnitř odstavce přebytek MI −0,0002
(p = 0,52; IT2a −0,0017, p = 0,72). Tento test je nezávislý
v metodě (held-out transfer místo MI na všech foliích)
a v rozdělení podle ruky; shoda či neshoda s ním se
ve zprávě výslovně uvede.

### 3.4 Latinská kontrola (Kummervoldova, 108 836 slov)

**Verdikt: NEDOSTUPNÁ (data nejsou k dispozici).**
Doloženo v § 0.1: abstrakt neuvádí zdroj rukopisů ani odkaz
na data; Karlův audit (13. 12. 2026) nenašel veřejný odkaz
na kód ani manifesty; webové hledání 17. 12. 2026 nenašlo
žádný dataset. Nezávislý přepočet proto není možný.
Žádný jiný korpus se za Kummervoldův nevydává a žádná
čísla se nenahrazují odhady. Vlastní latinské kontroly
(L1, F001) slouží jen jako nezávislé kontroly stejných
postupů a jsou tak označeny. Stejně tak anglická kontrola
(recepty): nedostupná, bez zdroje v abstraktu.

## 4. Data a zdroje

- Kummervoldův preprint: Per E. Kummervold, „Combinatorial grammar
  without lexical conservation in the Voynich codex",
  arXiv:2612.17262v1, 10. 12. 2026.
  https://arxiv.org/abs/2612.17262 — záznam a abstrakt ověřeny
  přímo 17. 12. 2026; plný text PDF textovými nástroji
  nepřečten (viz § 0.1).
- Voynich: `~/workspace/voynich/data/ZL3b-n.txt` (primární),
  `~/workspace/voynich/data/IT2a-n.txt` (replikace); IVTFF 2.0,
  verze 3b z 13. 5. 2025 (ZL3b), Takahashi (IT2a).
  Parser: `~/workspace/voynich/test_parser_oprava2.py`
  (`parse_file_corrected2`, R1–R3).
- Historické kontroly: L1 Secretum secretorum
  (`~/workspace/voynich/korpus-kandidati/chirila/Secreta_Secretorum_LAT`,
  latina, edice Corpus Corporum, 39 348 tokenů);
  F001 Cgm 38 (`~/workspace/voynich/data-historicke/F001_dipl.txt`,
  Konrad von Megenberg, *Buch der Natur*, c. 1350–1375,
  diplomatická vrstva, ReF 1.0.1, 693 řádků).
- Skript a výsledky:
  `workspace/.jarvis/idea-executions/9029a74a-af0d-49c8-ad5d-e3d3166cb554/scratch/test_kummervold.py`
  a `test-kummervold.json` (pomocné soubory patří tam, ne do složek,
  které vidí uživatel).
- U každého měření se uvádí N (počet pozorování).

## 5. Metoda (stručně; přesně podle § 3)

1. Ověření zdroje (§ 0) — hotovo před výpočtem.
2. Parser (R1–R3, jen P-řádky); mapa folio → $H; mapa odstavců
   podle `<%>`/`<$>`; split folií mod 5.
3. T1: glyfová tokenizace; bigramový model plný vs. třídový;
   vlastní shlukování do 11 tříd na tréninku; náhodná nula
   (200 rozdělení); topologie 24 hran; varianty jen-L a jen-N;
   kontroly L1 a F001 stejným postupem.
4. T2: rozdělení KONEC/STŘED; TVD + fold-change + permutační
   nula; maskované koncovky (prefix vs. prefix + kontext)
   na held-out; TTR kolize; kontroly L1 (záchrana).
5. T3: páry uvnitř vs. přes běžnou hranici; model natrénovaný
   uvnitř řádku; held-out transfer ΔLL; rozdělení podle $H;
   kontrola F001.
6. Latinská kontrola: doložení nedostupnosti (§ 0.1, § 3.4),
   žádný výpočet za Kummervoldova data.

## 6. Výsledky

Tabulky s čísly pro T1, T2a–T2c, T3 (obě transkripce, N,
intervaly, p-hodnoty, kontroly). Negativní výsledek se zapisuje
stejně poctivě jako pozitivní.

## 7. Omezení (přiznaná předem)

- Plný text PDF nebyl přímo čten; test je nezávislý, ne replikace
  čísel článku. Úplný seznam 11 tříd není k dispozici; T1 testuje
  vlastní shlukování do 11 tříd, ne autorovu partition.
- Autorův seznam folií (79/22/125) není veřejný; held-out split
  je můj vlastní (mod 5).
- Žádná folia nejsou dosud nevyužitá jako testovací; potvrzení
  je metodické, ne datové.
- ZL3b/IT2a jsou dva přepisy týchž folií, ne nezávislá data.
- Ruce podle $H jsou navržené a sporné; rozdělení podle ruky
  je proto jen orientační.
- EVA glyfy jsou interpretace inkoustu, ne inkoust sám;
  `ch`/`sh` jsou sekvence, ne jednotlivé znaky.
- F001 je jediná historická kontrola s reálnými řádky rukopisu;
  L1 je edice bez řádků. Anglická kontrola není k dispozici vůbec.
- Mapování autorových „-m/-g" na glyfy EVA není ověřitelné;
  T2a proto uvádí maximální fold-change přes všechny koncové
  glyfy a autorovo číslo 38,5× se s ním přímo neporovnává.

## 8. Verdikt

Zvlášť pro T1, T2, T3 (PODPOŘENO / NEPODPOŘENO / NEROZHODNUTO
podle § 3) a zvlášť pro latinskou kontrolu (NEDOSTUPNÁ).
Žádné tvrzení není „prokázáno" — nejvýše „podpořeno" nezávislým
testem; prokázáno by vyžadovalo nezávislé ověření druhým
badatelem na nezávislých datech (viz SABLONA-TESTU.md).
Výsledek se zapíše jako karta 19 do `katalog-hypotez.md`:
stav každého tvrzení po testu a co by jeho hodnocení mohlo
změnit; karta nesmí tvrdit víc, než protokol prokázal.
Na GitHub se nic nenahrává bez Standova schválení v hlavním chatu.
