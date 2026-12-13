# Experiment: Jsou „slova“ Voynichova rukopisu kombinacemi zkratek / operátorů?

**Datum:** 9. 12. 2026
**Hypotéza H1:** Zdánlivá slova nejsou atomická slova jednoho jazyka, ale kombinace opakovaně použitelných jednotek — zkratek, operátorů a gramatických znaků.
**Nulová hypotéza H0 (kopie):** Text vznikl mechanickým kopírováním blízkých slov s pozměněním 1–2 znaků (model Timm–Schinner). Jednotky prefix/suffix jsou pak jen vedlejší produkt kopírování, ne samostatný systém.
**Předpoklady:** Žádný konkrétní jazyk, žádný počet písařů. Nepoužity rukopisné identifikace ($H, $C). Pouze EVA transkripce a pořadí tokenů.

## Data

- Zdroj: voynich.nu/data/, staženo 9. 12. 2026, formát IVTFF 2.0
- Primární: **ZL3b-n.txt** (Zandbergen-Landini, verze 3b, 13. 5. 2025)
- Replikace: **IT2a-n.txt** (Takahashi, základní EVA)
- Po vyčištění (odstraněny `<...>`, `{...}`, `[...]`, `@123;`, `! % $ ,`; dělení na `.` a mezerách; ponechána jen slova `[a-z]+`):
  - ZL3b: N = 38 286 tokenů, 5 451 řádků, 226 folií
  - IT2a: N = 37 759 tokenů, 5 440 řádků, 225 folií

Všechny klíčové testy jsou spočítány na obou přepisech. Shodují se.

## Metodika — reprodukovatelný postup

Skripty: `~/workspace/voynich/experiment_zkratky.py`, `~/workspace/voynich/experiment2.py`
Seed náhodného generátoru: 42, resp. 123. Výsledky: `~/workspace/voynich/exp_ZL3b.json`, `exp_IT2a.json`

Definice:
- **Token** = slovo v EVA po vyčištění, v původním pořadí.
- **Prefix2** = první 2 znaky slova, **suffix2** = poslední 2 znaky (pro slova délky ≥ 4). Prefix3/suffix3 analogicky. Toto dělení je pracovní, ne lingvistické — testuje, zda se vůbec nějaké 2–3znakové jednotky opakují systematicky.
- **Levenshteinova vzdálenost** = minimální počet vložení / vypuštění / záměn znaku. Počítána s capem 3 (vzdálenost >3 se počítá jako 4).
- **Copy-rate v okně 20:** pro každý token (kromě prvního) zkontroluj, zda v předchozích 20 tokenech existuje token s lev ≤1 (resp. ≤2).

### Predikce, které by odlišily H1 od H0

| Test | H1 (zkratky/operátory) předpovídá | H0 (kopie) předpovídá |
|---|---|---|
| 1. Sousední podobnost | Mírně nad náhodou, hlavně díky opakování jednotek, ne díky kopírování celých slov | Silně nad náhodou, hlavně na lagu 1–2, rychlý pokles s vzdáleností |
| 2. Copy-rate v okně 20 vs. zamíchaná kontrola | Blízko kontrole, nebo jen mírně nad ní | Výrazně nad kontrolou |
| 3. Prefix–suffix nezávislost | Prefix a suffix nejsou nezávislé, ale kombinují se produktivně; existují poziční omezení | Asociace je jen zděděná z kopírovaného slova, žádná vlastní poziční pravidla |
| 4. Pozice ve řádku / odstavci | První slovo na řádku a začátek odstavce se systematicky liší (operátory na začátku) | Žádný systematický poziční efekt, kromě zděděného |
| 5. Produktivita kombinací | Stejný prefix se pojí s desítkami suffixů a naopak | Kombinace jsou omezené na slovní zásobu, která se kopíruje |

### Kontrolní vzorky (3 druhy, všechny uvedeny)
1. **Zamíchané pořadí:** stejné tokeny, náhodně přeházené pořadí (seed 42). Zachovává unigramové frekvence, ničí pořadí, linii i folio.
2. **Náhodné páry:** 5 000 náhodně vybraných dvojic tokenů z korpusu.
3. **Zamíchané suffixy:** prefixy ponechány, suffixy náhodně permutovány — pro test MI.
4. **Syntetický kopírovací korpus (vlastní, naivní):** délka 38 286, každý další token s pravděpodobností 90 % kopie náhodného slova z předchozích 20 s mutací 1 znaku (substituce / delece / inzerce), s 20 % přesná kopie, s 10 % nové náhodné slovo ze slovní zásoby. **Toto NENÍ publikovaný kód Timm–Schinner, je to moje horní mez kopírování.** Slouží jen k ukázce, jak by vypadal čistý kopírovací text s těmito parametry.

## Výsledky

### A. Inventář jednotek — opakují se, a hodně

ZL3b, TOP prefix2:
`ch` 6 076 (15,9 %), `qo` 5 250 (13,7 %), `sh` 3 224, `ok` 2 452, `ot` 2 405, `da` 2 318, `ol` 1 586, `ai` 868

TOP prefix3: `qok` 3 100, `che` 2 822, `she` 1 875, `cho` 1 699, `dai` 1 330, `qot` 1 117

TOP suffix2:
`dy` 6 712 (17,5 %), `in` 5 868, `ey` 4 001, `ol` 3 449, `ar` 2 695, `or` 2 111, `hy` 2 087, `al` 2 053

TOP suffix3: `iin` 4 191, `edy` 4 134, `eey` 1 897, `ain` 1 647

Pokrytí: TOP10 prefix2 pokrývá 66,3 % tokenů, TOP10 suffix2 pokrývá 79,6 % tokenů, obojí zároveň 55,5 %. Nezávislý odhad (0,663 × 0,796) je 52,7 % — pozorováno je jen o 2,8 procentního bodu více. To samo o sobě není silná asociace.

IT2a replikace: TOP10 prefix2 67,0 %, suffix2 81,6 %, obojí 56,6 % vs. nezávislý odhad 54,7 %.

### B. Sousední slova — podobnost je, ale slabá

ZL3b, sousední dvojice (n = 38 285):
- lev 0 (identická): 307 (0,8 %)
- lev 1: 1 420 (3,7 %)
- lev 2: 2 941 (7,7 %)
- lev ≥3: 31 379
- průměr s capem 3: 3,63

Náhodné páry (n = 5 000):
- lev 0: 0,3 %, lev 1: 1,6 %, lev 2: 5,1 %, průměr 3,82

Poměr reálné / náhodné pro lev 1: **2,3×**. Je to nad náhodou, ale absolutně malé: 96,3 % sousedních dvojic se neliší o 1 znak.

IT2a: lev 1 sousední 3,5 % vs. náhodné 1,6 % — stejný vzorec.

Syntetický naivní kopírovací korpus: lev 1 sousední 6,0 %, lev 0 1,2 %, průměr 3,63. I můj naivní generátor dává vyšší sousední podobnost než reálný text.

### C. Copy-rate v okně 20 předchozích tokenů

ZL3b:
- lev ≤1 v okně 20: **40,8 %**
- lev ≤2 v okně 20: **73,9 %**

Kontrola — zamíchané pořadí (stejné tokeny):
- lev ≤1: **28,7 %**
- lev ≤2: **65,9 %**

Poměr reálné / zamíchané: **1,42× pro ≤1, 1,12× pro ≤2.**

IT2a replikace:
- reálné ≤1: 39,5 %, ≤2: 72,7 %
- zamíchané ≤1: 27,4 %, ≤2: 64,6 %
- poměr: 1,44× / 1,13×

Syntetický naivní kopírovací korpus:
- ≤1: **90,0 %**, ≤2: 90,4 %

Interpretace: reálný text JE více lokálně podobný než zamíchaná kontrola, ale MNOHEM méně než čistý kopírovací generátor s mými parametry. To nevyvrací kopírování jako jeden z mechanismů, ale vyvrací představu „každé slovo je kopie blízkého slova“.

Pozor: zamíchaná kontrola ničí i folio/sekci. Část zvýšení může být tematické shlukování uvnitř folia, ne kopírování.

### D. Závislost prefix–suffix

Vzájemná informace (MI, přirozený logaritmus) mezi prefix2 a suffix2, slova délky ≥4, n = 30 638 (ZL3b):
- Reálná: **MI = 0,2801**
- Kontrola — zamíchané suffixy: **MI = 0,0835**
- Poměr: **3,35×**

IT2a: reálná MI = 0,2814, kontrola 0,0848, poměr 3,32×.

To je nejsilnější asociace v celém experimentu. Prefix a suffix nejsou nezávislé.

**Ale — test řídkosti kombinací to nepotvrzuje jako zákaz:**
- Distinct prefix2: 156, distinct suffix2: 171, možných kombinací: 26 676
- Pozorovaných kombinací: **2 108 (7,9 %)**
- Zamíchaná rekombinace (3 pokusy): 2 222, 2 242, 2 231 (8,3–8,4 %)

Pozorovaných kombinací je dokonce o něco MÉNĚ než při náhodné rekombinaci se stejnými marginálními frekvencemi, ale rozdíl je malý (7,9 % vs. 8,3 %). Neexistuje tedy velká množina systematicky zakázaných kombinací na úrovni prefix2/suffix2.

Produktivita:
- `ch` se pojí s **105** různými suffixy, `qo` se 78, `sh` se 72, `ok` se 67, `ot` se 69
- `dy` se pojí se **102** různými prefixy, `in` se 103, `ey` s 86

Jednotky jsou vysoce produktivní, ne omezené na pár kombinací.

Závěr z D: asociace je ve frekvencích (některé kombinace jsou častější, než by odpovídalo nezávislosti), ne v přítomnosti/nepřítomnosti. To odpovídá buď (a) morfologickému systému s preferencemi, nebo (b) kopírování, které dědí časté kombinace. Samotná MI tedy H1 od H0 nerozliší — viz omezení níže.

### E. Pozice — nejsilnější signál pro H1

**První slovo na řádku vs. ostatní (ZL3b):**
- První: n = 5 205, průměrná délka **5,39**
- Ostatní: n = 33 081, průměrná délka **4,87**
- Začíná na `y`: první **13,7 %** vs. ostatní **3,8 %** (3,6×)
- Začíná na `c`: první **4,2 %** vs. ostatní **20,2 %** (0,21×, tedy silně potlačeno)
- Začíná na `d`: první **14,3 %** vs. ostatní **8,7 %**
- Začíná na `q`: první **10,4 %** vs. ostatní **14,6 %**

IT2a: stejný vzorec, délka první 5,49 vs. ostatní 4,99, `y` 13,5 % vs. 3,7 %, `c` 4,3 % vs. 20,5 %.

**Začátek odstavce (podle IVTFF markerů @P0 / *P0), ZL3b:**
- n = **242** odstavců, průměrná délka **6,14** (vs. 4,94 celkově)
- Začíná na `p`: **40,5 %** vs. **1,4 %** celkově (29×)
- Začíná na `t`: **20,2 %** vs. **2,7 %** (7,5×)
- Začíná na `k`: **16,5 %** vs. **3,4 %** (4,9×)
- Začíná na `f`: **5,8 %** vs. **0,3 %** (19×)
- Začíná na `c`: **2,1 %** vs. **18,0 %** (0,12×)
- Začíná na `o`: **4,5 %** vs. **22,4 %** (0,20×)
- Začíná na `q`: **3,3 %** vs. **14,0 %** (0,24×)

TOP prefix2 na začátku odstavce: `pc` 38, `po` 34, `ko` 20, `ts` 13, `tc` 13, `to` 13, `ps` 10.

Celkem slov začínajících na `p` je jen 546 (1,4 % všech tokenů), ale 98 z 242 začátků odstavců (40,5 %) začíná na `p`. To je 29násobné obohacení, které kopírování předchozího slova nevysvětlí — předchozí slovo je na konci předchozího odstavce / stránky, ne na začátku nového.

IT2a replikace: stejné TOP — `pc` 41, `po` 34, `ko` 21.

Toto je v literatuře známý jev „gallows“ znaků (p, f, t, k) na začátku odstavců. Náš výpočet ho nezávisle potvrzuje na obou přepisech s konkrétními počty.

### F. Křivka poklesu podobnosti s vzdáleností (lag)

Podíl dvojic s lev ≤1, vzorek 2 000 pozic na lag (ZL3b):
- lag 1: **4,7 %**
- lag 2: 4,3 %
- lag 3: 4,7 %
- lag 5: 4,6 %
- lag 10: 4,0 %
- lag 20: 3,5 %
- lag 50: 3,5 %
- lag 100: 3,4 %
- lag 500: 2,0 %

Zamíchaná kontrola: lag 1: 1,8 %, lag 20: 1,7 %.

Pokles je pomalý, ne prudký. Podobnost zůstává ~2× nad náhodou ještě na lagu 100, a k náhodě se blíží až kolem lagu 500. Čistý kopírovací model by předpovídal prudký pokles během několika tokenů. Pomalý pokles odpovídá spíše shlukování uvnitř folia/sekce (téma, opakování jednotek) než jen okamžitému kopírování.

## Celkový závěr experimentu

**Hypotéza H1 je částečně podpořena, ale ne prokázána. H0 není vyvrácena, ale je oslabena ve své čisté formě.**

Pro H1 mluví:
1. Silný poziční efekt, zejména začátek odstavce: `p/t/k/f` 29× / 7,5× / 4,9× / 19× obohacení. To je operátorové chování, ne kopírování.
2. Produktivní kombinatorika: `ch` + 105 suffixů, `dy` + 102 prefixů. Slova se skládají z opakovaně použitelných jednotek.
3. MI prefix–suffix 3,35× nad zamíchanou kontrolou.
4. Pomalý pokles podobnosti s lag, ne prudký — odpovídá spíše systému jednotek v rámci stránky než kopírování souseda.

Proti čisté H0 mluví:
1. Copy-rate 40,8 % vs. 90,0 % u naivního kopírovacího generátoru. Reálný text je méně kopírovací než čistá kopie.
2. Sousední lev 1 jen 3,7 % vs. 6,0 % u syntetické kopie.

Proti silné verzi H1 (striktní gramatická omezení) mluví:
1. Kombinace prefix2/suffix2 nejsou řidší než náhodná rekombinace (7,9 % vs. 8,3 %). Žádná velká množina zakázaných kombinací na této úrovni dělení.
2. MI samotná nerozliší H1 od H0, protože kopírování také dědí asociace. Můj syntetický MI test je neplatný (viz omezení) a proto ho neuvádím jako důkaz.

**Nejlepší shrnutí, které data podporují:**
Text se chová jako systém opakovaně použitelných 2–3znakových jednotek s pozičními pravidly (zejména na začátku řádku a odstavce) A s mírným lokálním kopírovacím / opakovacím efektem. Není to ani čistý jazyk s atomickými slovy (to jsme netestovali přímo), ani čistá mechanická kopie každého slova.

## Omezení — co experiment nedokáže

1. **Dělení prefix2/suffix2 je arbitrární.** Skutečné jednotky mohou být 1 znak, 3 znaky, nebo se mohou překrývat. Pokud je skutečná jednotka např. `qok` + `edy`, naše dělení po 2 znacích ji rozbije. Výsledek o řídkosti kombinací platí jen pro toto dělení.
2. **MI je zkreslená řídkostí.** Syntetický korpus jsem vygeneroval s mutacemi, které vytvářejí nové, v reálném textu neexistující prefixy (608 distinct prefix2 vs. 156 reálných). Jeho MI = 3,11 proto není srovnatelná s reálnou MI = 0,28. Tento test jsem proto vyřadil z důkazů. Pro platné srovnání by bylo potřeba generovat syntetický korpus pouze z existující slovní zásoby, bez vytváření nových znakových kombinací.
3. **Syntetický kopírovací generátor je můj, ne publikovaný.** Parametry (90 % kopie, mutace 1 znaku) jsem zvolil já. Publikovaný Timm–Schinner generátor má jiné parametry a jiné rozdělení mutací. Můj výsledek 90 % vs. 40,8 % ukazuje jen to, že reálný text není tak kopírovací jako TENTO konkrétní naivní generátor, ne že není kopírovací vůbec.
4. **Zamíchaná kontrola ničí i folio.** Část zvýšení copy-rate (40,8 % vs. 28,7 %) může být tematické shlukování uvnitř folia, ne kopírování. Správná kontrola by měla míchat jen uvnitř folia, nebo míchat folia jako celky. To jsem neudělal — je to další krok.
5. **Nejistota přepisu.** ZL vs. IT se na řádku přesně shodnou jen v 45,9 % případů (z předchozí analýzy). Všechna čísla výše jsou tedy zatížena chybou přepisu. Replikace na IT2a ale dává stejné směry i řády, což zvyšuje důvěru.
6. **Detekce začátku odstavce závisí na transkripci.** Markery @P0/*P0 jsou interpretací transkriptorů, ne přímým pozorováním. Pokud je marker chybný, je chybný i test E.
7. **Nevymýšlel jsem chybějící data.** Kde jsem neměl publikovaný generátor nebo přesnou definici jednotek, uvádím to jako omezení, ne jako číslo.

## Co dál — navržené pokračování

1. **Kontrola míchání uvnitř folia** — zamíchat tokeny jen uvnitř folia, zachovat folio jako celek, a přepočítat copy-rate. Oddělí kopírování od tematického shlukování.
2. **Lepší segmentace** — odvodit jednotky datově (např. nejčastější substrings, Byte-Pair Encoding), ne fixně po 2 znacích, a zopakovat test D.
3. **Test gallows operátorů** — jsou `p/t/k/f` na začátku odstavce jen grafické zvětšení, nebo mění i následující slovo? Srovnat délku a suffix druhého slova po gallows vs. po jiném začátku.
4. **Held-out test** — odvodit pravidla prefix/suffix jen z Herbalu (f1–f66) a otestovat je na Receptech (f103–f116). Pokud pravidla přenesou, je to systém, ne náhoda v jednom vzorku.
