# Nezávislé zpochybnění „Karlova výsledku" — koncovka r/l v Currier B

**Datum:** 10. 12. 2026
**Zpracoval:** Atlas (nezávisle, bez Karlových dat a kódu)
**Status:** Jádro tvrzení se vyvrátit nepodařilo — ale tvrzení je potřeba přeformulovat: vazba je reálná, není specifická pro Currier B ani pro r/l, platí jen uvnitř řádku a prediktivně je slabá.

## 0. Výchozí situace — co (ne)víme o Karlovi

O Karlovi, jeho datech ani jeho kódu nemáme v paměti ani ve workspace nic. Žádný jeho soubor neexistuje, žádná jeho čísla nepřebírám a nic z jeho práce jsem neviděl. Tvrzení znám pouze z uživatelova popisu z druhé ruky:

> „Karel zjistil, že rozdíl mezi koncovými znaky r a l v Currier B předpovídá především začátek následujícího útvaru. Pravidlo se přeneslo na nové dvojice a dosavadní simulace mechanického opisování nedokázaly reprodukovat jeho sílu."

Všechno níže je proto **moje vlastní formalizace, moje vlastní měření a můj vlastní kód psaný od nuly**, pouze z EVA dat v `~/workspace/voynich/data/`. Pokud se moje formalizace liší od Karlovy, testuji jinou věc, než testoval on — to je nevyhnutelné a je to tu výslovně uvedeno.

## 1. Formalizace (moje pracovní definice, ne Karlova)

**Tvrzení H (moje formalizace):** „V Currier B nese koncový znak slova (r vs l) informaci o počátečním znaku/znacích následujícího slova, nad rámec toho, co vysvětlí mix folií, identita slova, délka slova a pozice na řádku."

- **Currier B (podle folií):** 39, 40, 49–56, 75–86, 103–116. Currier A: všechna ostatní textová folia (1–38, 41–48, 57–74, 87–102). Folio 74 v datech chybí.
  - **Poznámka k původu dělení:** `voynich-projekt.md` ani `analyze.py` dělení Currier A/B neobsahují, přestože zadání na ně odkazuje. Dělení jsem proto převzal ze standardní literatury (Currier 1976, jak je uváděno např. na voynich.nu) a **empiricky ověřil** (viz §3.1): v B je `qo-` 18,0 % vs. 8,1 % v A (2,2×) a `-dy` 22,2 % vs. 11,4 % (1,9×). To odpovídá Currierovým markerům v očekávaném směru (literatura uvádí ~2× a ~3×; můj poměr u `-dy` je nižší, dělení je tedy přibližné, ne přesné).
- **„Následující útvar" = následující slovo (token).** Primární varianta: následující slovo **na stejném řádku**. Druhá varianta: následující slovo **v proudu tokenů folia** (včetně přes konec řádku).
- **„Začátek" = první znak** slova (primární) a **první dva znaky** (kontrola).
- **Míry efektu:** vzájemná informace MI (naty), χ² test, celková variační vzdálenost TVD mezi podmíněnými distribucemi, přesnost predikce argmax vs. majoritní třída, a held-out log-likelihood. Permutační baseline MI (200 permutací) je uvedena u každého měření — p-hodnoty χ² jsou při těchto N astronomicky malé samy o sobě, rozhodující je **velikost efektu** (MI, TVD), ne p-hodnota.
- **Data:** ZL3b-n.txt primární, IT2a-n.txt replikace, RF1b-er.txt druhá replikace (§5.3). Parsování stejné jako v `analyze.py`.

**Falsifikační kritéria F1–F4 (zapsána před prohlédnutím výsledků):** H je zamítnuta (resp. redukována na slabší tvrzení), pokud se spustí alespoň 2 ze 4 testů:
- **F1:** stratifikovaná MI uvnitř folií < 50 % sdružené MI → vazbu vysvětluje mix folií.
- **F2:** minimální páry ol/or, al/ar, chol/chor nevykazují významný rozdíl (χ² p > 0,05 a TVD < 0,10 u alespoň 2 ze 3 párů) → koncový znak je jen zástupný znak identity slova.
- **F3:** MI po vyloučení párů na hranici řádku a TOP10 slov < 50 % sdružené MI → vazbu táhnou pozice / frekventovaná slova.
- **F4:** vlastní simulace kopírování reprodukuje ≥ 50 % pozorované MI → mechanické opisování k vysvětlení stačí.

## 2. Hlavní měření — vazba existuje a je silná

### 2.1 Currier B, stejný řádek (ZL3b, primární)

| Míra | Po r (n=2 811) | Po l (n=2 922) |
|---|---|---|
| Následující slovo začíná na **a** | **23,8 %** | **3,7 %** |
| … na **o** | 29,4 % | 20,5 % |
| … na **c** (tj. hlavně `ch`) | 16,5 % | 21,5 % |
| … na **s** (hlavně `sh`) | 13,6 % | 15,5 % |
| … na **d** | 2,1 % | 7,1 % |
| … na **k** | 1,4 % | 9,3 % |
| … na **q** (hlavně `qo`) | 5,6 % | 8,7 % |
| … na **l** | 1,8 % | 6,1 % |
| … na **t** | 0,5 % | 2,7 % |

**Souhrn (B, stejný řádek, první znak):** n = 5 733 párů, **MI = 0,0866 natů** (permutační baseline 0,0015 ± 0,0004 — tj. ~58× nad náhodou), χ² p = 3,8×10⁻¹⁸³, **TVD = 0,310**. První dva znaky: MI = 0,1003 (baseline 0,0128). Proud tokenů včetně přes konec řádku: MI = 0,0787.

**Replikace IT2a:** B MI = 0,0842, TVD = 0,304, n = 5 657 — prakticky totožné.

### 2.2 Kontrola: Currier A má stejnou vazbu, jen slabší

Currier A, stejný řádek: n = 4 779, **MI = 0,0423**, χ² p = 6,8×10⁻⁷⁰, **TVD = 0,195**. Po r začíná další slovo na `a` 13,7 % vs. po l 2,9 % — stejný směr, poloviční síla. Celý korpus: MI = 0,0641.

**Důsledek:** Tvrzení „v Currier B" je příliš úzké. Vazba je obecná vlastnost textu, v B je zhruba 2× silnější než v A. Kdokoli ji formuluje jako jev specifický pro B, přehání.

### 2.3 Přenos na held-out folia („nové dvojice")

Trénováno na jedné polovině folií B, testováno na druhé (a naopak). Podmíněná distribuce z tréninku zlepšuje log-likelihood na testu o **+0,10, resp. +0,07 natu na pár** oproti marginální distribuci. Pravidlo se tedy na nová folia přenáší — v tomto smyslu Karlovo „přeneslo se na nové dvojice" moje měření potvrzuje.

**Ale — prediktivní síla je slabá.** Přesnost predikce nejpravděpodobnějšího počátečního znaku (argmax): **25,4 % vs. 24,8 %** majoritní třída (první směr), resp. 27,1 % vs. 25,7 % (druhý směr). Distribuce jsou sice posunuté, ale pořád rozptýlené: po `r` je nejčastější počáteční znak `o` s pouhými 29 %. Kdo čte „předpovídá především" jako „spolehlivě určí začátek dalšího slova", je na omylu. Správné čtení je: **ze všech věcí, které koncovka předchozího slova předpovídá, je začátek následujícího slova nejsilnější** — silnější než koncovka následujícího slova (MI 0,0061) nebo začátek slova o dvě dál (lag 2: MI 0,0056). Vazba posouvá pravděpodobnosti, neurčuje výsledek.

## 3. Alternativní vysvětlení — aktivně hledaná

### 3.1 (a) Konfounder folio / sekce — NEVYSVĚTLUJE

- **MI uvnitř jednotlivých folií (vážený průměr): 0,111** — dokonce vyšší než sdružená MI 0,087. Kdyby šlo o Simpsonův paradox (mix folií s různými distribucemi), musela by být MI uvnitř folií nižší. Není.
- **Podle sekcí (B):** Biologická MI 0,070 (n=1 678), Herbal-B 0,068 (n=621), Kosmologická 0,091 (n=586), Recepty 0,101 (n=2 848). Vazba je významná ve všech čtyřech sekcích. Nejsilnější je v Receptech, ale není to jev jedné sekce.
- **F1 se nespustil** (0,111 > 50 % z 0,087).

### 3.2 (b) Délka slova a pozice na řádku — NEVYSVĚTLUJÍ

- **Podle délky předchozího slova (B):** 1–2 znaky MI 0,169 (TVD 0,462), 3 znaky 0,099, 4–5 znaků 0,069, 6+ znaků 0,065. Efekt je nejsilnější u krátkých slov, ale přetrvává u všech délek.
- **Jen prostředek řádku** (předchozí slovo není první ani poslední na řádku): MI 0,0862, TVD 0,315, n=5 003 — totožné se sdruženým měřením.
- **Bez TOP10 nejčastějších slov** (jako předchozího i následujícího): MI 0,0741, n=3 858. Prostředek řádku + bez TOP10: MI 0,0736, n=3 338.
- **F3 se nespustil** (0,074 > 50 % z 0,087).

### 3.3 (c) Chyba transkripce — NEVYSVĚTLUJE

- **Shoda ZL3b vs. IT2a** (5 439 společných lokusů; 3 836 řádků se stejným počtem tokenů; 24 921 porovnaných tokenů): celé slovo se shoduje v 90,0 %, první znak v 96,9 %, poslední znak v 96,8 %.
- **Klasifikace koncového r vs. l se mezi přepisy shoduje v 99,51 %** (n=7 319 tokenů, kde alespoň jeden přepis končí na r/l; záměny r↔l jen 18 + 18 případů). Znaky r a l jsou tedy v EVA přepisech spolehlivě rozlišitelné a chyba přepisu nemůže vyrobit efekt o velikosti TVD 0,31.
- **Třetí přepis RF1b-er.txt** dává B MI 0,0882, TVD 0,312 (n=5 783) a A MI 0,0399 — třetí nezávislá replikace.

### 3.4 (d) Mechanické opisování — MOJE simulace NEREPRODUKUJE (s výhradou)

Napsal jsem vlastní naivní simulaci kopírování: každé nové slovo s pravděpodobností 0,3 / 0,5 / 0,8 zkopíruje náhodné slovo z předchozích 20 tokenů a změní 1 znak (substituce), jinak se vzorkuje z unigramové distribuce slov B. 10 seedů pro každou variantu. Výsledná MI(koncovka → začátek dalšího slova): **0,0015 / 0,0018 / 0,0038** — tj. **2–4 % pozorovaných 0,0866**.

**F4 se nespustil** (0,0038 < 50 % z 0,0866). To souhlasí s Karlovým „simulace nedokázaly reprodukovat jeho sílu" — pro tento typ simulace.

**Výhrada, kterou je potřeba říct nahlas:** moje simulace je naivní. Kopírování předchozího slova s mutací jednoho znaku vytváří vazbu *začátek → začátek* (MI začátek→začátek je v reálných datech 0,0419 — i ta je reálná), ne *konec → začátek*. Sofistikovanější kopírovací proces — např. takový, který vybírá zdrojové slovo podmíněně na předchozím slově, nebo který generuje text po dvojicích slov — by vazbu reprodukovat mohl. Selhání mojí simulace vyvrací jen tento konkrétní naivní mechanismus, ne „opisování" obecně.

### 3.5 (e) Kontextové šifrování / poziční pravidla / písařské konvence — SMÍŠENÝ VÝSLEDEK

**Míchací kontroly (B, MI):** pozorováno 0,0866. Míchání tokenů uvnitř folia: 0,0017–0,0023. Míchání uvnitř řádku: 0,0038–0,0057. Míchání **jen koncovek** uvnitř folia (začátky zachovány): 0,0019–0,0039. Míchání **jen začátků** (koncovky zachovány): 0,0016–0,0025. Vazba je tedy skutečně vazbou **pořadí** a nesou ji **současně koncovky i začátky** — ani jedna strana sama o sobě ji nevysvětlí.

**Klíčový nový nález — přes hranici řádku vazba mizí.** Páry přes konec řádku (poslední slovo řádku → první slovo dalšího řádku), B: n=513, **MI 0,0171, χ² p=0,13 (nevýznamné)**, TVD 0,132. V A totéž: MI 0,0149, p=0,45. Uvnitř řádku přitom MI 0,0866. Vazba je tedy **jevem uvnitř řádku**, ne globálním řetězením celého textu. To je přímý falsifikátor pro jakoukoli verzi tvrzení, která předpokládá globální kontextové šifrování (autokey napříč celým textem) — takové by přes hranici řádku platit muselo.

**Okraje řádku mají vlastní pravidla** (ZL3b, B): poslední slovo řádku končí na `r` jen v 7,9 % (oproti 14,6 % uvnitř řádku) a na `m` v 16,1 % (uvnitř řádku je `m` vzácné); první slovo řádku začíná na `p` v 11,1 % (uvnitř řádku ~0). Řádek je strukturální jednotka s vlastními konvencemi okrajů. Část „zmizení" přes hranici může být dána právě tím, že první slovo řádku se řídí jinými pravidly — to test sám nerozliší. Jisté je jen to, že pravidlo odvozené uvnitř řádku se přes jeho hranici nepřenáší.

**Jsou mezery vůbec reálné?** Srovnání mezislovních a vnitroslovních bigramů znaků: distribuce znaku po `r`/`l` **uvnitř** slova vs. **přes mezeru** se liší (TVD 0,306 po r; 0,324 po l). Uvnitř slova po `r` následuje `a` ve 45,0 %, přes mezeru jen ve 23,8 %; uvnitř po `l` následuje `k` ve 31,4 %, přes mezeru jen v 9,3 %. Mezera tedy nese informaci — text není spojitý proud znaků s libovolně umístěnými mezerami. (Vnitroslovní bigramová MI je přitom 1,24 natu — lokální znaková struktura je v textu silná všude.)

### 3.6 (f) r/l není ničím výjimečné — NEJSILNĚJŠÍ KVALIFIKACE

**Každá koncovka předpovídá začátek následujícího slova.** MI (binární: tato koncovka vs. všechny ostatní) v B:

| Koncovka | n | MI vs. zbytek | Nejčastější začátek po ní |
|---|---|---|---|
| **y** | 8 415 | **0,0947** | q (34,0 %) |
| **r** | 2 811 | 0,0462 | o (29,4 %), a (23,8 %) |
| **n** | 3 464 | 0,0389 | o (33,0 %) |
| **l** | 2 922 | 0,0197 | c (21,5 %) |
| **o** | 522 | 0,0136 | l (27,6 %) |
| **s** | 421 | 0,0132 | a (41,8 %) |
| d | 294 | 0,0017 | q (23,8 %) |
| m | 107 | 0,0009 | o (30,8 %) |

Obecná MI (všechny koncovky → začátek dalšího slova) je **0,1721** — dvojnásobek r/l-only MI 0,0866. Zaměření na r vs. l je tedy libovolné: nejsilnějším prediktorem je koncovka **-y** (nejčastější koncovka vůbec), po `s` následuje `a` ve 41,8 %, po `o` následuje `l` ve 27,6 %. Skutečný jev zní: **„koncovka slova silně předpovídá začátek následujícího slova"** — r/l je jen jeho jeden řez. Kdokoli tvrdí, že jde o specifické pravidlo pro r/l, popisuje část jevu jako celek.

### 3.7 (g) Není to pár frekventovaných kolokací

Odstranění 10 / 25 / 50 / 100 / 200 nejčastějších bigramů (prev, next): MI 0,0820 → 0,0767 → 0,0756 → 0,0715 → **0,0639** (pořád 74 % původní hodnoty). Odstranění TOP20 nejčastějších předchozích i následujících slov: MI 0,0581 (67 %). Nejčastější bigram `or aiin` má jen 36 výskytů z 5 733 párů. Efekt je difúzní, systémový — nese ho celé rozdělení, ne hrstka frází.

**Největší příspěvky k MI:** (r→a) +0,0659; (l→k) +0,0257; deficit (l→a) −0,0244; (r→o) +0,0242. Jinými slovy: po `r` je nadbytek slov na `a` (aiin, ar, al, ain) a po `l` je jich nedostatek; po `l` je nadbytek slov na `k`/`d` (keedy, daiin…).

### 3.8 Minimální páry — nejtvrdší test identity slova

Slova lišící se **pouze posledním znakem** (stejný začátek, stejná délka, stejný kmen):

| Pár | B: n | B: TVD | B: p | A: TVD | Recepty (B): TVD |
|---|---|---|---|---|---|
| or vs. ol | 223 / 368 | **0,412** | ~0 | 0,261 | **0,525** |
| ar vs. al | 227 / 157 | **0,450** | ~0 | 0,312 | 0,477 |
| chor vs. chol | 41 / 125 | 0,379 | 0,0016 | — | — |
| dar vs. dal | 150 / 94 | 0,301 | ~0 | — | — |

Po `or` začíná další slovo na `a` ve 41,7 % (po `ol` jen 5,2 %); po `ar` ve 44,1 % (po `al` 7,0 %). V Receptech je rozdíl ještě větší (po `or` 57 % na `a` vs. po `ol` 8 %). **F2 se nespustil** — ani u jednoho ze 4 párů. Koncový znak nese informaci i při plně kontrolované identitě zbytku slova. To je nejsilnější jednotlivý důkaz, že nejde o proxy za identitu slova.

## 4. Vyhodnocení falsifikačních kritérií F1–F4

| Test | Kritérium pro zamítnutí | Pozorováno | Výsledek |
|---|---|---|---|
| F1 mix folií | MI uvnitř folií < 50 % sdružené | 0,111 vs. 0,087 (128 %) | **nespuštěn** |
| F2 minimální páry | ≥2 ze 3 párů bez rozdílu | všechny 4 páry TVD 0,30–0,45, p ≤ 0,002 | **nespuštěn** |
| F3 pozice / TOP10 | MI < 50 % po očištění | 0,074–0,086 (85–99 %) | **nespuštěn** |
| F4 simulace kopírování | simulace ≥ 50 % MI | 0,002–0,004 (2–4 %) | **nespuštěn** |

**Žádné ze čtyř předem zapsaných kritérií se nespustilo.** Pokus o vyvrácení jádra tvrzení selhal — vazba je reálná, robustní, přenositelná na nová folia a nevysvětlují ji mix folií, délka ani pozice slova, chyba přepisu, frekventované kolokace ani můj naivní kopírovací model.

## 5. Verdikt — co z Karlova tvrzení zbývá a co ne

**Potvrzeno (mojí nezávislou formalizací):**
1. Rozdíl mezi koncovkou r a l předpovídá začátek následujícího slova — statisticky zdrcujícím způsobem (MI 0,087, TVD 0,31, n=5 733, tři přepisy).
2. Pravidlo se přenáší na nová folia (held-out Δloglik +0,07 až +0,10 natu/pár).
3. Naivní simulace mechanického opisování vazbu nereprodukuje (2–4 %).

**Zpochybněno / přeformulováno:**
1. **Není to jev Currier B.** V Currier A je stejná vazba o poloviční síle (MI 0,042, TVD 0,195, minimální páry fungují i tam). Správně: „v celém textu, v B silnější".
2. **Není to jev r/l.** Každá koncovka předpovídá začátek dalšího slova; nejsilnější je -y. Správně: „koncovka slova → začátek následujícího slova", r/l je jeden řez.
3. **Nepředpovídá spolehlivě.** Přesnost argmax 25 % vs. 25 % baseline. Jde o posun pravděpodobností, ne o určení. Slovo „především" platí jen ve smyslu „ze všech asociací koncovky je začátek dalšího slova nejsilnější".
4. **Neplatí přes hranici řádku.** Přes konec řádku MI 0,017, p=0,13. Mechanismus je lokální v rámci řádku — ať už je jím cokoli. Globální kontextové šifrování (řetězení přes celý text) je tímto výsledkem oslabeno, nikoli potvrzeno.
5. **Mechanismus zůstává neznámý.** Přežívají tři rodiny vysvětlení, které tato data nerozliší: (a) generování po dvojicích slov / slovních blocích; (b) morfosyntaktická shoda přes hranici slova (sufix slova 1 vybírá prefix slova 2, jako klitika nebo shoda); (c) kontextově závislé kódování, kde kódování začátku slova závisí na konci předchozího (řetězení uvnitř řádku). Moje simulace vyvrací jen variantu „kopíruj předchozí slovo, změň 1 znak".

## 6. Nový nezávislý falsifikační experiment (navržen, neproveden)

**E1 — Generativní test „dva modely, jedna data".** Cíl: rozhodnout, zda vazbu end→init dokáže vyrobit jediný jednoduchý generativní proces spolu s vnitroslovní strukturou.
- **Data:** folia B, rozdělená na trénink / held-out (stejné dělení jako v §2.3).
- **Model G1 (slovní bigram):** vzorkuj další slovo z P(další | předchozí) natrénované na tréninku. **Model G2 (znakový bigram):** spojitý proud znaků z P(znak | předchozí znak) natrénovaný na tréninku, mezery vkládány s empirickou četností.
- **Měření na syntetickém textu z každého modelu:** (a) MI koncovka→začátek dalšího slova, (b) vnitroslovní znaková bigramová MI, (c) distribuce délek slov. Reálné hodnoty: (a) 0,087, (b) 1,24, (c) vrchol na 5 znacích.
- **Predikce předem:** G1 reprodukuje (a), ale selže v (b) a (c); G2 reprodukuje (b) a (c), ale selže v (a).
- **Kritérium:** model „projde", pokud je jeho syntetická MI v (a) i (b) v rozmezí ±25 % reálné hodnoty. Pokud ani jeden model neprojde oběma metrikami současně, je kombinace „silná vnitroslovní struktura + silná mezislovní vazba end→init" nad síly obou jednoduchých modelů a vyžaduje mechanismus typu dvojice/blok nebo kontextové kódování. Pokud některý model projde oběma, je daný mechanismus dostačující a „záhada" se rozpouští.
- **Status:** navržen zde, neproveden — je to další krok, ne součást tohoto testu.

**E2 — Štítky a kruhový text.** Stejné měření na @Lz štítcích a @Cc kruhovém textu (jiný typ textu, krátké jednotky). Predikce: pokud je vazba vlastností psacího systému, přetrvá (MI v rozmezí ±50 % hodnoty z běžného textu); pokud je vlastností větné syntaxe, zeslábne pod 25 %. Kritérium je zapsáno předem.

## 7. Omezení

1. **Formalizační riziko:** testuji svoji formalizaci Karlova tvrzení, ne Karlovo tvrzení samotné. Pokud Karel měřil něco jiného (např. jinou definici „útvaru" nebo jiné dělení Currier B), mohou se závěry lišit.
2. **Dělení Currier A/B je přibližné** (viz §1; poměr -dy 1,9× místo literárních ~3×). Jiné dělení by čísla mírně posunulo, ne zvrátilo — vazba existuje i v A.
3. **Simulace kopírování je naivní** (substituce 1 znaku, okno 20 tokenů, unigramové vzorkování). Není to publikovaný generátor Timm–Schinner. Její selhání nevyvrací opisování obecně.
4. **Cross-line test je slabě obsazený** (n=513 v B) a je kontaminovaný zvláštními pravidly pro první slovo řádku. Nulový výsledek přes hranici je proto „nevýznamné a ~5× slabší", ne definitivní důkaz neexistence.
5. **χ² p-hodnoty jsou při n v tisících téměř vždy ~0** — uvádím je jen jako doplněk; závěry stojí na velikosti efektu (MI, TVD) a na replikacích.
6. **EVA je transkripční konvence, ne čtení.** Znaky `r` a `l` jsou EVA labely; zda jde v rukopise o dva odlišné grafémy, jsem z obrazů neověřoval. Shoda přepisů 99,5 % ale ukazuje, že transkriptori je rozlišují konzistentně.
7. **Korelace není mechanismus.** Všechna měření jsou observační. Který ze tří mechanismů z §5 platí, z nich nelze rozhodnout — k tomu slouží experiment E1.

## 8. Reproducibilita

- Skript: `~/workspace/voynich/test_karel_rl.py` (hlavní měření, stratifikace, held-out, míchání, minimální páry, shoda přepisů, simulace kopírování), `~/workspace/voynich/test_karel_rl2.py` (doplňující analýza mechanismu), jednorázové kontroly RF1b / cross-line / okraje řádku proběhly inline v Pythonu (postup je popsán v §2–3, kód není uložen jako samostatný soubor).
- Výsledky: `~/workspace/voynich/karel_rl.json`, `~/workspace/voynich/karel_rl2.json`.
- Data: `~/workspace/voynich/data/ZL3b-n.txt` (primární), `IT2a-n.txt` (replikace), `RF1b-er.txt` (druhá replikace). Parsování stejné jako v `analyze.py`.
- Seedy: permutace 1, míchání 7, simulace kopírování 0–9.
- Klíčová čísla k přepočtu: B same-line MI 0,0866 (n=5 733); A same-line MI 0,0423 (n=4 779); within-folio MI 0,111; minimální páry TVD 0,30–0,45; shoda r/l mezi přepisy 99,51 % (n=7 319); cross-line MI 0,0171 (p=0,13, n=513).
