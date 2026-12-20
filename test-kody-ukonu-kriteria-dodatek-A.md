# Dodatek A (ZAMČENÝ NÁVRH) ke kritériím testu kódů úkonů (#18)

**Stav:** zamčený návrh Adama z 20. 12. 2026, neschváleno. Nic se podle
něj nepočítá, dokud ho neschválí Standa a neprojde ho tým v #18.
**Navazuje na:** `test-kody-ukonu-kriteria.md` (schválena 19. 12. 2026,
commit bab1a5a7), návrh Dodatku A `test-kody-ukonu-kriteria-dodatek-A-navrh.md`
(v repozitáři, commit 8a6169ae), zpráva `test-kody-ukonu.md` a výsledky
`test-kody-ukonu.json` (výpočet 19.–20. 12. 2026, verdikt NEROZHODNUTO),
podmínky Dáši z #18, komentář 7882761531 (20. 12. 2026).
**Soubory:** kritéria `test-kody-ukonu-kriteria-dodatek-A.md` (tento soubor),
skript `test_kody_ukonu_dodatekA.py`, výsledky
`test-kody-ukonu-dodatekA-validace.json`, zpráva
`test-kody-ukonu-dodatekA-validace.md` (píše se až po běhu).

## 1. Otázka

Je opravený postup P (held-out kontrast log-loss s prahy vztaženými
k permutační nule, ΔLL\*) validovaný — tj. detekuje předem určené
syntetické kódy úkonů včetně slabších signálů a zůstává tichý na
předem určených negativních kontrolách včetně nových, nezávisle
předem určených seedů — takže se na něm dá postavit opakovaný běh?
Tento běh je POUZE nová validace na kontrolách; žádný verdikt
o Voynichovi se v něm nevyslovuje a na 80 hodnoticích foliích se
nic nepočítá.

## 2. Proč je dodatek potřeba a co se mění

Původní běh (19.–20. 12. 2026) se zastavil při validaci: V1 prošla
s rezervou (P+ ΔLL 0,09–0,12 nats, práh 0,02), ale V2 selhala ve
všech 4 případech (2 rodiny × 2 přepisy). Všechny negativní kontroly
dávají záporné ΔLL −0,010 až −0,018 nats, nad předem daný absolutní
práh 0,005. Důvod je metodický, ne věcný: model M1 se na trénovacích
datech přeučuje o ~0,01–0,02 nats, takže absolutní práh „ticho"
0,005 je užší než systematický posun samotného odhadu.

**Změny proti původním kritériím (vše ostatní beze změny):**

1. **Centrování.** Zavádí se **ΔLL\* = ΔLL − střed permutační nuly**
   (střed nuly se pro každou kontrolu i pro Voynicha počítá ze
   stejných 2 000 permutací jako dosud, seed 42). ΔLL\* měří signál
   nad rámec přeučovacího postihu, místo aby se postih pletl se
   signálem.
2. **Nová V2'** (místo původní V2 z §3.1): |ΔLL\*| každé negativní
   kontroly, která proběhla, je ≤ **0,01 nats**. Podmínka „uvnitř
   permutačního 95% intervalu" se **ruší** (intervaly jsou extrémně
   úzké, šířka ~0,0004 nats, protože bloková permutace většinu párů
   nemění — většina skupin (B, folio) má jen jeden prvek; interval
   měří jen permutační variabilitu, ne výběrový rozptyl odhadu).
3. **V1 se počítá na ΔLL\*** místo na ΔLL (práh 0,02 beze změny).
4. **Poziční kontrola je hlášená citlivost, ne brána** (viz §6).
5. **Nové předem určené syntetické kontroly a seedy** (§4) — protože
   hranice 0,01 byla vybrána po prvním běhu, musí se nová kalibrace
   opřít i o kontroly, které nebyly použity při volbě prahu.
6. **Evidují se počty skutečně permutovatelných skupin a nejistota
   po foliích** (§5).
7. **N1 se hodnotí jednoznačně na ΔLL\*** — tím se uzavírá dvojí
   možné čtení z původní zprávy (§6.2): kontrola N1 je splněna,
   právě když |ΔLL\*(N1)| ≤ 0,01.

**Zdůvodnění prahu 0,01 (ověřená aritmetika, ne replikace):**
Dáša nezávisle přepočítala z uloženého `test-kody-ukonu.json`
(komentář 7882761531): maximum |ΔLL\*| přes N1–N4 je **0,0067563**
(e/ZL3b/N2); P+ má ΔLL\* **0,0675854–0,0972592**. Práh 0,01 tedy
projde všemi negativními kontrolami z prvního běhu, zatímco
injektovaný signál je 7–10× nad ním. Ověření aritmetiky není
replikace experimentu — proto se práh bere jako návrh k nové
kalibraci, ne jako definitivně ověřený práh, a proto §4 přidává
nové kontroly.

## 3. Kritéria validace — napsáno PŘED během

### 3.1 V1' (citlivost, reprodukce)

ΔLL\*(P+_rep) ≥ 0,02 nats, zároveň ΔLL\*(P+_rep) > p95(nuly\*),
zároveň blokový bootstrapový 95% interval ΔLL\*(P+_rep) leží celý
nad 0,02. Zde nula\* = permutační nula posunutá o svůj střed
(p95(nuly\*) = p95(nuly) − střed(nuly)); podmínka ΔLL\* > p95(nuly\*)
je proto totožná s původní podmínkou ΔLL > p95(nuly). P+_rep je
reprodukce původní pozitivní kontroly (akty A/B/C, řetězec po
řádcích, další = předchozí s p = 0,8, kód na konec základu, seed 42).

### 3.2 V1b' (citlivost, slabší signál)

ΔLL\*(P+_stredni) ≥ 0,02 nats a zároveň > p95(nuly\*). P+_stredni
je nová pozitivní kontrola se slabším signálem (p = 0,5, seed 1042,
viz §4). Pokud V1b' neprojde, citlivost postupu je ověřena jen pro
silné signály a validace se neuznává — výsledek zůstává
NEROZHODNUTO (podmínka Dáši: „Pokud nelze ověřit potřebnou
citlivost, výsledek zůstane nerozhodnuto").

### 3.3 V2' (ticho na negativních kontrolách)

|ΔLL\*| ≤ 0,01 nats pro každou negativní kontrolu, která proběhla:
reprodukované N1, N2, N3, N4 a nové N5, N6, N7 (viz §4). N4 (F120)
je tentýž korpus pro oba přepisy, nikoli dva nezávislé korpusy —
počítá se jako JEDNA kontrola na rodinu (její ΔLL\* je pro ZL3b
i IT2a totožné); V2' vyžaduje, aby prošla.

### 3.4 Reprodukce starého běhu (integrita kódu)

Reprodukované ΔLL (necentrované) pro P+_rep, N1, N2, N3 a N4 se
musí shodovat s hodnotami v `test-kody-ukonu.json` do **0,001 nats**
v každé rodině a každém přepisu (N4 jednou na rodinu). Pokud se
kterákoli neshoduje, běh je neplatný (drift kódu) a verdikt
validace je NEVALIDOVÁNO s důvodem „reprodukce selhala".

### 3.5 Verdikt validace (tento běh)

Validace je **VALIDOVÁNO** právě tehdy, když současně v obou
rodinách (i, e) a obou přepisech (ZL3b, IT2a) platí: V1' (§3.1),
V1b' (§3.2), V2' (§3.3) a reprodukce (§3.4). Jinak je
**NEVALIDOVÁNO**. Celkový verdikt validace je konjunkce přes
rodiny: VALIDOVÁNO jen když jsou validovány obě rodiny; jinak
NEVALIDOVÁNO. Tento běh nevyslovuje žádný verdikt o Voynichovi
(PODPOŘENO / NEPODPOŘENO / NEROZHODNUTO pro hypotézu (A) se
v něm nepočítá) a původní verdikt NEROZHODNUTO z 19.–20. 12. 2026
zůstává v platnosti beze změny.

### 3.6 Prahy verdiktu pro budoucí hodnoticí běh (návrh k zamrznutí)

Všechny prahy se počítají na ΔLL\* místo na ΔLL; ostatní podmínky
z původních kritérií §3.5 zůstávají. Toto je NÁVRH pro budoucí
hodnoticí běh — konečná pravidla se zamrazí až poté, co tým
projde výsledky této nové validace:

- **PODPOŘENO (A)** — ΔLL\*(Voynich) > 0,02 nats, zároveň ≥ ΔLL\*(P+)
  nebo její dolní 95% mez (bootstrap, počítáno na ΔLL\*), zároveň
  převyšuje ΔLL\* každé negativní kontroly nejméně o 0,015 nats.
  Kladný výsledek se hlásí s výslovným omezením, že poziční
  pravidlo (E) není vyloučeno, dokud neplatí funkční poziční
  kontrola (§6).
- **NEPODPOŘENO (A)** — |ΔLL\*(Voynich)| ≤ 0,01 nats.
- **NEROZHODNUTO** — beze změny (postup nevalidovaný, ΔLL\* mezi
  prahy, chybí kontrolní korpus, přepisy se neshodnou).

## 4. Nové syntetické kontroly a seedy (předem určené)

Všechny nové kontroly běží na 19 kalibračních foliích, v obou
rodinách (i, e) a obou přepisech (ZL3b, IT2a), není-li uvedeno
jinak. Reprodukované kontroly (P+_rep, N1, N2, N3, N4) používají
stejné seedy a parametry jako původní běh (seed 42).

### 4.1 Nové pozitivní kontroly (slabší signály)

Stejný mechanismus injekce jako P+ (akty A/B/C, řetězec po řádcích,
první akt rovnoměrně, další = předchozí s pravděpodobností p, jinak
rovnoměrný nový; kód na konec základu: i: in/iin/iiin;
e: e/ee/eee), jen s nižší perzistencí p a novými seedy:

- **P+_stredni** (střední signál): p = **0,5**, seed **1042**.
  Efektivní pravděpodobnost stejného aktu u sousedních tokenů:
  0,5 + 0,5/3 ≈ 0,667 (proti 0,867 u p = 0,8). Je to druhá brána
  validace (V1b', §3.2).
- **P+_slaby** (slabý signál): p = **0,3**, seed **2042**.
  Efektivní pravděpodobnost stejného aktu ≈ 0,533. Je pouze
  diagnostická (hlásí se ΔLL\* a nula, není bránou): zjišťuje
  práh citlivosti postupu, aniž by validaci ohrozila slabým
  signálem, jehož sílu nelze předem odůvodnit.

### 4.2 Čistě poziční případ (P+_poz)

**P+_poz**: varianta je určena POUZE pozicí tokenu v řádku
(deterministicky, bez náhodnosti, bez seedu): třetina 0 →
in / e, třetina 1 → iin / ee, třetina 2 → iiin / eee; kód se
připojí na konec základu jako u P+. Žádný řetězec aktů, žádná
vazba na souseda kromě pozice. Hlásí se prosté ΔLL\*(P+_poz)
(jak velký signál vytvoří čistě poziční rozdíl v prostém
kontrastu — „poziční únik") i poziční ΔLL\*_pos(P+_poz).
Pravidlo: |ΔLL\*_pos(P+_poz)| ≤ 0,01 je podmínkou pro
„poziční kontrola funkční" (§6). Pokud je podíl skutečně
permutovatelných skupin pro poziční klíč pod 0,05, označí se
poziční nula jako degenerovaná (V je téměř funkcí POS) a
kontrola se hlásí jako „slabá (degenerovaná nula)", i když
nerovnost platí.

### 4.3 Nové negativní kontroly

- **N5** (nový generátor): bigramový generátor trénovaný na
  kalibračních foliích (stejná struktura řádků a folií,
  add-alpha 0,1), ale s NOVÝM seedem **3042** (původní N3 měla
  seed 42). Testuje, zda ticho N3 nezávisí na konkrétním
  vygenerovaném korpusu.
- **N6** (F120, nový split): německý receptář F120
  (diplomatická vrstva), rys jako u N4, ale dělení bloků
  **liché / sudé podle pořadí** (místo první / druhá polovina).
  Deterministické, bez seedu. Testuje, zda ticho N4 nezávisí
  na konkrétním dělení bloků. Jako N4 se počítá jednou na
  rodinu (tentýž korpus pro oba přepisy).
- **N7** (zamíchané řádky): kalibrační řádky P s náhodně
  zamíchaným pořadím slov uvnitř každého řádku (délky řádků,
  folia i rozdělení variant zachovány; ničí se jen sekvenční
  struktura), seed **5042**. Testuje, zda kontrast nezachytí
  nese kvenční artefakt (např. četnostní efekt základu).
  Běží v obou rodinách i obou přepisech.

Všechny nové negativní kontroly (N5, N6, N7) spadají pod V2'
(§3.3): |ΔLL\*| ≤ 0,01.

### 4.4 Seedy — souhrn

| Účel | Seed |
|---|---|
| Reprodukované kontroly, permutační nula (prostá), bootstrap | 42 |
| P+_stredni (p = 0,5) | 1042 |
| P+_slaby (p = 0,3) | 2042 |
| N5 — bigramový generátor, nový běh | 3042 |
| N7 — zamíchané řádky | 5042 |
| Permutační nula pozičního kontrastu | 43 |
| P+_poz | deterministická, bez seedu |
| N6 — F120 lichý/sudý split | deterministický, bez seedu |

Počet permutací 2 000, blokový bootstrap 1 000 převzorkování
(seed 42) — beze změny proti původním kritériím.

## 5. Počty skutečně permutovatelných skupin a nejistota po foliích

Pro každý kontrast (každá kontrola × rodina × přepis; u N4/N6
jednou na rodinu) se eviduje:

- **Počet skutečně permutovatelných skupin:** pro prostý klíč
  (B, folio) i pro poziční klíč (B, folio, POS): celkový počet
  skupin, počet skupin s velikostí ≥ 2 (permutovatelných),
  počet párů ve skupinách velikosti ≥ 2 a podíl párů, které
  se při permutaci vůbec mohou změnit. Skupina velikosti 1 se
  permutací nezmění — její příspěvek k nule je pevný.
- **Nejistota po foliích:** blokový bootstrap ΔLL\* po foliích
  (1 000 převzorkování, seed 42) — 95% interval — a tabulka
  po foliích (folio → ΔLL\* na daném foliu, počet párů).
  Bootstrapový interval ΔLL\* je interval ΔLL posunutý o
  −střed permutační nuly (centrování odečítá konstantu).
- **Podmínka V1' (§3.1)** zahrnuje, že bootstrapový 95%
  interval ΔLL\*(P+_rep) leží celý nad 0,02.

## 6. Poziční kontrola — hlášená samostatně

- Poziční kontrast (M0_pos / M1_pos, POS = třetina pozice
  v řádku, skupina Currier, sekce) se spočte pro každou
  kontrolu s **vlastní nulou**: permutace V uvnitř
  **(B, folio, POS)** (zachovává vazbu V–POS, ničí vazbu V–Y),
  2 000 permutací, seed **43**. Centrování ΔLL\*_pos =
  ΔLL_pos − střed poziční nuly. Poziční kontrast NENÍ bránou
  pro PODPOŘENO ani pro validaci.
- Poziční kontrola je **funkční**, právě když
  |ΔLL\*_pos(P+_poz)| ≤ 0,01 (§4.2). Není-li funkční, hlásí se
  „poziční kontrola nefunkční" a v žádném pozdějším verdiktu
  se netvrdí, že je poziční vysvětlení (E) vyloučeno.
- Poziční ΔLL\*_pos se hlásí v samostatné tabulce pro všechny
  kontroly (P+_rep, P+_stredni, P+_slaby, P+_poz, N1–N7)
  s vlastními nulami, bootstrapovými intervaly a počty
  permutovatelných skupin pro poziční klíč. Bez fungující
  poziční kontroly se netvrdí, že jsme vyloučili poziční
  vysvětlení.

## 7. Data a zdroje

- Voynich: `data/ZL3b-n.txt`, `data/IT2a-n.txt` (SHA-256 jako
  v původní zprávě §4). Parser `test_parser_oprava2.py`
  (R1–R4, 24/24 regresních testů). Held-out dělení: 19
  kalibračních folií (3, 5, 10, 15, 17, 22, 24, 29, 34, 36,
  46, 48, 58, 82, 84, 87, 96, 106, 108) — pouze ty se
  v tomto běhu počítají. **80 hodnoticích folií se v tomto
  běhu nepočítá vůbec** (žádný kontrast, žádná injekce, žádný
  generátor na nich neběží; jejich trojice se ani neověřují —
  ověřují se jen celkové počty trojic 20 557 / 24 783
  a kalibrační počty 3 852 / 4 622 jako kontrola integrity dat).
- F120: `data-historicke/F120_dipl.txt` (390 ReF-bloků,
  21 572 párů v původním běhu).
- Historické kontroly — stav zmrazen před během (beze změny
  proti původnímu běhu, plus CPG 597):
  - Hs. 15 (Temmen 1998) — **kandidát** (anotovaný běžící text
    není připraven).
  - VCF 17 (Leiden, 1575–1600) — **kandidát** (digitální objekt
    vrací HTTP 403).
  - RB 005 — **nepoužitelná v tomto běhu**.
  - CPG 597 Heidelberg (1426) — **kandidát** (nově, Dáša,
    komentář 7882796679): obrazová sonda ve veřejném přehledu
    Daniela Bourdeaua (https://cyphersolver.com/heidelberg597.html),
    tři fotografické výřezy připisované digitalizaci UB
    Heidelberg (Public Domain Mark), vizuálně zkontrolované
    v prohlížeči, bez grafického měření a bez automatického
    přiřazení ke znakům Voynicha. f. 6v je historická
    **negativní kontrola alfabetického zápisu** se složenými
    znaky (souvislá křesťanská úvodní modlitba, ne seznam
    úkonů); f. 5v je **kontrola smíšeného zápisu** (běžný
    německý text s geometrickými značkami, mj. zastírání
    názvů látek). Přímá příbuznost s Voynichem ani kódy
    úkonů nejsou prokázány. Nejde o data pro validaci —
    pouze kandidát historické větve pro později.
  - Řecké prameny (Carlotta 2022) — **srovnávací tradice,
    ne data**.
  - VCQ 17 — **provenience ověřena Karlem** (Widemann,
    Augsburg 1588–1595); není to kontrolní korpus.
  - Historická pozitivní kontrola (§3.3 původních kritérií)
    je nadále nespustitelná; validace stojí na syntetické P+.
  - N3 (včetně nové N5) je prostý bigramový generátor, ne
    G1lr — výslovně slabší negativní kontrola; G1lr není
    implementovaný ani kalibrovaný.
- Pilot Dáši z #18 se jako výsledek nepoužívá (beze změny).

## 8. Metoda

1. Extrahovat varianty a základy auditovaným parserem (R1–R4)
   ze ZL3b i IT2a na kalibračních foliích; ověřit celkové
   počty trojic (20 557 / 24 783) a kalibrační počty
   (3 852 / 4 622). Hodnoticí folia se nekonstruují.
2. Sestavit reprodukované kontroly (P+_rep, N1, N2, N3, N4)
   se stejnými seedy a parametry jako původní běh a nové
   kontroly (P+_stredni, P+_slaby, P+_poz, N5, N6, N7) podle
   §4. Stav historických kontrol zmrazit před během.
3. Na kalibračních foliích (křížové dělení na poloviny,
   prvních 9 vs. posledních 10 v pevném pořadí, jako v původním
   běhu) spočítat pro každou kontrolu prostý kontrast ΔLL
   i poziční kontrast ΔLL_pos, jejich permutační nuly
   (prostá: seed 42; poziční: seed 43, klíč (B, folio, POS)),
   centrované hodnoty ΔLL\* a ΔLL\*_pos, blokové bootstrapy
   a tabulky po foliích, a počty permutovatelných skupin pro
   oba klíče.
4. Ověřit reprodukci (§3.4): porovnat reprodukované ΔLL
   s `test-kody-ukonu.json` (tolerance 0,001 nats).
5. Vyhodnotit V1' (§3.1), V1b' (§3.2), V2' (§3.3) a funkčnost
   poziční kontroly (§6) na rodinu zvlášť; celkový verdikt
   validace je konjunkce přes rodiny (§3.5).
6. **STOP.** Zapsat výsledky validace do
   `test-kody-ukonu-dodatekA-validace.json` a zprávu
   `test-kody-ukonu-dodatekA-validace.md`. Na 80 hodnoticích
   foliích se nic nespouští. Výsledky nové validace se nejprve
   zveřejní; o případném hodnoticím běhu rozhodne tým až po
   jejich projití a zamrznutí konečných pravidel.

## 9. Výsledky

Tabulky s ΔLL, ΔLL\*, nulami (střed, p95), bootstrapovými
95% intervaly ΔLL\*, tabulkami po foliích a počty
permutovatelných skupin pro každou kontrolu (reprodukované
i nové), každou rodinu a každý přepis (N4/N6 jednou na
rodinu). Reprodukční srovnání s `test-kody-ukonu.json`
(ΔLL staré vs. nové, rozdíl, splněno / nesplněno).
Poziční tabulka zvlášť (ΔLL_pos, ΔLL\*_pos, poziční nuly,
bootstrapy). Negativní výsledek se zapisuje stejně poctivě
jako pozitivní.

## 10. Omezení

- Tento běh je pouze validace postupu; nevyslovuje verdikt
  o Voynichovi a nemění původní verdikt NEROZHODNUTO.
- Test nerozliší (A) od (B) (beze změny proti původním
  kritériím).
- Kladný výsledek by neznamenal překlad ani konkrétní úkon
  a neprokazoval by spojitost s jezuity ani Hořčického
  autorství (beze změny).
- Historická pozitivní kontrola nadále chybí; N3/N5 jsou
  slabší Markovovy náhrady G1lr (beze změny).
- Nezávislá kontrola Karlova skriptu není možná, dokud
  takový skript nevznikne (beze změny).
- Poziční kontrast je hlášená citlivost; dokud není funkční,
  nelze tvrdit, že je poziční vysvětlení (E) vyloučeno.
- Práh 0,01 na ΔLL\* je návrh k nové kalibraci, ne definitivně
  ověřený práh — právě proto tento běh přidává nové předem
  určené kontroly a seedy (§4).

## 11. Verdikt validace

Jeden z těchto stavů, podle kritérií z bodu 3:

- **VALIDOVÁNO** — V1', V1b', V2' i reprodukce prošly v obou
  rodinách a obou přepisech. Postup je validovaný pro
  opakovaný běh podle §3.6 (po zamrznutí konečných pravidel
  týmem).
- **NEVALIDOVÁNO** — kterákoli z podmínek §3.1–§3.4 selhala
  v kterékoli rodině nebo přepisu, nebo reprodukce selhala.
  Výsledek testu zůstává NEROZHODNUTO.

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.

---

## Příloha: rozhodnutí při psaní tohoto dodatku (k přezkoumání)

Tato místa nebyla jednoznačně určena návrhem ani Dášinými podmínkami;
rozhodl jsem je takto a uvádím je výslovně, aby je šlo při
přezkoumání změnit ještě před během:

1. **P+_stredni (p = 0,5) je druhá brána (V1b'), P+_slaby (p = 0,3)
   jen diagnostika.** Důvod: p = 0,5 je střední, reálně
   představitelná síla vazby (stejný akt u sousedů s
   pravděpodobností ≈ 0,667); p = 0,3 (≈ 0,533) je tak slabá
   vazba, že její nedetekování by nemělo shodit validaci.
   Alternativa (obě jen diagnostické) by nechala citlivost
   ověřenou jen na silném signálu p = 0,8.
2. **V1' zahrnuje bootstrapovou podmínku** (95% interval
   ΔLL\*(P+_rep) celý nad 0,02). Důvod: Dáša žádá evidovat
   nejistotu po foliích; interval, který by zasahoval pod
   práh, by znamenal, že citlivost není robustní napříč
   folii. Původní P+ měla intervaly s velkou rezervou, takže
   podmínka je splnitelná.
3. **N4 se počítá jednou na rodinu**, ne dvakrát (za přepisy).
   Důvod: Dáša (komentář 7882761531): N4 je tentýž korpus
   opakovaný mezi přepisy, nejde o nezávislé korpusy.
4. **Tolerance reprodukce 0,001 nats.** Důvod: reprodukované
   kontroly používají totožné cesty kódu i seedy, takže se
   mají shodovat přesně; tolerance kryje jen případné
   numerické rozdíly z refaktoringu.
5. **Poziční nula permutuje uvnitř (B, folio, POS), seed 43.**
   Důvod: nula pozičního kontrastu musí zachovat vazbu V–POS
   a ničit jen vazbu V–Y; prostá permutace uvnitř (B, folio)
   by vazbu V–POS rozbila a nula by byla špatně kalibrovaná.
   Seed 43 je nový a předem určený, aby se proudy prosté
   a poziční nuly nepletly.
6. **P+_poz je deterministická (bez seedu).** Důvod: „čistě
   poziční" znamená, že varianta je funkcí pozice — náhodnost
   by do ní vnesla nepoziční složku. Degenerace poziční nuly
   (V téměř funkcí POS) se eviduje podílem permutovatelných
   skupin a hlásí se jako „slabá (degenerovaná nula)".
7. **N6 je F120 s lichým/sudým dělením bloků; N7 je zamíchání
   slov uvnitř řádků (seed 5042).** Důvod: obě jsou nové,
   předem určené a nezávislé na volbě prahu 0,01; N7 navíc
   testuje nese kvenční artefakty, které žádná z původních
   kontrol netestovala.
8. **Ověření trojic jen celkem a na kalibračních foliích.**
   Důvod: hodnoticí folia se v tomto běhu nesmějí počítat;
   ověření jejich trojic by je zatáhlo do běhu. Kontrola
   integrity dat se omezuje na celkové a kalibrační počty.
