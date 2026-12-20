# Zpráva o testu: nezávislá kontrola kódů úkonů (#18)

## 1. Základní údaje

- **Název testu:** Nezávislá kontrola kódů úkonů — opakované tahy i/e
- **Datum zadání:** 19. 12. 2026
- **Datum výpočtu:** 19.–20. 12. 2026
- **Kdo test zadal / kdo ho provádí:** zadala Dáša (issue #18), Standa schválil nový směr a povolal Adama 19. 12. 2026; provádí Adam
- **Související hypotéza (karta v `katalog-hypotez.md`):** issue #18, vlákno #12 (opakované tahy); souvisí s kartou 17 (oheň — stejné skupiny e/ee/eee, jiný nárok: stupňování, ne odlišné úkony). Samostatná karta pro hypotézu kódů úkonů zatím nezapsána.
- **Soubory:** zpráva `test-kody-ukonu.md`, kritéria `test-kody-ukonu-kriteria.md`, skript `test_kody_ukonu.py`, výsledky `test-kody-ukonu.json`

## 2. Otázka

Dokáže předem stanovený postup (held-out kontrast log-loss: model s variantou proti modelu bez varianty) rozlišit korpus, v němž opakované skupiny (`in`/`iin`/`iiin`, `e`/`ee`/`eee`) kódují samostatné úkony, od korpusů, v nichž jsou tytéž skupiny běžnou morfologií, zkratkami, minimy nebo výstupem generátoru — a kam v tomto srovnání padne Voynich?

## 3. Kritéria — napsáno PŘED výpočtem

(Kritéria `test-kody-ukonu-kriteria.md`, schválena Stanislavem 19. 12. 2026 ve 23:48 CET; zde jen stručné shrnutí, plné znění je v souboru kritérií.)

- **Metrika:** ΔLL = LL(M1) − LL(M0) na held-out datech, v nats. M0 předpovídá rodinu následujícího tokenu pouze ze základu B; M1 ze základu B a varianty V.
- **Kontrolní vzorek:** P+ syntetická (injekce kódů, akty A/B/C, p = 0,8); N1 permutovaná varianta; N2 koncovka -dy (z #7 známo, že nenese informaci); N3 generátor (G1lr není implementovaný — náhradou prostý Markovův bigramový generátor, výslovně slabší kontrola); N4 německý receptář F120.
- **Dělení dat:** zmrazené dělení z #7/#8 (commit `1de290a4`): 19 kalibračních folií (3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108) a 80 hodnoticích folií. Kalibrace křížovým dělením kalibračních folií na poloviny (prvních 9 vs. posledních 10 v pevném pořadí).
- **Práh „podpořeno" (§3.5):** ΔLL(Voynich) ≥ ΔLL(P+ syntetická) nebo její dolní 95% mez, zároveň ΔLL(Voynich) > 0,02 nats, zároveň převyšuje každou negativní kontrolu nejméně o 0,015 nats, a výsledek přežije poziční kontrolu.
- **Práh „nepodpořeno" (§3.5):** ΔLL(Voynich) v rozmezí negativních kontrol (|ΔLL| ≤ 0,005 nats, uvnitř permutačních intervalů).
- **Co znamená „nerozhodnuto":** postup není validovaný (V1 nebo V2 selže); nebo ΔLL(Voynich) padne mezi negativní rozmezí a pozitivní práh; nebo chybí požadovaný kontrolní korpus; nebo se ZL3b a IT2a neshodnou.
- **Validace postupu (§3.1):** V1 — ΔLL na P+ je ≥ 0,02 nats a přesahuje 95. percentil její vlastní permutační nuly; V2 — |ΔLL| každé negativní kontroly, která proběhla, je ≤ 0,005 nats a leží uvnitř jejího permutačního 95% intervalu.
- **Semínko / počet permutací:** seed 42; 2 000 permutací (bloková permutace značek variant uvnitř téhož základu a téhož folia); blokový bootstrap ΔLL po foliích 1 000 převzorkování, seed 42.

## 4. Data a zdroje

- **Voynich:** `data/ZL3b-n.txt` (SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`), `data/IT2a-n.txt` (SHA-256 `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`). Parser `test_parser_oprava2.py` (SHA-256 `c335cb00f2edb70b13e53e27a18f4aea09a4d6c882a595cd9381cf91fa84a288`), pravidla R1–R4, 24/24 regresních testů. Počty trojic po R4 sedí přesně se zmrazenými čísly z #7/#8: ZL3b **20 557 celkem / 3 852 kalibrace / 16 705 hodnocení**, IT2a **24 783 / 4 622 / 20 161**; unie folií s čistou trojicí 99, hodnoticích 80.
- **Počty párů** (dvě po sobě jdoucí slova v témže řádku P bez bariéry mezi nimi): ZL3b kalibrace **4 999**, hodnocení **21 555**; IT2a kalibrace **5 509**, hodnocení **23 968**. Hodnoticí páry nebyly použity — výpočet se zastavil při validaci (§5 krok 3 kritérií).
- **N4 (F120):** `data-historicke/F120_dipl.txt` (Ulmer Wundarznei, diplomatická vrstva, ReF-bloky jako jednotky); **390 bloků, 21 572 párů** — dost běhů, kontrola provedena (není to N < 200).
- **Historické kontroly — stav zmrazen před výpočtem** (ověřeno 19. 12. i 20. 12. 2026):
  - Hs. 15 (Temmen 1998) — **kandidát**: edice jako PDF se otevírá (15 167 řádků textu); tabulka značek s. 72–73, obr. 2 a f. 19r nebyly proti vyobrazením v edici ověřeny (OCR text tabulku jako text nezachycuje, jde o obrázek); anotovaný běžící text pro postup P není připraven. Jako data v tomto běhu nepoužitelná.
  - VCF 17 (Leiden, 1575–1600) — **kandidát**: digitální objekt (hdl.handle.net/1887.1/item:1914032) vrací HTTP 403; obrazy nedostupné.
  - RB 005 — **nepoužitelná v tomto běhu**: vyžaduje nezávislou paleografickou kontrolu a přesnou dataci vrstvy; neprovedeno.
  - CPG 597 Heidelberg (1426) — **nedostupná**: digitální originál vrací Access Denied.
  - Řecké prameny (Carlotta 2022) — **srovnávací tradice, ne data**: žánrově a jazykově odlišná tradice; nelze na ni použít postup P.
  - VCQ 17 — **provenience ověřena Karlem** (Widemannův sborník, Augsburg 1588–1595; neplést se Strahovem DD 34). Není to kontrolní korpus pro postup P.
  - Historická pozitivní kontrola (§3.3) je tedy v tomto běhu nespustitelná; validace stojí na syntetické P+ (§3.2). Zaznamenáno jako omezení (§7).
- **Pilot Dáši z #18** (19. 12., explorační, bez auditovaného parseru) se jako výsledek nepoužívá; jeho čísla jsou jen orientační.

## 5. Metoda

Postup krok za krokem (plně ve skriptu `test_kody_ukonu.py`):

1. **Operacionalizace (pevně daná před výpočtem):** varianta V = nejdelší běh `i+n?` (rodina i) resp. `e+` (rodina e) uvnitř tokenu nebo na jeho konci; při shodě délek poslední výskyt. Třídy rodiny i: none, i, ii, iii, i4+, in, iin, iiin, in4+; rodiny e: none, e, ee, eee, e4+. Základ B = token po odstranění VŠECH běhů dané rodiny. Cíl Y = třída varianty následujícího tokenu (vpřed primárně, vzad sekundárně). Páry = dvě po sobě jdoucí slova v témže řádku P bez bariéry mezi nimi; nepřecházejí řádky ani bariéry. Segmentace auditovaným parserem (R1–R4); odkazy `@nnn;` uvnitř ligatur `{...}` barierují celý token (v ZL3b 184 výskytů, z toho 59 uvnitř `{...}`; IT2a nemá žádné `@nnn;`).
2. **Modely:** rekurzivní Jelinek-Mercerova interpolace, prior m = 10. M0: [(B,), ()]; M1: [(B,V), (B,), ()]. Poziční kontrola POS = (třetina pozice v řádku, skupina Currier, sekce) — folio je jako rys modelu příliš řídké, používá se jako jednotka permutace a blokového bootstrapu; M0_pos: [(B,POS), (POS,), ()], M1_pos: [(B,V,POS), (V,POS), (POS,), ()].
3. **Změna odhadu modelu během kalibrace (zaznamenáno před hodnoticí fází, která neběžela):** původní volbou backoffu M1 byla struktura [(B,V), (V,), ()]. Kouřové testy na kalibračních foliích ukázaly, že její permutační nula je systematicky kladná — sdružený backoff P(Y|V) nese meziskupinovou informaci (V vypovídá o B, B o Y) a je lépe odhadnutý než P(Y|B) pro řídké báze. Na kalibračních foliích ZL3b: rodina e vpřed ΔLL +0,0603 při střední hodnotě nuly +0,0435 (p95 0,0499); u P+ střed nuly +0,068 až +0,148. S takto vychýlenou nulou by předem daný absolutní práh 0,005 byl nedosažitelný i pro pravé negativní kontroly. Primárním modelem se proto stal backoff na (B,) — M1 je striktní zpřesnění M0, ΔLL měří přesně informaci V nad rámec B a permutační nula je známý přeučovací postih (interpretovatelný), nikoli sdružený efekt. Změna je jen v odhadu modelu, ne v kritériích; původní model se uvádí jako citlivost „e1" vedle. Citlivosti (jen prostý kontrast, bodové odhady): „e1" původní [(B,V), (V,), ()] m = 10; „m1" primární s m = 1; „m100" primární s m = 100. Verdikt se řídí jen primárním modelem (§3.5).
4. **P+ syntetická:** injekce kódů na kalibrační folia — akty A/B/C, řetězec po řádcích (první akt rovnoměrně, další = předchozí s p = 0,8, jinak rovnoměrný nový), kód na konec základu (i: in/iin/iiin; e: e/ee/eee).
5. **N3:** prostý Markovův (bigramový) generátor trénovaný na kalibračních foliích (stejná struktura řádků a folií), vyhlazení add-alpha 0,1. G1lr není implementovaný — náhradní kontrola je výslovně slabší (§3.4).
6. **N2:** rys F = 1, končí-li token na „dy"; základ = token bez koncového „dy".
7. **N4:** F120, jednotkou ReF-bloky; rys = maximální běh opakovaného písmene uvnitř slov (stejná operacionalizace jako u Voynicha).
8. **Validace:** křížové dělení kalibračních folií na poloviny (prvních 9 vs. posledních 10 v pevném pořadí); ΔLL se počítá na evaluační polovině, modely se trénují na druhé; výsledky se sdružují (průměr ΔLL, sdružený permutační interval jako průměr p2.5/p97.5 obou foldů, sdružený p95 jako průměr p95). Permutace 2 000, čerstvý `default_rng(42)` na běh, permutuje se V uvnitř (B, folio). Blokový bootstrap ΔLL po foliích 1 000 převzorkování, seed 42.
9. **Verdikt:** na rodinu zvlášť; celkový verdikt konjunkce (PODPOŘENO jen když obě rodiny PODPOŘENO; NEPODPOŘENO jen když obě NEPODPOŘENO; jinak NEROZHODNUTO). Rodina bez validace se nehodnotí → NEROZHODNUTO.

## 6. Výsledky

**Validace na kalibračních foliích (sdružený křížový výsledek, primární model). Hodnoticí folia nebyla použita — výpočet se zastavil při validaci podle §5 kroku 3 kritérií.**

### 6.1 Pozitivní kontrola P+ — V1 prochází ve všech 4 případech

| | i / ZL3b | i / IT2a | e / ZL3b | e / IT2a |
|---|---|---|---|---|
| ΔLL (nats) | **+0,0909** | **+0,0920** | **+0,1246** | **+0,1166** |
| permutační nula: střed / p95 | +0,0233 / 0,0330 | +0,0210 / 0,0303 | +0,0273 / 0,0383 | +0,0216 / 0,0323 |
| blokový bootstrap 95% | [0,0771; 0,1186] | [0,0783; 0,1190] | [0,1064; 0,1571] | [0,0995; 0,1475] |
| ΔLL poziční | +0,0044 | +0,0065 | +0,0042 | +0,0069 |
| ΔLL vzad | +0,0975 | +0,1001 | +0,1325 | +0,1322 |
| citlivost „e1" | +0,6384 | +0,6216 | +0,6373 | +0,6215 |
| citlivost „m1" (m=1) | +0,0853 | +0,0760 | +0,1563 | +0,1014 |
| citlivost „m100" (m=100) | −0,0100 | −0,0086 | +0,0151 | +0,0159 |
| n_eval (párů) | 4 999 | 5 509 | 4 999 | 5 509 |
| **V1 (≥ 0,02 a nad p95 nuly)** | **ano** | **ano** | **ano** | **ano** |

Postup injektovaný signál detekuje s rezervou: ΔLL 0,09–0,12 nats je 4–6× nad prahem 0,02 a nad 95. percentilem vlastní nuly; bootstrapové intervaly jsou celé nad 0,07. Citlivost je tedy dostatečná. Pozoruhodné: pod poziční kontrolou signál P+ téměř mizí (0,004–0,007) — poziční model má mnohem víc parametrů (rys (B,V,POS)), takže přeučovací postih signál pohltí; poziční kontrast je takto méně citlivý než prostý (viz §7).

### 6.2 Negativní kontroly — V2 neprochází v žádném ze 4 případů

| | i / ZL3b | i / IT2a | e / ZL3b | e / IT2a |
|---|---|---|---|---|
| **N1 — skutečná data** | | | | |
| ΔLL kalibrovaný | −0,0168 | −0,0177 | −0,0096 | −0,0127 |
| permutační nula: střed | −0,0194 | −0,0200 | −0,0040 | −0,0073 |
| permutační nula: 95% interval | [−0,0213; −0,0172] | [−0,0214; −0,0184] | [−0,0064; −0,0016] | [−0,0095; −0,0051] |
| N1 ok (střed nuly ≤ 0,005) | ne | ne | ano | ne |
| **N2 (-dy)** | | | | |
| ΔLL | −0,0167 | −0,0173 | −0,0163 | −0,0182 |
| permutační nula: 95% interval | [−0,0200; −0,0196] | [−0,0202; −0,0197] | [−0,0098; −0,0094] | [−0,0126; −0,0123] |
| ΔLL poziční | −0,0040 | −0,0046 | −0,0037 | −0,0041 |
| citlivost „e1" | −0,0080 | −0,0016 | +0,0208 | +0,0157 |
| N2 ok (|ΔLL| ≤ 0,005 a uvnitř intervalu) | ne | ne | ne | ne |
| **N3 (bigramový generátor)** | | | | |
| ΔLL | −0,0104 | −0,0097 | −0,0139 | −0,0152 |
| permutační nula: 95% interval | [−0,0143; −0,0140] | [−0,0137; −0,0124] | [−0,0201; −0,0181] | [−0,0202; −0,0186] |
| ΔLL poziční | −0,0010 | −0,0008 | −0,0014 | −0,0006 |
| citlivost „e1" | −0,0095 | −0,0014 | +0,0016 | −0,0005 |
| N3 ok | ne | ne | ne | ne |
| **N4 (F120)** | | | | |
| ΔLL | −0,0127 | −0,0127 | −0,0027 | −0,0027 |
| permutační nula: 95% interval | [−0,0127; −0,0125] | [−0,0127; −0,0125] | [−0,0027; −0,0025] | [−0,0027; −0,0025] |
| ΔLL poziční | −0,0106 | −0,0106 | −0,0013 | −0,0013 |
| citlivost „e1" | −0,0014 | −0,0014 | −0,0007 | −0,0007 |
| N4 ok | ne | ne | ano | ano |
| **V2 celkem** | **ne** | **ne** | **ne** | **ne** |

(N4 je tentýž korpus F120 pro obě transkripce, proto jsou čísla shodná; n_eval = 21 572 párů, 390 ReF-bloků.)

Všechny negativní kontroly dávají **záporné** ΔLL v rozmezí −0,010 až −0,018 nats — to je přeučovací postih: model M1 má navíc úroveň (B,V), jejíž parametry se na trénovacích datech přeučí a na held-out datech stojí M1 o ~0,01–0,02 nats hůř než M0. Předem daný absolutní práh 0,005 je užší než tento systematický posun odhadu, takže V2 s tímto odhadem projít nemůže. Pozorovaná ΔLL negativních kontrol přitom leží blízko středu své permutační nuly — do ±0,007 nats ve všech případech (většinou těsně nad ním, méně záporně; u N2 rodiny e těsně pod ním) — tedy v pásmu, které odpovídá „žádný signál nad rámec nuly". Kontrola V2 ale selhává ze dvou důvodů: zaprvé |ΔLL| > 0,005 (absolutní práh), zadruhé pozorovaná hodnota leží mimo velmi úzký permutační interval (šířka ~0,0004 nats; permutace totiž většinu párů nemění, protože většina skupin (B, folio) má jen jeden prvek, takže permutační rozptyl je mnohem menší než výběrový rozptyl odhadu). Výjimkou je jen N4 rodiny e (−0,0027, uvnitř intervalu i pod prahem).

**Poznámka k N1:** kontrola N1 je v implementaci hodnocena podle středu permutační nuly (|střed| ≤ 0,005), jak odpovídá znění V2 pro N1. Při přísnějším čtení — pozorované ΔLL skutečných dat (|ΔLL| ≤ 0,005 a uvnitř intervalu) — by N1 neprošla v žádném ze 4 případů (ΔLL −0,010 až −0,018, vesměs mimo interval). Na celkovém výsledku V2 to nic nemění: N2 a N3 neprocházejí v žádném případě při žádném čtení.

### 6.3 Skutečná data (kalibrační folia) — věcný obraz

ΔLL skutečných voynichských dat na kalibračních foliích (N1, „dll_calibrovany"): rodina i −0,0168 (ZL3b) / −0,0177 (IT2a) při středu nuly −0,0194 / −0,0200; rodina e −0,0096 / −0,0127 při středu nuly −0,0040 / −0,0073. **Skutečná data tedy leží u své permutační nuly v obou rodinách a obou přepisech** — to je obraz, který se čeká, když varianta o sousedech nad rámec základu informaci nenese. Není to však formální NEPODPOŘENO: formální kritérium (V2) nebylo splněno a hodnoticí folia nebyla spočtena, takže se podle §3.5 nedá vyslovit ani NEPODPOŘENO.

### 6.4 Hodnocení na 80 foliích

**Nespočteno.** Podle §5 kroku 3 kritérií se výpočet zastavil při neprojití validace; ΔLL Voynicha na hodnoticích foliích (ZL3b 21 555 párů, IT2a 23 968 párů) nebylo spočteno.

## 7. Omezení

- **Test není validovaný, a to z metodického, ne věcného důvodu.** V1 prochází s rezervou (postup injektované kódy detekuje), ale V2 selhává, protože přeučovací postih odhadu ΔLL (~0,01–0,02 nats) je větší než předem daný absolutní práh 0,005. Práh „ticho" je užší než systematický posun odhadu. To je vlastnost odhadu, ne vlastnost dat — skutečná data leží u své nuly (§6.3).
- **Permutační intervaly jsou extrémně úzké** (šířka ~0,0004 nats u N2/N3), protože bloková permutace většinu párů nemění (skupiny (B, folio) jsou většinou jednoprvkové). Kontrola „uvnitř intervalu" je proto mnohem přísnější, než by odpovídalo výběrovému rozptylu odhadu ΔLL (bootstrapový interval P+ má šířku ~0,04 nats). Permutační nula měří jen permutační variabilitu, ne výběrovou.
- **Poziční kontrast je méně citlivý než prostý:** signál P+ pod ním téměř mizí (0,004–0,007 proti 0,09–0,12), protože model s rysem (B,V,POS) má mnohem víc parametrů a větší přeučovací postih. Kdyby postup validaci prošel, poziční kontrola by byla pro kladný výsledek tvrdým sítem.
- **Test nerozliší (A) od (B):** parametrický kód (množství, doba) by nesl informaci stejně jako kód úkonu. Rozlišení (A) vs. (B) vyžaduje jiný test a zůstává otevřené.
- **Kladný výsledek by neznamenal překlad ani konkrétní úkon** a neprokazoval by spojitost s jezuity ani Hořčického autorství.
- **Historická pozitivní kontrola (§3.3) v tomto běhu nespustitelná** — Hs. 15 i VCF 17 jsou jen kandidáti (§4). Validace stojí na syntetické P+.
- **N3 je prostý bigramový generátor, ne G1lr** — výslovně slabší negativní kontrola (§3.4); G1lr není implementovaný ani kalibrovaný.
- **N1 má v kritériích dvojí možné čtení** (střed nuly vs. pozorované ΔLL) — viz poznámka v §6.2. Verdikt tím není dotčen.
- **Nezávislá kontrola Karlova skriptu** není možná, dokud takový skript nevznikne (Karel sekvenční test v #18 nepřevzal).

## 8. Verdikt

**NEROZHODNUTO** — pro obě rodiny (i i e) i celkově.

Důvod podle §3.5 a §5 kroku 3 kritérií: postup P není validovaný — V1 prošla (P+ detekována, ΔLL 0,09–0,12 nats), ale V2 selhala v obou rodinách a obou přepisech (negativní kontroly |ΔLL| 0,010–0,018 nats, nad prahem 0,005). Výpočet se proto zastavil před hodnoticími folii; ΔLL Voynicha na 80 foliích nebylo spočteno a nelze vyslovit ani PODPOŘENO, ani NEPODPOŘENO.

Věcný nález vedle formálního verdiktu: na kalibračních foliích leží ΔLL skutečných dat u své permutační nuly v obou rodinách (rodina i −0,017 proti nule −0,019 až −0,020; rodina e −0,010/−0,013 proti nule −0,004/−0,007) — to je obraz odpovídající „varianta informaci o sousedech nenese". Aby se tento obraz mohl proměnit ve formální verdikt, potřebuje test revizi: prahy vztažené k nule (např. ΔLL minus střed permutační nuly) nebo odhad s menším přeučovacím postihem — a tu revizi je třeba zapsat do kritérií před dalším během, ne po něm.

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.** Prokázáno znamená: stejný postup na nezávislých datech (held-out folia) dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno". Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.
