# Hebrejsko-aramejská hypotéza — předem stanovená kritéria

**Datum stanovení:** 12. 12. 2026, před spuštěním výpočtů v `test_hebrejstina.py`.
**Zdroje hypotézy (čteno 12. 12. 2026):**
- Hauer & Kondrak (2016), „Decoding Anagrammed Texts Written in an Unknown Language and Script",
  *Transactions of the ACL* 4:75–86, https://aclanthology.org/Q16-1006.pdf
  (recenzováno; princip: monoalfabetická substituce + anagramování uvnitř slov;
  hebrejština nejbližší shoda ve vzorcích opakování znaků napříč 380 jazyky,
  Bhattacharyyova vzdálenost 0,020 vs. 0,048 druhý v pořadí — malajština;
  autoři sami: žádné gramaticky správné ani sémanticky konzistentní hebrejské věty
  nevznikly; **úplný klíč EVA→hebrejština v článku vypsán není** — dekódování
  prováděl algoritmus, nikoli publikovaná tabulka).
- Reddy & Knight (2011), „What we know about the Voynich manuscript", ACL-HLT Workshop,
  s. 78–86 (abdžadová struktura; shoda s koránskou arabštinou v délkách slov).
- Gaona-Santamaría (2026), „A Two-Stream Cipher Model for the Voynich Manuscript:
  Statistical Evidence for an Aramaic Consonantal Substrate", Zenodo, duben 2026, v1.3,
  https://zenodo.org/records/19977305 (nerecenzováno; **klíč OPT9 je publikován přesně**,
  viz níže; autor sám netvrdí překlad na úrovni slov ani vět a uvádí 3/3 FAIL
  předregistrovaného Blegen testu na zadržených foliích).
- Hannig (2020): oznámení hebrejštiny v německém článku (nerecenzováno); **žádný
  publikovaný klíč ani recenzované rozluštění nebylo nalezeno** — netestovatelné,
  viz zpráva.
- Jiménez Zapata (2026), „Computational Analysis of the Voynich Manuscript…" (GitHub):
  hebrejština a aramejština statisticky nerozlišitelné jako nejlepší kandidáti,
  ale všech 19 modelů naráží na strop ~68 % n-gramové realističnosti a žádný
  nevytváří čitelný text (sekundární zdroj, čten pouze abstrakt).

## Testované klíče a jejich přesné znění

**OPT9 (Gaona 2026, §4.2, tabulka 9)** — bijekce EVA→aramejské souhlásky, čtení
SEM proudu zprava doleva (RTL):
`o→A, a→b, d→h, e→m, k→n, t→y, h→s, f→p, p→r`, kde Σ9 = {A,b,h,m,n,y,s,p,r}.
SEM znaky: {o,a,d,e,k,t,h,f,p}; STR znaky: {y,l,m,r,s,q,c,g,n,ch,sh,ck,i}.
W3 parser: z tokenu se vezmou SEM znaky v pořadí zprava doleva, první tři tvoří
trojici; token s méně než 3 SEM znaky není hodnotitelný. Zásah = trojice je
v lexikonu tří-souhláskových koster.

**Hauer & Kondrak:** žádný vypsaný klíč — testují se pouze statistické předpovědi
(vzorce rozkladu, alfagramová vzdálenost), nikoli konkrétní dekódování.

## Data a jednotky

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako předchozí testy
  (`test_alternativni_vysvetleni.py`): řádky `<f…>`, odstranění `<…>`, `{…}`,
  `[...]`, `@…;`, `! % $,`, dělení na `.` a mezery, pouze tokeny `[a-z]+`.
  Digrafy `ch`/`sh` se pro OPT9/SEM počítají jako STR (podle Gaony), pro
  alfagramový test jako dva znaky (citlivostní varianta s kolapsem viz skript).
- Lexikony (nezávislé na Gaonovi; sestaveny stejným postupem pro všechny jazyky):
  aramejština = biblická aramejština, Daniel 2–7 + Ezdráš 4–6 (Sefaria API,
  `lang=he`); hebrejština = Genesis (Sefaria API); arabština = koránský text
  (Tanzil, uthmání); italština = `italian_60000.txt` (místní); němčina = Cgm 38
  diplomatický text (místní, `data-historicke/F001_dipl.txt`).
  Postup: text → slova → odstranění vokalizace/diakritiky → souhlásková kostra;
  do lexikonu patří jen slova, jejichž všechny souhlásky leží v Σ9
  (aramejština/hebrejština: {A,b,h,m,n,y,s,p,r}; arabština po transliteraci;
  italština/němčina: souhlásky po odstranění samohlásek, jen {b,h,m,n,p,r,s})
  a jejichž kostra má právě 3 souhlásky. ACBR = |lexikon| / 729.
- Held-out: folia dělena paritou čísla folia; lexikony jsou externí, na
  Voynichovi neladěné — **samotné OPT9 ale bylo autorem odvozeno optimalizací
  na celém korpusu proti BDB/Jastrow**, takže žádná folia nejsou vůči mapování
  skutečně held-out. To je přiznané omezení, ne chyba testu.

## Testy a kritéria (stanovená předem, nemění se zpětně)

**T1 — OPT9/W3, aramejština (primární).** Míra: W3 zásah (podíl hodnotitelných
tokenů, jejichž trojice je v aramejském lexikonu) a obohacení = zásah / ACBR.
- (a) obohacení ≥ 2× v obou přepisech;
- (b) zásah nad 99. percentilem 1 000 náhodných bijekcí OPT9 (permutace
  výstupních písmen), p < 0,01 v obou přepisech;
- (c) zásah nad 99. percentilem 1 000 náhodných lexikonů stejné velikosti
  (losovaných z 729 trojic), p < 0,01 v obou přepisech;
- (d) specifičnost: obohacení aramejštiny ≥ 2× obohacení nejlepšího
  kontrolního lexikonu (hebrejština, arabština, italština, němčina) v obou
  přepisech.
- **Podpořeno** jen při splnění (a)–(d) v obou přepisech. Splněno (a)–(c),
  ale ne (d) ⇒ signál je obecný artefakt Σ9-koster, ne aramejský ⇒ hypotéza
  **oslabena**. Nesplněno (a) nebo (b) nebo (c) ⇒ **nepotvrzeno**.

**T2 — Hauer: vzorce rozkladu (decomposition patterns).** Bhattacharyyova
vzdálenost distribuce vzorců rozkladu Voynicha od každého kontrolního textu.
- **Podpořeno**, jen když je hebrejština nejbližší ze všech kontrol
  a vzdálenost < 0,05 v obou přepisech (Hauer uvádí 0,020 vs. 0,048).
- Hebrejština není nejbližší, nebo vzdálenost > 0,10 ⇒ **nepodpořeno**.

**T3 — Sukhotinova samohláska / abdžad (Bowern & Lindemann 2021, §2.2).**
Míra: podíl slov obsahujících nejčastější znak podle počtu slov, v němž se
vyskytuje (tzv. Sukhotinova samohláska), a totéž po jejím odstranění.
- Pokrytí ≥ 0,90 (jako samohláska v abecedě) ⇒ abdžadové čtení **oslabeno**.
- Pokrytí v rozmezí abdžadových kontrol (hebrejština/aramejština/arabština)
  a zřetelně pod abecedními kontrolami ⇒ **slučitelné s abdžadem** (není to
  důkaz jazyka, jen struktury).

**T4 — Alfagramová vzdálenost (Hauer §5.3).** Dolní mez a hladový odhad
minimální alfagramové vzdálenosti na 10 000 tokenech; poměr
očekávaná/minimální.
- Poměr > 3 a minimální vzdálenost < polovina hebrejské ⇒ premisa
  anagramování **podpořena**.
- Poměr < 2 nebo minimální vzdálenost na úrovni hebrejštiny ⇒ premisa
  **oslabena**.

**T5 — Věty.** Hauerovi autoři sami uvádějí, že žádné gramaticky správné věty
nevznikly; Gaona netvrdí překlad a jeho Blegen test 3/3 FAIL. Náš test nemá
anagramový dekodér ani publikovaný hebrejský klíč, takže T5 je **netestovatelný
přímo** a hodnotí se pouze podle literatury: pokud by OPT9 + anagramování
na held-out foliích dalo gramatickou větu bez dodatečných oprav, bylo by to
podpořeno; jinak zůstává stav „žádná věta" v platnosti.

## Verdikt

- **Potvrzeno:** pouze T1 (a)–(d) i T2 podpořeny v obou přepisech.
- **Nepotvrzeno:** T1 nesplňuje (a), (b) nebo (c), nebo T2 nepodpořeno,
  a současně T1 (d) selhává (aramejština ≈ kontroly).
- **Neověřeno / nepodpořeno:** T1 (a)–(c) splněno, ale (d) ne; nebo T5
  netestovatelné a ostatní testy smíšené — stav se nemění z „neověřeno /
  nepodpořeno" na „potvrzeno" ani na „vyvráceno".
- Test nerozlišuje: semitský substrát vs. obecnou Σ9-kostrovou statistiku
  (to řeší až T1(d) a kontrola kumránské aramejštiny v literatuře);
  jazyk vs. mechanický generátor s abdžadovou strukturou; hebrejštinu vs.
  aramejštinu (Jiménez Zapata: nerozlišitelné).

## Omezení přiznaná předem

- Lexikony jsou moderní/biblické texty, ne středověká hebrejština/aramejština
  15. století; stejné omezení má i Hauer (UDHR).
- OPT9 bylo laděno na korpusu, který testujeme (cirkularita mapování).
- Lexikon z běžícího textu (ne lemmat) je aproximace BDB/Jastrow lemmat.
- Transliterace arabštiny a kolaps digrafů jsou naše volby, zdokumentované
  ve skriptu.
