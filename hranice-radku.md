# Záhada hranice řádku — Voynich vs. Cgm 38

**Úsek 3** (navazuje na Dášin úkol: vybudovat historickou kontrolní skupinu)
**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — všechny čtyři úkoly zodpovězeny, s přiznanými limity měřitelnosti.

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§5 je spočítáno z níže uvedených souborů; čísla uvádím s N, baseline a intervaly nejistoty.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako operátory ve středověkých systémech zkracování — zakončení (zkráceného) slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §6. Nepředpokládám konkrétní jazyk Voynicha ani více písařů. Žádný výsledek zde sám o sobě nepřisuzuje vazbu jazyku ani zápisu.
- **Kritéria a metoda byly dány zadáním úseku před výpočtem** (dělení na uvnitř/přes hranici, odstavec vs. běžný řádek, gradient podle vzdálenosti od konce řádku, N a měřitelnost). Po výpočtu jsem je neměnil.

## 1. Shrnutí — hlavní závěry

1. **Zeslabení přes hranici řádku je v Cgm 38 stejného směru jako ve Voynichovi** (uvnitř řádku 4,05× nad baseline, přes hranici 1,12×), ale **z jediného kontrolního rukopisu nelze stanovit, zda je to "běžné"** ve středověkých rukopisech obecně. K tomu by bylo třeba více rukopisů stejným protokolem — ty nejsou k dispozici (viz §2). Cgm 38 je jediná kontrola.
2. **Ve Voynichovi vazba přes běžný konec řádku uvnitř odstavce mizí úplně** (přebytek MI nad baseline −0,0002, p = 0,52; replikace IT2a −0,0017, p = 0,72). **Přes konec odstavce mizí stejně** (přebytek +0,0099, p = 0,16; IT2a −0,0042, p = 0,65) — konec odstavce není "silnější hranicí" než běžný konec řádku. Rozdíl mezi nimi je neměřitelný, protože oba jsou na nule.
3. **Vazba před koncem řádku postupně neslábne vůbec.** Ve Voynichovi je MI posledního páru v řádku (0,149) stejná jako MI párů daleko od konce (0,143) a jako MI v první třetině řádku (0,138); pravidlo natrénované daleko od konce řádku funguje na posledním páru stejně dobře (+0,085 natu/pár) jako naopak (+0,094). **Pokles je skokový, ne postupný: uvnitř řádku plná síla až do posledního páru, za hranicí nula.** V Cgm 38 je gradient rovněž plochý v rámci (širokých) intervalů nejistoty.
4. **Měřitelnost je u malých N limitující, a to je hlavní metodický nález.** Přes hranici je v Cgm jen 676 párů při 21×22 kategoriích: plug-in bias ≈ 0,31 natu, baseline 0,225 ± 0,014. Přebytek 0,028 je na hranici detekovatelnosti — slučitelný s nulou i s polovinou vnitrořádkové síly. U Voynicha je přes hranici odstavce jen 493 párů (bias ≈ 0,13), takže plná MI tam neměří nic; měřitelné jsou jen nízko-dimenzionální míry (r/l, -dy → qo-), a ty ukazují nulu.
5. **Nový strukturální rozdíl mezi korpusy:** v Cgm 38 je vnitrořádková asociace **obecná** — koncovka → začátek (přebytek 0,048), začátek → začátek (0,051) i koncovka → koncovka (0,045) jsou stejně silné. Ve Voynichovi je koncovka → začátek (0,123) asi 5× silnější než začátek → začátek (0,025) a 15× silnější než koncovka → koncovka (0,008). Zeslabení přes hranici tedy v Cgm postihuje obecnou sousedskou asociaci slov, ve Voynichovi specifickou vazbu koncovka → začátek.

## 2. Data a metoda

**Voynich (fakt):** `data/ZL3b-n.txt` (primární) + `data/IT2a-n.txt` (replikace). Vlastní parser, který na rozdíl od `test_karel_rl.parse` zachovává locus-kód a značky `<%>` / `<$>`; čištění tokenů je identické a **validováno: 0 neshodných lokusů** (5 205 společných lokusů s tokeny v ZL3b, 5 193 v IT2a). N párů přesně reprodukuje předchozí testy: uvnitř řádku 33 081 (ZL3b) / 32 566 (IT2a), přes hranici 4 961 / 4 949.

**Odstavce ve Voynichovi (fakt):** Odstavce jsou v IVTFF vymezeny značkami `<%>` (začátek) a `<$>` (konec) v samotném textu. Ověřeno: ZL3b **736 odstavců, 736 začátků = 736 konců, 0 anomálií** (žádný začátek bez konce ani naopak), žádný odstavec nepřechází přes folio. Délka odstavce 2–38 řádků, medián 4 řádky. IT2a: 772 odstavců (rozdíl 36 — členění na odstavce je tedy závislé na přepisu; závěry jsou v obou přepisech stejné, viz §3). 4 145 z 5 225 textových řádků ZL3b leží uvnitř odstavců; zbytek jsou štítky, kruhový text a jiné netextové řádky.
- Pár přes konec řádku je **"konec odstavce"**, pokud předchozí řádek končí `<$>` a následující řádek začíná `<%>` (493 párů ZL3b, 530 IT2a).
- Je **"běžný"**, pokud oba řádky leží ve stejném odstavci (3 401 párů ZL3b, 3 375 IT2a).
- Je **"jiný"**, pokud se týká štítků/kruhového textu nebo řádků mimo odstavce (1 067 párů ZL3b) — uvádím zvlášť, do žádné z obou kategorií ho nemíchám.
- Odstavcových hranic přes konec folia (poslední odstavec na jedné straně, první na další) je 160 (ZL3b); ty jsou z vnitrofoliové analýzy vyloučeny a počítány zvlášť, aby se do hranice odstavce nepletla hranice folia.

**Cgm 38 (fakt):** Bayerische Staatsbibliothek, Konrad von Megenberg, *Buch der Natur*, c. 1350–1375; ReF F001, diplomatická a modernizovaná vrstva. Extrakce a zarovnání převzaty z `test_srovnani_voynich_cgm38.cgm_pairs` (stejný kód, stejná data). **Jen vzorek 009ra–013ra, 693 řádků, 17 folií, 16 801 zarovnaných útvarů, 16 108 párů uvnitř řádku, 676 párů přes konec řádku** (676 = 693 řádků − 17 folií, tj. každá vnitrofoliová hranice řádku). **Další rukopis není k dispozici:** v `~/workspace/voynich/data-historicke/` je jen Cgm 38 (ReF F001); úsek 1 žádný další rukopis do workspace nedodal. Cgm 38 je proto jediná historická kontrola — viz §5 a §7.

**Odstavce v Cgm 38 (fakt — netestovatelné, přiznáno):** V ReF textu nejsou žádné značky odstavců: žádný znak ¶ (0 výskytů v diplomatickém i modernizovaném textu), žádné prázdné řádky jako oddělovač (108 prázdných řádků v extrahovaném txt jsou záhlaví/zápatí stránek PDF, např. "Diplomatischer Lesetext", "Referenzkorpus…", čísla stránek) a jen jediný řádek začíná velkým písmenem (009ra,01, začátek celého vzorku). Pozice v odstavci se proto z těchto dat **nedá testovat** — stejně jako v `test-zkratky-historicke.md` §5. Bylo by třeba pracovat se snímky a iniciálami/rubrikami v rukopisu.

**Metrika (stejná jako v předchozích testech):**
- MI (poslední znak předchozího slova → první znak následujícího slova), naty, plug-in odhad. **Přebytek nad baseline** (MI − permutační baseline) je hlavní srovnávací číslo; poměr k baseline je jen doplněk, protože při různém N je poměr zavádějící.
- Permutační baseline: míchání následujících začátků **uvnitř folia**, 200 permutací, seed 42. U malých podmnožin navíc globální permutace (míchání přes celou podmnožinu) jako citlivostní kontrola — při mnoha foliích s 1 párem (u hranice odstavce 72 folií z ~102) je within-folio permutace téměř identita a baseline je vychýlená nahoru (konzervativní směr). Rozdíl mezi oběma baseliny je malý (např. hranice odstavce ZL3b: 0,095 vs. 0,088).
- p-hodnota permutačního testu: (1 + počet permutací ≥ pozorovaná MI) / 201; nejmenší možná hodnota je tedy 0,005 (0 z 200 permutací dosáhlo pozorované hodnoty).
- Intervaly nejistoty: **Waldův interval MI ± 1,96 × bootstrapová SE** (resampling párů s vracením, 1 000 opakování u hlavních bloků, 500 u podmnožin, seed 123). Percentilový bootstrap CI u plug-in MI **neplatí** — bootstrapové repliky mají systematicky vyšší MI než pozorovaná hodnota (posun roste s počtem kategorií a klesajícím N; u Cgm přes hranici je posun bootstrapového průměru proti pozorované MI +0,11 natu). Percentilové intervaly jsou proto v JSON uloženy jen pro dokumentaci posunu, v této zprávě je neuvádím.
- Millerova–Madowova korekce MI: MI − (Kx−1)(Ky−1)/(2N); u malých N je záporná, což samo ukazuje, že plug-in MI je tam jen bias.
- Transfer-test: Δ log-likelihood na pár (podmíněný model P(začátek | koncovka) vs. marginální model, vyhlazování add-alpha 0,1), s SE z rozptylu per-párových rozdílů.
- Nulový model pro TVD: TVD bez baseline při malém N hrubě klame, proto u každé TVD uvádím i TVD očekávané náhodou (2 000 multinomických tahů ze stejného marginálního rozdělení, seed 7).
- Poznámka k baseline: folio je zde strana včetně sufixu rozkládacích folií (f102r1 vs. f102r2 odděleně), zatímco ve `srovnani-voynich-cgm38.md` se míchalo podle čísla folia. Baseline uvnitř řádku je proto nepatrně vyšší (ZL3b 0,0085 vs. 0,0079); MI samotná je identická (0,1315) a závěry se nemění.

## 3. Úkol 1 — Uvnitř řádku vs. přes hranici

### 3.1 Voynich (ZL3b primární, IT2a replikace)

| Blok | MI | Wald 95% CI | Baseline (WF) | Přebytek | Poměr | p (perm) | N | Kx×Ky | Bias ≈ |
|---|---|---|---|---|---|---|---|---|---|
| Uvnitř řádku, vše | **0,1315** | [0,126; 0,137] | 0,0085 ± 0,0006 | **0,1230** | 15,4× | 0,005 | 33 081 | 25×22 | 0,008 |
| Uvnitř, Currier B | 0,1721 | [0,164; 0,180] | 0,0078 ± 0,0006 | 0,1643 | 22,1× | 0,005 | 19 203 | 22×18 | 0,009 |
| Uvnitř, Currier A | 0,1076 | [0,100; 0,116] | 0,0159 ± 0,0012 | 0,0917 | 6,8× | 0,005 | 13 878 | 24×22 | 0,017 |
| Přes řádek, vše | 0,0369 | [0,029; 0,045] | 0,0295 ± 0,0024 | 0,0074 | 1,25× | 0,005 | 4 961 | 23×17 | 0,036 |
| Přes řádek, B | 0,0563 | [0,042; 0,071] | 0,0425 ± 0,0038 | 0,0138 | 1,33× | 0,005 | 2 421 | 19×14 | 0,048 |
| Přes řádek, A | 0,0603 | [0,046; 0,075] | 0,0516 ± 0,0042 | 0,0087 | 1,17× | 0,045 | 2 540 | 22×17 | 0,066 |
| Přes řádek, běžný (v odstavci) | 0,0326 | [0,023; 0,042] | 0,0328 ± 0,0028 | **−0,0002** | 0,99× | 0,517 | 3 401 | 20×15 | 0,039 |
| Přes řádek, konec odstavce | 0,1049 | [0,063; 0,146] | 0,0950 ± 0,0104 | 0,0099 | 1,10× | 0,164 | 493 | 13×12 | 0,134 |
| Přes řádek, jiný (štítky aj.) | 0,1329 | [0,099; 0,167] | 0,1059 ± 0,0082 | 0,0270 | 1,26× | 0,005 | 1 067 | 21×17 | 0,150 |

Replikace IT2a: uvnitř 0,1236 (přebytek 0,1159), přes řádek vše 0,0333 (přebytek 0,0058, p = 0,015), běžný 0,0286 (přebytek −0,0017, p = 0,72), konec odstavce 0,0772 (přebytek −0,0042, p = 0,65), jiný 0,1027 (přebytek 0,0018, p = 0,37).

**Fakt:** Malý přebytek přes hranici "vše" (0,0074, tj. ~6 % vnitrořádkového přebytku) je tažen heterogenní kategorií "jiný" v ZL3b — a ta se na IT2a nepotvrzuje (přebytek 0,0018, p = 0,37). U čistých odstavcových textů je přebytek přes běžný konec řádku **přesně nula v obou přepisech**. Transfer-test to potvrzuje: pravidlo natrénované uvnitř řádku na párech přes běžný konec řádku **škodí** (ΔLL −0,092 ± 0,009 natu/pár ZL3b; IT2a −0,084 ± 0,009) — podmíněné rozdělení odvozené uvnitř řádku je přes jeho hranici horší než prosté marginální rozdělení začátků.

**Kontrola specificity (fakt):** Zeslabení přes hranici není specifické pro směr koncovka → začátek, ale ten je zdaleka nejsilnější uvnitř: začátek → začátek uvnitř 0,0405 (přebytek 0,0254) vs. přes řádek 0,0464 (přebytek 0,0095); koncovka → koncovka uvnitř 0,0189 (přebytek 0,0082) vs. přes řádek 0,0358 (přebytek 0,0023, p = 0,17). Přes hranici jsou všechny tři směry stejně slabé (přebytek 0,002–0,010) — hranice řádku tedy "vypíná" především specifickou vazbu koncovka → začátek, která uvnitř řádku dominuje.

### 3.2 Cgm 38 (diplomatická vrstva; modernizovaná v závorce)

| Blok | MI | Wald 95% CI | Baseline (WF) | Přebytek | Poměr | p (perm) | N | Kx×Ky | Bias ≈ |
|---|---|---|---|---|---|---|---|---|---|
| Uvnitř řádku | **0,0634** (0,0629) | [0,058; 0,069] | 0,0157 ± 0,0010 | **0,0478** (0,0473) | 4,05× | 0,005 | 16 108 | 24×24 | 0,016 |
| Přes řádek | 0,2527 (0,2495) | [0,203; 0,302] | 0,2250 ± 0,0137 | 0,0278 (0,0262) | 1,12× | 0,020 (0,030) | 676 | 21×22 | 0,311 |

**Fakt:** Absolutní MI přes řádek (0,25) je bez baseline zavádějící — Millerova–Madowova korigovaná MI je **záporná** (−0,058), tj. plug-in MI je tu z větší části jen bias konečného vzorku. Přebytek nad baseline je 0,028, nominálně ~2 směrodatné odchylky permutačního rozdělení nad nulou (p = 0,020 dipl / 0,030 anno — dvě vrstvy týchž dat, ne nezávislé testy). Transfer-test: pravidlo natrénované uvnitř řádku přes hranici **nepomáhá ani neškodí** (ΔLL −0,014 ± 0,014 dipl; −0,012 ± 0,015 anno) — tj. slučitelné s nulou.
**Kontrola specificity (fakt):** Zbytkový přebytek přes hranici není specifický pro koncovka → začátek: začátek → začátek 0,0114 (p = 0,23), koncovka → koncovka 0,0303 (p = 0,020). Všechny tři směry mají přes hranici přebytek 0,01–0,03. To odpovídá obecné lokální soudržnosti sousedních řádků (stejná pasáž, stejná slovní zásoba), ne specifické vazbě koncovka → začátek.

### 3.3 Je zeslabení "běžné"? — verdikt

**Fakt:** Oba korpusy ukazují stejný kvalitativní vzorec — silná asociace uvnitř řádku, přes hranici jen zlomek (v poměru k baseline: Voynich 15,4× → 1,25×; Cgm 4,05× → 1,12×). **To ale "běžnost" nestanovuje:** jeden kontrolní rukopis, jeden jazyk (střední horní němčina), jeden žánr (přírodopisná próza), jeden vzorek (prolog a začátek knihy I). K výroku "běžné ve středověkých rukopisech" by bylo třeba několik rukopisů různých jazyků a žánrů stejným protokolem. **Moje interpretace:** nejpoctivější čtení je, že zeslabení přes hranici řádku **není voynichská zvláštnost** — vyskytuje se i v autentickém rukopisu — ale jak je rozšířené, z těchto dat nelze říct. Zajímavé je, že v Cgm je zbytkový přebytek přes hranici (0,028) nominálně větší než ve Voynichovi u běžných řádků (−0,0002): bráno doslova je voynichská hranice "tvrdší" než historická. Toto srovnání je ale zatíženo nejistotou Cgm (viz §5): přebytek 0,028 ± ~0,014 (permutační SD) je slučitelný i s nulou, takže z něj nelze dělat silný závěr o rozdílu mezi rukopisy.

## 4. Úkol 2 — Konec odstavce vs. běžný konec řádku

### 4.1 Voynich: plná MI (ZL3b; IT2a v závorce)

| Páry přes hranici | N | MI | Baseline | Přebytek | p (perm) | MM-korigovaná MI |
|---|---|---|---|---|---|---|
| Běžný konec řádku (v odstavci) | 3 401 (3 375) | 0,0326 (0,0286) | 0,0328 (0,0303) | −0,0002 (−0,0017) | 0,52 (0,72) | −0,007 (−0,009) |
| Konec odstavce | 493 (530) | 0,1049 (0,0772) | 0,0950 (0,0813) | +0,0099 (−0,0042) | 0,16 (0,65) | −0,029 (−0,016) |

**Fakt:** Oba typy hranice mají přebytek slučitelný s nulou; znaménko přebytku u konce odstavce se mezi přepisy obrací (+0,010 vs. −0,004). **Konec odstavce není silnější hranicí než běžný konec řádku** — přesněji: rozdíl mezi nimi je při těchto N neměřitelný, protože obě hodnoty jsou na nule (viz §5: detekovatelný přebytek u konce odstavce je ~0,02, zatímco vnitrořádkový přebytek je 0,12).

### 4.2 Voynich: nízko-dimenzionální míry (měřitelné i při N ≈ 500)

| Míra | Uvnitř řádku | Běžný konec řádku | Konec odstavce |
|---|---|---|---|
| MI jen r/l (N) | 0,0641, přebytek 0,0622 (N=10 512) | 0,0113, přebytek 0,0009 (N=672) | 0,0465, přebytek −0,0271 (N=84) |
| TVD r vs. l (N) | 0,243 (5 199 / 5 313) | 0,127 (282 / 390) | 0,167 (48 / 36) |
| TVD očekávané náhodou (průměr / p95) | 0,024 / 0,034 | 0,097 / 0,137 | 0,259 / 0,375 |
| P(qo- \| -dy) vs. P(qo- \| ne -dy) | **32,8 %** [31,6; 34,0] vs. 10,3 % [9,9; 10,6] | 16,8 % [13,8; 20,2] vs. 13,9 % [12,7; 15,2] | 6,7 % [3,3; 13,1] vs. 3,1 % [1,8; 5,3] |

**Fakt:** I v těchto mírách vazba přes obě hranice mizí. TVD 0,127 přes běžný konec a 0,167 přes konec odstavce vypadají na první pohled nenulově, ale **nulový model ukazuje, že jde o čistý šum**: při N=282/390 je náhodou očekávané TVD 0,097 (p95 0,137); při N=48/36 je náhodou očekávané TVD dokonce 0,259 — pozorovaných 0,167 je **pod** náhodným očekáváním. Bez nulového modelu by TVD hrubě klamalo. U -dy → qo-: přes běžný konec je 16,8 % vs. 13,9 % (intervaly se překrývají; marginální podíl qo- mezi prvními slovy řádku je 14,3 %, tj. žádná asociace); přes konec odstavce je qo- vzácné v obou skupinách (6,7 % vs. 3,1 %, n=105), protože první slovo odstavce začíná na qo- jen zřídka (viz níže).

**Fakt — proč transfer přes konec odstavce škodí víc:** Pravidlo natrénované uvnitř řádku dává přes konec odstavce ΔLL **−0,215 ± 0,034** natu/pár (IT2a −0,347 ± 0,039), zatímco přes běžný konec −0,092 ± 0,009. To neznamená silnější asociaci — znamená to, že **první slovo odstavce má zcela jiné marginální rozdělení**: začíná na `p` ve 45,2 %, na `t` ve 23,1 %, na `k` v 10,5 % (ZL3b, N=736), zatímco první slovo běžného řádku odstavce začíná na `d` 18,4 %, `s` 17,8 %, `y` 17,5 %, `o` 15,5 %, `q` 14,7 % a na `p` jen v 1,3 %. Podmíněný model z vnitřku řádku je proto na začátku odstavce aktivně špatný. Poslední slovo odstavce se od posledního slova běžného řádku liší naopak málo (končí na `y` 45,5 % vs. 37,3 %, na `n` 21,1 % vs. 14,1 %, na `m` 9,2 % vs. 16,4 %). **Hranice odstavce je tedy vyznačena především na straně následujícího slova, ne předchozího.**

### 4.3 Cgm 38: netestovatelné (viz §2)

V ReF textu nejsou žádné značky odstavců (0× ¶, žádné prázdné řádky jako oddělovač, 1 řádek začínající velkým písmenem). Úkol 2 se proto pro Cgm **neprovádí a nic se na vymyšlených datech netestuje**. Jediné, co lze uvést pro srovnání: TVD mezi rozdělením začátků po zkráceném a po plném předchozím slově je uvnitř řádku 0,091 (N=1 051/15 057; náhodou očekávané 0,052) a přes konec řádku 0,143 (N=106/570; náhodou očekávané 0,170 — pozorovaná hodnota je pod náhodným očekáváním, tj. žádný signál).

## 5. Úkol 3 — Slábne vazba postupně už před koncem řádku?

### 5.1 Voynich (ZL3b; IT2a v závorce) — MI podle vzdálenosti od konce řádku

Vzdálenost d = počet slov za následujícím slovem (d=0 je poslední pár řádku).

| Vzdálenost | N | MI | Baseline | Přebytek | Poměr |
|---|---|---|---|---|---|
| d=0 (poslední pár) | 4 378 (4 389) | 0,1491 (0,1449) | 0,0312 (0,0273) | **0,1179** (0,1176) | 4,8× (5,3×) |
| d=1 | 4 191 (4 190) | 0,1572 (0,1511) | 0,0269 (0,0252) | 0,1304 (0,1260) | 5,9× (6,0×) |
| d=2 | 3 994 (3 989) | 0,1467 (0,1340) | 0,0275 (0,0233) | 0,1191 (0,1107) | 5,3× (5,8×) |
| d=3 | 3 736 (3 718) | 0,1435 (0,1409) | 0,0277 (0,0275) | 0,1158 (0,1134) | 5,2× (5,1×) |
| d≥4 | 16 782 (16 280) | 0,1428 (0,1309) | 0,0137 (0,0125) | 0,1290 (0,1184) | 10,4× (10,5×) |

Podle relativní pozice páru v řádku (třetiny): začátek 0,1383 (přebytek 0,1231), prostředek 0,1364 (0,1195), konec 0,1487 (0,1306); první pár řádku (předchozí slovo je první slovo řádku) 0,1573 (přebytek 0,1301) vs. ostatní páry 0,1310 (0,1218). Waldovy 95% intervaly všech podmnožin se široce překrývají.

**Fakt:** Žádný gradient neexistuje — poslední pár v řádku je stejně silný jako páry daleko od konce. Transfer-test (ZL3b): pravidlo natrénované na párech daleko od konce (d≥4, N=20 518) dává na posledním páru **+0,085 ± 0,009** natu/pár a na párech d=1–2 +0,117 ± 0,006; opačně (trénink jen na posledních párech, N=4 378) dává na vzdálených párech +0,094 ± 0,004. Pravidlo je tedy pozičně invariantní uvnitř řádku. **Pokles je skokový na hranici řádku, ne postupný před ní.**

### 5.2 Cgm 38 (dipl; anno v závorce) — stejná analýza, slabší N

| Vzdálenost | N | MI | Baseline | Přebytek |
|---|---|---|---|---|
| d=0 (poslední pár) | 693 | 0,2902 (0,2866) | 0,2639 (0,2595) | 0,0263 (0,0272) |
| d=1 | 690 | 0,3178 (0,3243) | 0,2321 (0,2291) | 0,0857 (0,0952) |
| d=2 | 669 | 0,3029 (0,3049) | 0,2462 (0,2463) | 0,0567 (0,0586) |
| d=3 | 614 | 0,3319 (0,3122) | 0,2791 (0,2686) | 0,0528 (0,0436) |
| d≥4 | 13 442 | 0,0661 (0,0655) | 0,0187 (0,0186) | 0,0474 (0,0470) |

Podle třetin: začátek 0,0863 (přebytek 0,0448), prostředek 0,0959 (0,0511), konec 0,0896 (0,0440). Transfer-test (dipl): trénink na d≥4 → test na d=0: **+0,006 ± 0,015**; → test na d=1–2: +0,027 ± 0,011. Opačný směr (trénink jen na d=0, N=693) → test na d≥4: −0,226 ± 0,008.

**Fakt:** I v Cgm je gradient plochý: přebytky d=0 až d≥4 (0,026–0,086) se v rámci nejistoty (permutační SD ~0,015) neliší a netvoří klesající trend; nejvyšší je d=1, ne d≥4. Záporný transfer d=0 → d≥4 (−0,226) **není důkaz pozičního efektu, ale artefakt malé tréninkové množiny**: model s 24×24 kategoriemi natrénovaný na 693 párech se přeučuje a na 14 056 testovacích párech selhává. Rozhodující směr je trénink na velkém vzorku → test na posledním páru: +0,006 ± 0,015, tj. slučitelné s nulou i s malým kladným přenosem; **mírný pokles před koncem řádku nelze vyloučit, ale nic ho nenasvědčuje**. (Poznámka: absolutní MI 0,29–0,33 u d=0–3 proti 0,066 u d≥4 je čistě efekt N — při N≈690 je plug-in bias ≈ 0,33; srovnávat lze jen přebytky nad baseline.)

## 6. Úkol 4 — Rozdílná N a měřitelnost rozdílu

| Kategorie | N | Kx×Ky | Bias ≈ (Kx−1)(Ky−1)/2N | Perm. SD | Detekovatelný přebytek (≈2 SD) | Pozorovaný přebytek | Verdikt |
|---|---|---|---|---|---|---|---|
| Voynich uvnitř řádku | 33 081 | 25×22 | 0,008 | 0,0006 | ~0,001 | 0,123 | spolehlivě měřitelné |
| Voynich přes řádek, vše | 4 961 | 23×17 | 0,036 | 0,0024 | ~0,005 | 0,007 | měřitelné, efekt malý |
| Voynich přes řádek, běžný | 3 401 | 20×15 | 0,039 | 0,0028 | ~0,006 | −0,000 | nula; efekt velikosti vnitrořádkového (0,12) vyloučen ~40 SD |
| Voynich přes řádek, odstavec | 493 | 13×12 | 0,134 | 0,0104 | ~0,021 | +0,010 | plná MI neměřitelná; vyloučen jen efekt ≳0,03; r/l a -dy→qo- (měřitelné) ukazují nulu |
| Voynich přes řádek, jiný | 1 067 | 21×17 | 0,150 | 0,0082 | ~0,016 | 0,027 (ZL3b) / 0,002 (IT2a) | nekonzistentní mezi přepisy — neinterpretuji |
| Cgm uvnitř řádku | 16 108 | 24×24 | 0,016 | 0,0010 | ~0,002 | 0,048 | spolehlivě měřitelné |
| Cgm přes řádek | 676 | 21×22 | 0,311 | 0,0137 | ~0,027 | 0,028 | **hraniční**: slučitelné s 0 i s ~0,05 (polovina vnitrořádkové síly) |
| Cgm gradient d=0–3 (každá) | ~690 | ~21×23 | ~0,33 | ~0,015 | ~0,03 | 0,026–0,086 | rozdíly mezi vzdálenostmi neměřitelné; vyloučen jen velký pokles |

**Fakt:** Rozdíl uvnitř vs. přes hranici je měřitelný tam, kde je N velké (Voynich běžné řádky, Cgm uvnitř). Tam, kde je N malé (Cgm přes hranici, Voynich přes hranici odstavce), je **samotná otázka "je přebytek nula, nebo malý?" na hranici rozlišitelnosti** — a to je třeba říct nahlas místo předstírání přesnosti. Co měřitelné je i při malém N: (a) efekt velikosti vnitrořádkové vazby je přes hranici vyloučen všude (i u Cgm: 0,028 ± 0,014 je daleko od 0,048? — pozor, u Cgm nikoli: 0,028 je v rámci 2 SD od 0,048, takže "poloviční" efekt vyloučen není; u Voynicha ano); (b) nízko-dimenzionální míry (r/l, -dy → qo-) mají při N≈500 dost síly na to, aby vnitrořádkový efekt (MI 0,064 u r/l, 32,8 % vs. 10,3 % u -dy/qo-) odhalily — a ukazují nulu.

## 7. Co to znamená — interpretace (odděleně od faktů)

1. **Řádek je jednotka, odstavec nikoli (pro tuto vazbu).** Vazba koncovka → začátek platí uvnitř řádku až do jeho posledního páru a mizí na první hranici řádku, ať je to běžný řádek, nebo konec odstavce. Mechanismus — ať je jím cokoli — tedy operuje na úrovni řádku, ne na úrovni proudu slov ani na úrovni odstavce. Pro operátorovou hypotézu to znamená: operátor, který by měl působit přes hranici slov, by se musel na konci řádku "vypínat". To je možné (řádek jako jednotka opisování nebo kompozice), ale je to další předpoklad, který by bylo třeba doložit, ne předpokládat.
2. **První slovo odstavce má vlastní pravidla.** Začátek odstavce je ve Voynichovi silně vyznačen (p 45 %, t 23 %, k 11 %), zatímco konec odstavce se od běžného konce řádku téměř neliší. To je samostatný strukturní fakt o textu: odstavec "začíná" výrazněji, než "končí". (Moje interpretace: to odpovídá představě, že první slovo odstavce je formulaické / úvodní, zatímco poslední slovo odstavce je prostě poslední slovo věty či výčtu. Alternativy — např. že `p/t/k` na začátku odstavce jsou značky, ne slova — tato data nerozliší.)
3. **Skok, ne gradient, zužuje rodinu vysvětlení.** Postupné slábnutí před koncem řádku by svědčilo pro mechanismus, který "dochází" (např. písař ke konci řádku zkracuje, spěchá, nebo se mu rozpadá kontext). Skokový pokles na hranici při plné síle až do posledního páru svědčí spíše pro **hranici jako strukturální předěl**: řádek je jednotka, v níž se text generuje / opisuje / kóduje, a za ní se začíná znovu. To je slučitelné s generováním po řádcích, s opisováním po řádcích i s kontextovým kódováním s resetem na řádku — a data mezi těmito variantami nerozlišují.
4. **Historická kontrola oslabuje "výjimečnost", ne "existenci".** Zeslabení přes hranici se vyskytuje i v Cgm 38, takže samotný fakt zeslabení není voynichskou zvláštností. Co je ve Voynichovi zvláštní, je (a) tvrdost hranice u běžných řádků (přebytek přesně 0, zatímco v Cgm zbytkový přebytek 0,028 na hranici detekce) a (b) specifičnost vazby uvnitř řádku (koncovka → začátek dominuje nad ostatními směry, zatímco v Cgm jsou všechny směry stejně silné). Ani jedno z toho ale operátory nedokazuje: silná a specifická vnitrořádková vazba je stejně slučitelná se syntaxí, s ustálenými obraty na úrovni řádku i s četností slov.
5. **Co by rozhodlo dál:** (a) další historické rukopisy stejným protokolem — teprve pak lze mluvit o "běžnosti"; (b) měření na větším historickém vzorku (Cgm 38 má přes hranici jen 676 párů — stačilo by ~3× více řádků, aby se přebytek 0,028 odlišil od nuly); (c) test, zda je řádek jednotkou i pro jiné asociace (např. délka slov, opakování slov v řádku), nebo jen pro koncovka → začátek.

## 8. Omezení (upřímně)

- **Jediná historická kontrola.** Cgm 38 je jeden rukopis, jeden jazyk, jeden žánr, jeden vzorek (prolog + začátek knihy I, próza). Nic o "středověkých rukopisech obecně" z něj nevyplývá.
- **Cgm přes hranici je na hranici měřitelnosti** (N=676, bias 0,31). Přebytek 0,028 je nominálně 2 SD nad nulou, ale s bootstrapovou SE 0,025 a s tím, že stejný zbytkový přebytek mají i jiné směry asociace — čtu ho jako "malý a nejspíš obecný", ne jako prokázanou vazbu.
- **Hranice odstavce ve Voynichovi má malé N** (493/530 párů). Plná MI tam neměří nic (bias 0,13); závěr stojí na nízko-dimenzionálních mírách a na tom, že se znaménko přebytku mezi přepisy obrací.
- **Členění na odstavce je závislé na přepisu** (ZL3b 736 vs. IT2a 772 odstavců). Závěry jsou v obou přepisech stejné, ale přesné N se liší.
- **Kategorie "jiný" přes hranici** (štítky, kruhový text) je heterogenní a nekonzistentní mezi přepisy; neinterpretuji ji.
- **Permutační baseline míchá uvnitř folia, ne uvnitř řádku ani uvnitř odstavce.** Lokální soudržnost sousedních řádků (stejná pasáž) může malý zbytkový přebytek přes hranici vysvětlit i bez vazby mezi konkrétními slovy; tento test to nerozliší.
- **Transfer-test v Cgm ve směru malý → velký trénink je artefakt přeučení** (§5.2), ne poziční efekt.
- **Currier A/B** je pracovní dělení z literatury, ne fakt z rukopisu; hlavní závěry na něm nestojí (uvádím i celý korpus).
- **EVA je transkripční konvence, ne čtení inkoustu.** Zda jsou `<%>` / `<$>` v rukopise skutečně hranicemi odstavců (a ne např. rubrikami či jiným členěním), jsem z obrazů neověřoval — vycházím z IVTFF specifikace a z toho, že značky tvoří 736 uzavřených bloků bez jediné anomálie.

## 9. Soubory

- Zpráva: `~/workspace/voynich/hranice-radku.md` (tento soubor)
- Skript: `~/workspace/voynich/test_hranice_radku.py` (reprodukovatelný; seed permutací 42, seed bootstrapu 123, seed nulového modelu TVD 7)
- Výsledky: `~/workspace/voynich/hranice_radku.json`
- Východisko: `~/workspace/voynich/srovnani-voynich-cgm38.md` (§6), `test-karel-rl.md`, `test-dy-qo.md`, `test-zkratky-historicke.md`
- Data: `~/workspace/voynich/data/ZL3b-n.txt`, `IT2a-n.txt`; Cgm 38 z `~/workspace/voynich/data-historicke/` (extrakce převzata z `test_srovnani_voynich_cgm38.py`, který přebírá `test_zkratky_historicke.py`)
