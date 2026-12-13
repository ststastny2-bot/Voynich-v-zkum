# Voynichův rukopis — pracovní projekt

**Datum:** 9. 12. 2026
**Cíl:** Systematicky otestovat, zda je text jazyk, šifra, nebo generovaný text bez významu — a nenechat se nachytat na hypotézu, která se potvrzuje sama.

## 1. Přehled a ověřené zdroje

### Co to je
- Beinecke MS 408, Yale University, Beinecke Rare Book and Manuscript Library.
- Ilustrovaný kodex psaný neznámým písmem, asi 240 stran, část stran chybí.
- Pergamen radiokarbonově datovaný do let 1404–1438.
- Od roku 1969 v Yale. V roce 2020 Yale zveřejnilo celý rukopis online v digitální knihovně.
- Rozměry 22,5 × 16 cm, 102 folií, asi 234 stran.

### Kde je originál k vidění
- Yale Digital Collections, Beinecke MS 408 — 213 snímků ve vysokém rozlišení, zdarma, s možností zoomu a stažení. Beinecke výslovně uvádí, že zpřístupnila snímky celého rukopisu v vysokém rozlišení pro výzkum.
- Tištěná faksimile: Yale University Press, 2016, ed. Raymond Clemens, s odbornými eseji.
- Siloé, 2017, limitovaná edice 898 kusů se svolením Yale.
- Internet Archive: The Voynich Manuscript in Digital Facsimile.

### Šest tradičních sekcí (podle ilustrací, ne podle textu)
Protože text není rozluštěný, dělení je podle obrázků:
1. **Herbal** — f1r–f66v, největší část, 113 velkých kreseb rostlin
2. **Astronomická / astrologická** — f67r–f73v, 12 stran, zvěrokruh
3. **Biologická / balneologická** — f75r–f84v, nahé ženy v nádržích propojených trubkami
4. **Kosmologická** — f85r–f86v, včetně rozkládací strany s rozetami
5. **Farmaceutická** — f87r–f102v, části rostlin a nádoby
6. **Recepty** — f103r–f116v, hustý text s hvězdičkami na okraji

Chybějící folia: f12, f59–f64, f74, f91, f92, f97, f98, f109, f110.

### Písaři a materiál
- Lisa Fagin Davis (2020) digitální paleografií identifikovala pět různých písařských rukou.
- To naznačuje spolupráci více písařů se stejným systémem psaní, ne dílo jednoho samotáře.
- Multispektrální snímky deseti vybraných stran byly zveřejněny v září 2024.

### Stav bádání — žádná přijatá teze
Návrhy 2014–2020 (Bax, Hauer/Kondrak, Gibbs, Ardıç, Cheshire, Hannig) nevedly k obecně přijatému rozluštění.

Nové teze z roku 2026, zatím neověřené:
- **Basra (květen 2026, Zenodo):** elu-sinhala farmaceutický text, autor uvádí ~90% jistotu, ale zároveň přiznává, že neproběhlo odborné sinhalské filologické posouzení a přesnost na úrovni slov je odstupňovaná.
- **Marland Key (březen 2026):** benátská italština, třívrstvá homofonní substituce, 93,7% pokrytí slovníku, 85,7% na slepém testu.
- **Opačný závěr (arXiv, 2026):** kalibrované testy nacházejí jen malou stopu jazyka; kopírovací proces (opisování dřívějšího slova s malou změnou) předpovídá statistiky textu mnohem lépe než šifra s jedním klíčem.

Závěr pro náš projekt: žádnou z těchto tezí nebereme jako výchozí bod. Bereme je jako hypotézy k otestování na datech, která při jejich vzniku nebyla použita.

### Hlavní zdroje k dalšímu čtení
- Yale / Beinecke: katalog 2002046, digitální faksimile
- voynich.nu — René Zandbergen: přehled, transkripce, IVTFF, bibliografie
- Bowern & Lindemann (2021): přehled lingvistického výzkumu
- Greshko (2025, Cryptologia): Naibbe šifra — důkaz, že ze středověké latiny/italštiny lze tehdejšími prostředky vyrobit text podobný voynichštině
- Davis (2020): pět písařů

## 2. Statistická analýza — vlastní výpočet z přepisů

**Data stažena 9. 12. 2026 z voynich.nu/data/:**
- ZL3b-n.txt — Zandbergen-Landini, verze 3b, 13. 5. 2025, kompletní, 5 389 lokusů
- IT2a-n.txt — Takahashi, základní EVA
- RF1b-er.txt — referenční kombinace GC+ZL
- Formát IVTFF 2.0

**Metoda parsování (zapsáno, aby byla analýza reprodukovatelná):**
Řádky začínající `<f...>`; text za prvním `>`; odstraněny značky `<...>`, `{...}`, `[...]`, `@123;`, `! % $ ,`; dělení slov na `.` a mezerách; ponechána jen slova z `[a-z]+`. Tokeny s `?` a jinými nejistotami byly vyřazeny z čistého počtu — to počty mírně snižuje oproti hrubým počtům v literatuře (~37–38 tis. tokenů zde vs. ~37 tis. v jiných zdrojích, podle definice slova).

### Výsledky — tři přepisy se shodují v hlavních číslech

| Přepis | Tokeny | Typy (unikátní slova) | TTR | Hapax (slova 1×) | Prům. délka slova | Slov / řádek |
|---|---|---|---|---|---|---|
| ZL3b | 38 286 | 7 749 | 0,202 | 5 269 (68,0 % typů) | 4,94 | 7,02 |
| IT2a | 37 759 | 8 026 | 0,213 | 5 527 (68,9 % typů) | 5,06 | 6,94 |
| RF1b | 37 899 | 8 300 | 0,219 | 5 807 (70,0 % typů) | 5,06 | 6,95 |

Řádky: 5 440–5 451, folia: 225–226.

### 20 nejčastějších slov (ZL3b)
daiin 846, ol 548, aiin 508, chedy 507, shedy 434, ar 398, chol 396, or 378, chey 353, s 346, y 337, dar 321, qokeey 307, qokeedy 306, qokain 277, shey 276, dy 276, qokedy 275, qokaiin 265, al 261

Stejná TOP20 se objevuje i v IT2a a RF1b, jen s malými prohozeními pořadí — to je dobrý znak, že nejfrekventovanější jádro je v přepisech stabilní.

### Délka slov (ZL3b)
1: 1 445, 2: 2 552, 3: 3 651, 4: 6 921, 5: 9 401, 6: 7 329, 7: 4 290, 8: 1 752, 9: 661, 10: 195, 11: 55, 12: 24, 13: 9, 14: 1
Vrchol je na 5 znacích, distribuce je zvonovitá, ne plochá. To je netypické pro náhodné generování znaků a typické pro slova s morfologií.

### Podle sekcí (ZL3b)
- Herbal: 11 625 tokenů, 3 273 typů, TTR 0,282 — TOP: daiin, chol, s, chor, dy
- Astronomická: 3 055 tokenů, 1 513 typů, TTR 0,495 — TOP: ar, al, aiin, oteey, daiin
- Biologická: 6 943 tokenů, 1 533 typů, TTR 0,221 — TOP: shedy, ol, chedy, qokedy, qokain
- Kosmologická: 1 849 tokenů, 817 typů, TTR 0,442 — TOP: aiin, or, ar, ol, dar
- Farmaceutická: 3 951 tokenů, 1 624 typů, TTR 0,411 — TOP: daiin, s, ol, chol, or
- Recepty: 10 863 tokenů, 3 041 typů, TTR 0,280 — TOP: aiin, chedy, qokeey, ar, al

TTR je u malých sekcí vyšší, protože mají méně tokenů — to je očekávané. Důležitější je, že slovní zásoba se mezi sekcemi liší: biologická sekce je silně odlišná (shedy/qok-), astronomická taky (oteey/ar). To podporuje, že sekce nejsou jen náhodné stránky stejného textu.

### Nejistota přepisu — zásadní limit
Srovnání ZL3b vs. IT2a na stejných lokusech:
- Společné lokusy: 5 439
- Přesná shoda řádku: 2 494 (45,9 %)
- Neshoda: 2 945 (54,1 %)

To je po našem agresivním čištění nejistých znaků. V literatuře se uvádí, že po normalizaci se shoduje jen asi 29 % řádků a 16 % má podstatné rozdíly. Ať je číslo jakékoli, závěr je stejný: **každý statistický závěr má pod sebou nejistotu přepisu**. Proto budeme všechny klíčové testy počítat na všech třech přepisech (ZL, IT, RF) a hlásit jen to, co přežije ve všech třech.

### Co z toho zatím vyplývá — a co ne
**Vyplývá:**
- Text má silnou vnitřní strukturu: stabilní frekvenční jádro, zvonovitá délka slov, odlišná slovní zásoba podle sekcí.
- Není to prostý náhodný šum znaků.
- 68 % typů se vyskytne jen jednou — to je hodně. V běžném přirozeném jazyce bývá hapax nižší, ale tady to může být i důsledek morfologie (předpony qok-, ch-, sh- + kořeny) a nejistoty přepisu.

**Nevyplývá:**
- Že jde o jazyk. Stejnou strukturu umí vyrobit i kopírovací generátor nebo šifra.
- Že jde o konkrétní jazyk. Frekvence sama o sobě neurčuje jazyk.
- Že nejčastější slova jsou funkční slova jako „a / the / je“. Mohou to být i morfologické značky.

## 3. Plán testování hypotéz — krok 3

Pravidlo, které si stanovujeme předem: **hypotéza musí předpovědět něco na stránkách, které jsme při jejím vzniku nepoužili.**

Návrh pořadí testů:

**A. Test „jazyk vs. kopie“**
- Srovnat Zipfovu distribuci, opakování slov na stejném řádku / blízkých řádcích a podmíněné pravděpodobnosti s kontrolami: středověká latina, italština, hebrejština, turečtina — a s kopírovacím generátorem Timm-Schinner.
- Kritérium úspěchu: model jazyka + šifry musí předpovědět held-out statistiky lépe než kopírovací model.

**B. Test „zvěrokruh jako kotva“ (crib)**
- 12 štítků zvěrokruhu. Pokud je jazyk X, štítek u lva by měl odpovídat slovu pro „lev“ v jazyce X po aplikaci navržené šifry.
- Otestovat pro: benátskou italštinu (Marland), latinu, hebrejštinu, turečtinu, sinhala.
- Kritérium: stejná mapa znaků musí fungovat na všech 12 štítcích, ne jen na jednom.

**C. Test „první slovo na stránce v Herbalu“**
- První slovo na každé stránce Herbalu se vyskytuje jen na té stránce — hypotéza: jméno rostliny.
- Pokud je to jméno, mělo by se chovat jinak než běžná slova (pozice, délka, opakování v jiných sekcích).
- Otestovat distribuci těchto slov vs. ostatních.

**D. Test konkrétní teze, kterou si vybereš**
- Marland (benátská italština) nebo Basra (sinhala) — vezmeme jejich publikovanou mapu, aplikujeme ji na held-out folia (např. f103r–f116v, Recepty) a změříme pokrytí slovníkem a čitelnost bez dalšího ladění.
- Pokud pokrytí spadne pod náhodnou úroveň, teze neprošla.

**Co potřebuji od tebe pro krok 3:**
Kterou hypotézu chceš testovat jako první? Marland, Basra, nebo nejdřív obecný test A (jazyk vs. kopie)?

---
*Data: ~/workspace/voynich/data/ (ZL3b-n.txt, IT2a-n.txt, RF1b-er.txt, 000_README.txt)*
*Skript: ~/workspace/voynich/analyze.py, výsledky: ~/workspace/voynich/vysledky.json*
