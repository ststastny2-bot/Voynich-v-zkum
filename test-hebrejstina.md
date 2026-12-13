# Hebrejsko-aramejská hypotéza — test

**Datum:** 12. 12. 2026 · **Kritéria předem:** `test-hebrejstina-kriteria.md`
**Skript:** `test_hebrejstina.py` · **Výsledky:** `hebrejstina.json` · Seed 42
**Data:** `data-hebrejstina/` (Daniel, Genesis, Ezdraš, Targum Onkelos — Sefaria API;
Korán uthmání — AlQuranCloud API; italština `italian_60000.txt`;
němčina Cgm 38 `data-historicke/F001_dipl.txt`)

## Otázka

Je Voynichův rukopis hebrejština, nebo aramejština, zašifrovaná monoalfabetickou
substitucí s anagramováním uvnitř slov (Hauer & Kondrak 2016), případně
nese-li jeho souhlásková kostra aramejský substrát podle přesně publikovaného
klíče OPT9 (Gaona-Santamaría 2026)?

## Co se testovalo a co ne (fakta)

- **Hauer & Kondrak (2016), TACL 4:75–86 (recenzováno).** Princip: monoalfabetická
  substituce + anagramování uvnitř slov; hebrejština nejbližší shoda ve vzorcích
  opakování znaků napříč 380 jazyky (Bhattacharyyova vzdálenost 0,020 vs. 0,048
  druhý v pořadí). Autoři sami uvádějí: *„None of the decipherments appear to be
  syntactically correct or semantically consistent."* **Úplný klíč EVA→hebrejština
  v článku vypsán není** — dekódování prováděl algoritmus, nikoli publikovaná
  tabulka. Testovat lze proto jen statistické předpovědi, ne konkrétní dekódování.
- **Reddy & Knight (2011).** Abdžadová struktura; shoda s koránskou arabštinou
  v délkách slov. Žádný klíč.
- **Gaona-Santamaría (2026), Zenodo, duben 2026, v1.3 (nerecenzováno).**
  Klíč **OPT9 je publikován přesně** a byl aplikován přesně: SEM znaky
  {o,a,d,e,k,t,h,f,p} → {A,b,h,m,n,y,s,p,r} (`o→A, a→b, d→h, e→m, k→n, t→y,
  h→s, f→p, p→r`), čtení zprava doleva; W3 parser bere první tři SEM znaky
  tokenu. Autor sám netvrdí překlad na úrovni slov ani vět a uvádí 3/3 FAIL
  předregistrovaného Blegen testu na zadržených foliích (f103r, f88r, f68r1),
  negativní DictaBERT kalibraci (p ≈ 0,25) a u kumránské aramejské kontroly
  pouze 1,39× obohacení při porovnání stejné velikosti (oproti 4,73× u BDB).
- **Hannig (2020).** Oznámení hebrejštiny v německém článku (nerecenzováno);
  překlad f1r „The harvest of the herbs is the beginning of wisdom" podle
  druhotných zdrojů; hebraisté našli „more gibberish than grammar".
  **Žádný publikovaný klíč nebyl nalezen — netestovatelné.**
- **Jiménez Zapata (2026).** Hebrejština a aramejština statisticky
  nerozlišitelné jako nejlepší kandidáti, ale všech 19 modelů naráží na strop
  ~68 % n-gramové realističnosti a žádný nevytváří čitelný text
  (sekundární zdroj, čten pouze abstrakt).

## Metoda (stručně)

OPT9/W3: tokenizace EVA na glyfy (digrafy `ch/sh/ck` a šibenice `cth/ckh/cph/cfh`
jako jeden znak; `h` v `ch` se tedy nepočítá jako SEM znak — citlivostní varianta
s písmenkovou tokenizací viz JSON). Lexikony sestaveny **stejným postupem pro
všechny jazyky a nezávisle na Gaonovi**: slova kontrolního textu → odstranění
vokalizace → souhlásková kostra; do lexikonu jen slova, jejichž všechny
souhlásky leží v Σ9 a jejichž kostra má právě 3 souhlásky. ACBR = |lexikon| / 729.
Kontroly: 1 000 náhodných bijekcí OPT9, 1 000 náhodných lexikonů stejné velikosti,
held-out dělení folií paritou. Hebrejský lexikon používá 9-znakový podsoubor
Hypothesis A z Gaonovy tabulky 2 (waw→A, jod→b, reš→h, pe→m, tav→n, tet→y,
ajin→s, lamed→p); úplná 19-znaková mapa v publikovaných zdrojích vypsána není.

## Výsledky

### T1 — OPT9/W3 (glyph_RTL, primární varianta)

| Lexikon (velikost / ACBR) | ZL3b zásah | obohacení | IT2a zásah | obohacení |
|---|---|---|---|---|
| Aramejština (74 / 0,102) | 31,4 % (5 132/16 357) | **3,09×** | 31,3 % (5 179/16 567) | **3,08×** |
| Arabština (111 / 0,152) | 42,1 % | 2,76× | 41,8 % | 2,74× |
| Němčina (48 / 0,066) | 11,7 % | 1,78× | 11,4 % | 1,73× |
| Italština (126 / 0,173) | 8,9 % | 0,52× | 8,8 % | 0,51× |
| Hebrejština (39 / 0,054) | 1,1 % | 0,20× | 1,1 % | 0,20× |

- Nulové modely (aramejština): náhodné bijekce OPT9 — průměr 10,1 % / 9,3 %,
  p99 32,8 % / 29,0 %, **p = 0,013 (ZL3b) / 0,005 (IT2a)**; náhodné lexikony —
  průměr 10,4 % / 10,3 %, p = 0,004 / 0,004.
- Parita folií: sudá 31,5 % / lichá 31,2 % (ZL3b) — signál je v celém korpusu,
  ne vázaný na konkrétní folia.
- Směr čtení: RTL 31,4 % vs. LTR 12,1 % (aramejština); arabština RTL 42,1 %
  vs. LTR 16,2 % — směrová preference je vlastností voynichské struktury
  a Σ9, ne konkrétního lexikonu.
- Jmenované kořeny Gaony: `bnA` 2 056 tokenů (12,6 % hodnotitelných),
  `byA` 1 063, `mmn` 925, `AnA` 453, `Amn` 411, `mnA` 349, `myA` 218;
  `Asr` 0×, `msh` 0× v ZL3b i IT2a (v našich transkripcích se nevyskytují).
- **Koncentrace (klíčové metodické zjištění):** hodnotitelných tokenů je
  16 357, ale jen **253 různých trojic** z 729 možných; **top 10 trojic
  pokrývá 56,3 %** tokenů, top 63 celých 92 %. Obohacení proto rozhoduje
  hlavně to, zda lexikon obsahuje několik málo dominantních trojic
  (`bnA`, `byA`, `mmn`…) — odtud obrovský rozptyl nulových modelů
  (p99 až 33 %). Překryv lexikonů: aramejština × arabština 27/74 forem.

**Hodnocení T1 podle kritérií:** (a) obohacení ≥ 2× ✓; (b) p < 0,01 v obou
přepisech ✗ (ZL3b p = 0,013, těsně nad prahem; navíc s Monte-Carlo chybou
±0,004); (c) náhodné lexikony ✓; **(d) specifičnost ✗ — aramejština 3,09×
vs. arabština 2,76×, poměr jen 1,12× (požadováno ≥ 2×).** Signál je
semitský, ne aramejsky specifický.

### T2 — Vzory rozkladu (Hauer §3.2)

Bhattacharyyova vzdálenost Voynich–kontrola (ZL3b / IT2a):
aramejština **0,067 / 0,073** (nejbližší), arabština 0,084 / 0,090,
hebrejština 0,121 / 0,129, němčina 0,157 / 0,169, italština 0,450 / 0,442
(italština je slovník, ne běžící text — vzdálenost je tím nadhodnocená).
**Hebrejština není nejbližší a vzdálenost je > 0,10 ⇒ T2 nepodpořeno.**
Hauerovo číslo 0,020 pro hebrejštinu se na našich textech (bible/Korán
místo UDHR) nereprodukuje; nejbližší je aramejština, ale nad prahem 0,05.

### T3 — Sukhotinova samohláska / abdžad

Podíl slov obsahujících nejčastější znak: Voynich `o` **56,5 %** (ZL3b) /
57,8 % (IT2a); po jeho odstranění druhý znak stále ~50 %.
Kontroly: aramejština י 45,7 %, hebrejština י 39,1 %, arabština ل 40,1 %,
němčina `e` 35,9 %, italština `a` 72,5 %. Voynich leží **mezi** abdžadovými
kontrolami (~39–46 %) a italštinou (72,5 %); „téměř každé slovo" (≥ 90 %)
se nepotvrzuje. **Slučitelné s abdžadem jen částečně; čistému abdžadu
to spíše nenasvědčuje, ale nevyvrací ho to.**

### T4 — Alfagramová vzdálenost (Hauer §5.3)

| Korpus | dolní mez / slovo | hladové min. / slovo | očekávaná / slovo | poměr |
|---|---|---|---|---|
| Voynich ZL3b | 1,56 | 1,65 | 5,61 | **3,40** |
| Voynich IT2a | 1,65 | 1,75 | 5,69 | **3,25** |
| Hebrejština | 1,93 | 2,01 | 2,88 | 1,44 |
| Aramejština | 2,16 | 2,23 | 3,39 | 1,52 |
| Arabština | 1,57 | 1,70 | 3,35 | 1,98 |
| Němčina | 1,77 | 1,89 | 3,11 | 1,65 |
| Italština (slovník) | 10,57 | 10,67 | 14,72 | 1,38 |

Poměr > 3 splněn, ale minimální vzdálenost **není** pod polovinou hebrejské
(1,65 vs. práh 1,00). Hauerovo číslo 0,996 na EVA transkripci se
nereprodukuje. **Premisa pevného pořadí písmen ve slově je reálná a
silnější než v kterékoli kontrole, ale slabší, než uvádí Hauer.**

### T5 — Věty

Netestovatelné přímo (žádný publikovaný hebrejský klíč, žádný anagramový
dekodér v tomto testu). Podle literatury: Hauerovi autoři sami — žádné
gramaticky správné věty; Gaona — 3/3 FAIL Blegen testu, žádný překlad
netvrdí; Jiménez Zapata — žádný ze 19 modelů nečte text. Stav „žádná věta"
zůstává v platnosti.

## Verdikt podle předem stanovených kritérií

**NEPOTVRZENO** — ani hebrejská, ani aramejská varianta jako konkrétní
rozluštění.

- OPT9 dává reálný, v obou přepisech shodný statistický signál (obohacení
  ~3,1×, RTL preference, nucleus `bnA/byA/mmn`), který se ale **neliší
  od arabské kontroly (2,76×)** a jen těsně neprochází permutačním testem
  (p = 0,013 v ZL3b). Jde o **semitsky vyhlížející kostrovou statistiku**,
  ne o aramejsky specifický klíč. To souhlasí s Gaonovými vlastními
  výhradami (kumránská kontrola 1,39×, Blegen 3/3 FAIL) i s Jiménezem
  Zapatou (hebrejština/aramejština nerozlišitelné).
- Hebrejská varianta Hauera & Kondraka je na našich datech **slabší než
  aramejská**: ve vzorech rozkladu není hebrejština nejbližší (0,121 vs.
  aramejština 0,067) a s 9-znakovým podsouborem Hypothesis A dává
  obohacení jen 0,20×.
- Replikace Gaonových čísel je jen částečná: náš zásah 31,4 % vs. autorových
  41,1 %, obohacení 3,09× vs. 4,76× — stejný směr, slabší hodnota
  (jiná transkripce a tokenizace, nezávislý menší lexikon).
- Pevné pořadí písmen ve slově (T4) a směrová asymetrie RTL (T1) jsou
  reálné strukturní vlastnosti voynichštiny, které žádná kontrola
  nevysvětluje beze zbytku — samy o sobě ale jazyk neurčují.

## Interpretace (odděleně od faktů)

Fakt je jen toto: voynichský text se po projekci OPT9 chová jako
semitská souhlásková kostra (málo různých trojic, několik dominantních
„kořenů", preference čtení zprava doleva), ale tatáž projekce dává
téměř stejný výsledek pro arabštinu a pro němčinu dává 1,78×. To je
slučitelné s (a) pravým semitským substrátem, (b) obecnou statistikou
krátkých souhláskových koster v Σ9, i (c) generátorem, který souhláskové
kostry napodobuje. Test mezi (a), (b) a (c) nerozlišuje — k tomu by byl
třeba nezávislý lexikon, který OPT9 nebyl laděn (např. kumránská
aramejština, kde sám autor naměřil jen 1,39×), a gramatická věta.

## Omezení

- Lexikony jsou z běžících biblických/koránských textů (ne lemmat BDB/
  Jastrow) a z moderních, resp. starověkých, nikoli středověkých forem;
  totéž omezení má i Hauer (UDHR).
- OPT9 bylo autorem odvozeno optimalizací na témže korpusu (cirkularita
  mapování); žádná folia nejsou vůči mapování skutečně held-out.
- Hebrejský test používá jen 9-znakový podsoubor Hypothesis A; úplná
  19-znaková mapa v publikovaných zdrojích vypsána není.
- Italština je slovník, ne běžící text (nadhodnocuje T2 vzdálenost);
  němčina je diplomatický text se zkratkami.
- Gaonův Zenodo depozit s lexikony (BDB/Jastrow) nebyl 12. 12. 2026
  přístupný (HTTP 403 na stránce záznamu) — replikace proto používá
  vlastní nezávislé lexikony, což je zároveň silnější stránka testu.
- Transliterace arabštiny a kolaps digrafů `ch/sh` jsou naše volby,
  zdokumentované ve skriptu; varianta s písmenkovou tokenizací dává
  stejný obraz slabší (aramejština 2,08×, arabština 2,03×).

## Co by stav změnilo

Gramaticky správné hebrejské/aramejské věty na held-out foliích,
dekódované týmž klíčem bez dodatečného ladění, posouzené nezávislým
hebraistou/aramaistou; nebo obohacení aramejštiny ≥ 2× nad arabskou
i kumránskou kontrolou stejné velikosti při nezávislém lexikonu.
