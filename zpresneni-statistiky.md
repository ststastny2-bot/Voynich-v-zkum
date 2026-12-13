# Zpřesnění statistického srovnání Voynich vs. Cgm 38

**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Kritéria zapsána PŘED výpočty (tato verze); výsledky se doplní po výpočtu.
**Východisko:** `srovnani-voynich-cgm38.md` (§7 původní kritéria — ta se NEMĚNÍ zpětně, jen se citují níže), `test-zkratky-historicke.md`, `test-karel-rl.md`.
**Data:** Voynich `data/ZL3b-n.txt` (primární) + `data/IT2a-n.txt` (replikace); Cgm 38 jen vzorek 009ra–013ra z `data-historicke/F001_dipl.pdf` + `F001_anno.pdf` (extrakce a zarovnání převzaty z `test_zkratky_historicke.py`).

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §2–§6 je spočítáno z níže uvedených souborů; čísla uvádím s N, baseline a intervaly.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako operátory ve středověkých systémech zkracování — zakončení (zkráceného) slova ovlivňuje začátek slova následujícího.
- **Moje interpretace:** Odděleně označená v §1 a §7. Žádný jednotlivý výsledek sám o sobě nepřisuzuji jazyku ani zápisu — podle Dášina upřesnění může přetrvání vazby po rozepsání znamenat skladbu, ustálené formule nebo četnost slov, stejně jako jazyk; vymizení by vliv zápisu jen podpořilo, ne dokázalo. Nepředpokládám konkrétní jazyk Voynicha ani více písařů.

## 1. Původní kritéria (§7) — citace, beze změny

Z `test-zkratky-historicke.md` §7 a `srovnani-voynich-cgm38.md` §1 (doslovně ve smyslu, zkráceně):

- Voynichova vazba je **srovnatelná s historickou**, pokud je její MI (stejná metrika, stejná baseline) v řádu historické (Cgm ~0,063); je **výjimečná**, pokud je několikanásobně silnější a přetrvá po odstranění TOP10 i formulí.
- Dosavadní výsledek podle těchto kritérií (§1 srovnávací zprávy): v absolutní MI je Voynich ~2× silnější než Cgm 38 (celý korpus 2,07×; Currier B 2,71×; Currier A 1,70×) — doslovné kritérium výjimečnosti (absolutní MI několikanásobně silnější) tedy **splněno není**; kritérium srovnatelnosti je pro celý korpus a Currier A splněno, pro Currier B hraničně. V poměru k vlastní baseline je Voynich 4–5× silnější (16,6× vs. 4,05×) a tento rozdíl přetrvá po odstranění TOP10 i formulí. Held-out: Voynich +0,065 (B +0,137) natu/pár, Cgm −0,011.

Tato původní kritéria se tímto zpřesněním **nemění ani se zpětně neupravují**. Níže uvedená nová kritéria jsou **dodatečná** — slouží k tomu, aby se ukázalo, zda dosavadní rozlišený verdikt přežije (a) stejné N, (b) přísnější (poziční) baseline, (c) intervaly nejistoty a (d) citlivostní analýzu. Pokud nová kritéria dají jiný verdikt než původní, platí obojí vedle sebe a rozpor se v §7 výslovně pojmenuje — nová kritéria původní verdikt nepřepisují.

## 2. Nová kritéria — zapsána PŘED výpočty

Všechny prahy níže jsou zapsány před prohlédnutím jakéhokoli nového čísla. "Voynich" níže znamená primárně ZL3b celý korpus, není-li uvedeno jinak (Currier B se uvádí zvlášť jako sekundární řez); "Cgm" znamená diplomatickou vrstvu vzorku 009ra–013ra, není-li uvedeno jinak (modernizovaná vrstva je párová kontrola). Všechny poměry jsou Voynich / Cgm. Intervaly jsou 95% blokové bootstrapové intervaly podle folií (viz §3), není-li uvedeno jinak.

### K1 — Stejně velké vzorky (absolutní MI při stejném N)

- **Srovnatelné:** při N = 5 000, 10 000 i 16 000 (subsampling s opakováním) je poměr MI(Voynich) / MI(Cgm) < 2 na všech třech úrovních N **a** 95% intervaly obou MI se překrývají alespoň na dvou ze tří úrovní.
- **Výjimečné (absolutně):** poměr MI ≥ 3 na všech třech úrovních N **a** 95% intervaly se nepřekrývají ani na jedné úrovni.
- **Hraniční:** cokoli mezi tím (poměr 2–3, nebo intervaly se překrývají jen na jedné úrovni, nebo se verdikt liší podle N).

### K2 — Přebytek nad baseline (MI − baseline) a poměr k baseline

Počítají se dvě čísla: absolutní přebytek E = MI − baseline (folio-permutace) a poměr R = MI / baseline.

- **Srovnatelné:** poměr přebytků E(Voynich) / E(Cgm) < 2 **a** poměr poměrů R(Voynich) / R(Cgm) < 2.
- **Výjimečné (relativně):** E(Voynich) / E(Cgm) ≥ 3 **a** R(Voynich) / R(Cgm) ≥ 3, obojí s nepřekrývajícími se 95% intervaly přebytku.
- **Hraniční:** cokoli mezi tím; pokud se E-kritérium a R-kritérium rozcházejí (např. E poměrově srovnatelné, R výjimečné), uvede se to výslovně a verdikt je rozlišený podle měřítka, ne jednotný.

### K3 — Poziční baseline (permutace zachovávající pozici v řádku)

Nová baseline: začátky se permutují jen mezi páry se **stejnou pozicí v řádku** (primární varianta: přesná dvojice pozice předchozího slova + délka řádku; kontrolní varianty: jen pozice; tercil relativní pozice). Srovnává se s dřívější folio-permutací. Podíl vazby vysvětlený pozicí: P = (baseline_poziční − baseline_folio) / (MI − baseline_folio).

- **Pozice vysvětluje málo:** P < 0,25 u obou korpusů (nebo u korpusu, kde je P vyšší, je to výslovně uvedeno).
- **Pozice vysvětluje většinu:** P > 0,50 — vazba je pak z větší části poziční artefakt a nesmí se číst jako vazba koncovka → začátek bez poziční korekce.
- **Srovnatelnost po poziční korekci:** pokud po nahrazení baseline_folio baseline_poziční (tj. pro E_pos = MI − baseline_poziční) klesne E_pos(Voynich) / E_pos(Cgm) pod 2, je vazba po poziční korekci **srovnatelná** i tehdy, když byla podle K2 výjimečná; pokud zůstane ≥ 3, je **výjimečná i po poziční korekci**. Mezi 2–3 je hraniční.

### K4 — Predikční přínos (held-out Δ log-likelihood)

- **Srovnatelné:** ΔLL(Voynich) a ΔLL(Cgm) mají stejné znaménko a |ΔLL(Voynich) − ΔLL(Cgm)| < 0,03 natu/pár, nebo je poměr kladných ΔLL < 2.
- **Výjimečná přenositelnost (kvalitativní rozdíl):** 95% interval ΔLL(Voynich) je celý > 0 **a** 95% interval ΔLL(Cgm) je celý ≤ 0 (tj. jedno pravidlo se přenáší, druhé ne) **a** ΔLL(Voynich) ≥ +0,05 natu/pár.
- **Hraniční / nerozlišené:** intervaly zahrnují 0 na obou stranách, nebo je rozdíl < 0,03, nebo se znaménko liší podle směru splitu.

### K5 — Robustnost (citlivostní podmínka pro jakýkoli verdikt výše)

Verdikt z K1–K4 se smí označit za **robustní** jen tehdy, když:

- (a) drží směr na všech úrovních N (K1) — tj. žádná úroveň N verdikt neobrátí;
- (b) drží pro vyhlazování alpha = 0,01 / 0,1 / 0,5 / 1,0 (K4) — tj. znaménko ΔLL a jeho zařazení podle K4 se nemění s alpha;
- (c) drží alespoň ve 2 ze 3 způsobů rozdělení trénink/test (chronologický podle čísla folia, sudé/liché folium, náhodná folia) — tj. alespoň 2 ze 3 schémat dávají stejné zařazení podle K4.

Pokud se verdikt s alpha nebo se schématem splitu převrátí, je označen jako **citlivý na volbu, ne robustní** — a to i tehdy, když je bodový odhad jednoznačný. Citlivost na velikost vzorku se posuzuje zvlášť: pokud poměr MI(Voynich)/MI(Cgm) systematicky roste nebo klesá s N (trend přes 5k → 10k → 16k), uvede se to jako **závislost na N** a absolutní MI se nesmí interpretovat bez udání N.

### Souhrnné pravidlo

Celkový verdikt je **po částech podle K1–K5** (žádné jedno číslo "výjimečné / srovnatelné" za celek). Shodnou-li se K1, K2, K3 i K4 na stejném zařazení a K5 je splněna, lze shrnout jednou větou; jinak je shrnutí rozlišené podle měřítka a důvod rozporu se uvede.

## 3. Metoda (předem daná)

- **Páry:** jen uvnitř řádku; koncovka předchozího slova (poslední znak) → první znak dalšího slova; MI v natech, plug-in odhad; parsování Voynicha převzato z `test_karel_rl.py`, extrakce a zarovnání Cgm 38 převzaty z `test_zkratky_historicke.py` (stejný kód jako ve srovnávací zprávě, přes `test_srovnani_voynich_cgm38.py`).
- **Subsampling:** náhodný výběr bez vracení N párů z korpusu, 30 opakování na úroveň N (seed 42); na každém subsamplu MI a folio-baseline z 20 permutací; uvádí se průměr ± SD přes opakování a analytická plug-in korekce (Kx−1)(Ky−1)/(2N).
- **Poziční permutace:** 200 permutací, seed 42; strata: (i) přesná (pozice předchozího slova, délka řádku), (ii) jen pozice předchozího slova, (iii) tercil relativní pozice (pozice / délka řádku). Singletové stratum se nepermuteje (příspěvek 0 k míchání) — jeho podíl na N se uvádí.
- **Folio-baseline (srovnávací):** míchání začátků uvnitř folia, 200 permutací, seed 42 — stejná jako ve srovnávací zprávě.
- **Blokový bootstrap podle folií:** 200 opakování, seed 42; v každém opakování se folia vzorkují s vracením (počet folií jako v originále) a páry se skládají z vylosovaných folií (folio vylosované k-krát přispívá k-krát); na každém bootstrapovém vzorku MI a folio-baseline z 10 permutací; 95% interval = 2,5.–97,5. percentil (percentilová metoda). Pro ΔLL: bootstrap uvnitř tréninkové a testové poloviny zvlášť (folia se vzorkují s vracením v rámci každé poloviny), 200 opakování, alpha = 0,1.
- **Held-out:** P(začátek | koncovka) vs. marginální P(začátek), add-alpha vyhlazování; schémata splitu: (a) chronologické — první polovina folií podle čísla vs. druhá (oběma směry); (b) sudé/liché folio (oběma směry); (c) náhodná folia — 5 náhodných rozdělení na poloviny (seed 42). Alpha: 0,01 / 0,1 / 0,5 / 1,0.
- **Replikace:** vše primárně na ZL3b + Cgm dipl; IT2a a Cgm anno jako replikace u hlavních čísel (MI, baseline, ΔLL při alpha = 0,1).

## 4. Výsledky

Všechna čísla jsou z `zpresneni_statistiky.json` (skript `test_zpresneni_statistiky.py`, seed 42). Reprodukce dosavadních čísel: Voynich ZL3b MI 0,1315 (B 0,1721, A 0,1076), Cgm dipl 0,0634 / anno 0,0629, folio-baseline 0,0079 resp. 0,0157 — shoda se srovnávací zprávou. IT2a replikace: MI 0,1236, baseline 0,0072, poměr 17,2×. Held-out chrono α = 0,1: Voynich +0,065 (srovnávací zpráva +0,065), Cgm −0,011 (dtto); Currier B +0,136 (srovnávací zpráva +0,137; rozdíl 0,001 je zaokrouhlovací — jiný počet kategorií K v jednom směru).

### 4.1 Stejně velké vzorky (K1) — absolutní MI při stejném N

Subsampling bez vracení, 30 opakování na úroveň, MI = průměr ± SD přes opakování:

| N | Voynich ZL3b MI | Cgm dipl MI | Poměr MI V/C | Voynich B MI | Poměr B/C |
|---|---|---|---|---|---|
| 5 000 | 0,1481 ± 0,0080 | 0,0931 ± 0,0044 | **1,59** | 0,1859 ± 0,0051 | 2,00 |
| 10 000 | 0,1389 ± 0,0041 | 0,0727 ± 0,0018 | **1,91** | 0,1767 ± 0,0044 | 2,43 |
| 16 000 | 0,1361 ± 0,0022 | 0,0635 ± 0,0002 | **2,14** | 0,1729 ± 0,0015 | 2,72 |

**Fakt:** Poměr absolutních MI roste s N (1,59 → 1,91 → 2,14). Důvod je vidět v datech: MI Cgm klesá s N mnohem rychleji (0,0931 → 0,0635) než MI Voynicha (0,1481 → 0,1361). To je z větší části plug-in bias odhadu MI, který klesá jako ~1/N: analytická aproximace biasu (Kx−1)(Ky−1)/(2N) je při N = 5 000 asi 0,050 natu u obou korpusů (25×22 vs. 24×24 kategorií), při N = 16 000 asi 0,016. **Absolutní MI se proto bez udání N interpretovat nesmí** — a poměr MI při malém N voynichskou převahu podceňuje. Naopak přebytek nad baseline (viz §4.2) je vůči N stabilní.

### 4.2 Přebytek nad baseline a poměr k baseline (K2)

Plný vzorek (folio-baseline, 200 permutací):

| Korpus | MI | Baseline folio | Přebytek E = MI − baseline | Poměr R = MI / baseline |
|---|---|---|---|---|
| Voynich ZL3b celý | 0,1315 | 0,0079 | **0,1236** | **16,64** |
| Voynich ZL3b B | 0,1721 | 0,0076 | **0,1645** | **22,75** |
| Voynich ZL3b A | 0,1076 | 0,0145 | 0,0931 | 7,43 |
| Voynich IT2a celý | 0,1236 | 0,0072 | 0,1165 | 17,23 |
| Cgm 38 dipl | 0,0634 | 0,0157 | **0,0478** | **4,05** |
| Cgm 38 anno | 0,0629 | 0,0155 | 0,0473 | 4,05 |

Poměry Voynich / Cgm (celý korpus): **přebytek 2,59×** (0,1236 / 0,0478), **poměr k baseline 4,11×** (16,64 / 4,05). Při stejném N je poměr poměrů nižší a stabilní: 2,90× (N = 5k), 2,87× (10k), 2,76× (16k) — protože baseline Cgm při malém N roste rychleji (při N = 5k je baseline Cgm 0,0467 vs. Voynich 0,0257). Přebytek je vůči N naopak velmi stabilní: Voynich 0,1224 / 0,1224 / 0,1238; Cgm 0,0463 / 0,0480 / 0,0477; poměr přebytků 2,64 / 2,55 / 2,60.

**Fakt:** Přebytek nad baseline je ze všech zde měřených veličin nejméně závislý na N — a jeho poměr (2,6×) leží mezi poměrem absolutních MI (1,6–2,1×) a poměrem poměrů při plném N (4,1×).

### 4.3 Poziční baseline (K3) — permutace zachovávající pozici v řádku

Baseline = průměrná MI po 200 permutacích začátků uvnitř strat; P = podíl přebytku vysvětlený pozicí, (baseline_poziční − baseline_folio) / (MI − baseline_folio):

| Korpus | Baseline folio | Baseline poziční přesná (pozice, délka řádku) | P (přesná) | Baseline jen pozice | P (pozice) | Baseline tercil rel. pozice | P (tercil) |
|---|---|---|---|---|---|---|---|
| Voynich ZL3b celý | 0,0079 | 0,0080 | **0,0004** | 0,0052 | −0,022 | 0,0050 | −0,024 |
| Voynich ZL3b B | 0,0076 | 0,0066 | −0,006 | 0,0064 | −0,007 | 0,0064 | −0,007 |
| Voynich ZL3b A | 0,0145 | 0,0185 | 0,044 | 0,0118 | −0,029 | 0,0113 | −0,034 |
| Voynich IT2a celý | 0,0072 | 0,0065 | −0,005 | 0,0045 | −0,023 | 0,0044 | −0,024 |
| Cgm 38 dipl | 0,0157 | 0,0197 | 0,085 | 0,0155 | −0,003 | 0,0154 | −0,005 |
| Cgm 38 anno | 0,0155 | 0,0197 | 0,088 | 0,0154 | −0,002 | 0,0153 | −0,004 |

**Fakt:** Pozice v řádku nevysvětluje prakticky nic z vazby: P je u obou korpusů ≈ 0 (záporné hodnoty u variant "jen pozice" a "tercil" znamenají, že poziční baseline je dokonce *nižší* než folio-baseline — míchání uvnitř pozičních strat totiž míchá i přes folia, a tím ničí i mezifoliovou heterogenitu, kterou folio-baseline zachovává; poziční a folio-baseline tedy nejsou přímo srovnatelné v obou směrech a P je třeba číst jako orientační). Jediná nenulová hodnota, P = 0,085 u Cgm v přesné variantě, je artefakt: 14,9 % párů Cgm leží v singletových stratech (přesná dvojice pozice + délka řádku se vyskytuje jen jednou), které se nepermutují a nesou tak neporušenou MI do baseline (u Voynicha je singletových párů jen 0,9 %). Po nahrazení baseline poziční zůstává poměr přebytků Voynich / Cgm 2,63–2,82 (celý korpus; podle varianty) a 3,45–3,78 (Currier B).

**Moje interpretace:** Dřívější nález, že zkracování v Cgm závisí na pozici v řádku (poslední slovo zkrácené 3,7× častěji než první), se do vazby koncovka → začátek nepromítá. Vazba není poziční artefakt — na žádné straně.

### 4.4 Intervaly nejistoty blokovým bootstrapem podle folií

200 opakování, resampling celých folií s vracením; na každém bootstrapovém vzorku MI a folio-baseline z 10 permutací. 95% interval = 2,5.–97,5. percentil (percentilová metoda). Uvádím i bias-korigovaný (basic) interval [2·bod − hi, 2·bod − lo], protože percentilový interval je u MI vychýlený (viz upozornění níže):

| Korpus | MI bod | MI bootstrap průměr | MI 95% percentilový | MI 95% basic |
|---|---|---|---|---|
| Voynich ZL3b | 0,1315 | 0,1349 | [0,1212; 0,1478] | [0,1152; 0,1418] |
| Voynich ZL3b B | 0,1721 | 0,1764 | [0,1635; 0,1896] | [0,1546; 0,1807] |
| Cgm 38 dipl | 0,0634 | 0,0774 | [0,0679; 0,0917] | [0,0351; 0,0589] |
| Cgm 38 anno | 0,0629 | 0,0770 | [0,0671; 0,0906] | [0,0352; 0,0587] |

| Veličina | Voynich ZL3b 95% percentilový | Cgm dipl 95% percentilový | Překryv? |
|---|---|---|---|
| MI | [0,1212; 0,1478] | [0,0679; 0,0917] | **ne** (ani basic: [0,1152; 0,1418] vs. [0,0351; 0,0589]) |
| Přebytek E | [0,1139; 0,1397] | [0,0523; 0,0766] | **ne** (ani basic: [0,1075; 0,1333] vs. [0,0190; 0,0433]) |
| Poměr R | [13,34; 22,86] | [4,26; 5,93] | **ne** (ani basic: [10,42; 19,94] vs. [2,17; 3,84]) |

**Upozornění k bootstrapu (fakt, důležité):** Percentilový interval pro MI u Cgm **neobsahuje bodový odhad** (0,0634 < dolní mez 0,0679) — bootstrapový průměr je o +0,014 vyšší než bodový odhad. Příčina: resampling folií s vracením duplikuje celé bloky, a tím zesiluje mezifoliovou heterogenitu ve sloučeném vzorku; plug-in MI na takovém vzorku je vychýlená vzhůru. Efekt je silnější u Cgm (17 folií, velké bloky) než u Voynicha (102 folia, +0,003). Percentilové intervaly proto u Cgm nadhodnocují MI a **nesmí se číst jako intervaly pro bodový odhad bez této výhrady**. Rozhodující ale je, že závěr o nepřekryvu přežije i bias-korigované (basic) intervaly — rozdíl MI 0,068 je ~7× větší než kombinovaná bootstrapová SD (~0,010).

### 4.5 Predikční přínos a jeho citlivost (K4, K5)

Held-out Δ log-likelihood na pár (podmíněný vs. marginální model), průměr obou směrů splitu; α = 0,1, není-li uvedeno jinak:

| Schéma splitu | Voynich ZL3b ΔLL | Voynich B ΔLL | Cgm dipl ΔLL | Cgm anno ΔLL |
|---|---|---|---|---|
| Chronologický (první / druhá polovina folií) | **+0,065** [+0,080; +0,050] | **+0,136** [+0,133; +0,140] | **−0,011** [−0,016; −0,005] | −0,011 |
| Sudé / liché folio | **+0,117** [+0,118; +0,115] | **+0,153** [+0,152; +0,154] | **+0,007** [+0,011; +0,004] | +0,004 |
| Náhodná folia (5 rozdělení × 2 směry) | **+0,116** (rozsah +0,109 až +0,123) | **+0,151** (+0,134 až +0,168) | **+0,006** (rozsah −0,010 až +0,024) | +0,005 |
| IT2a replikace, chrono / sudé-liché / náhodné | +0,062 / +0,110 / +0,108 | — | — | — |

Citlivost na vyhlazování α (chronologický split, průměr obou směrů):

| α | Voynich ZL3b | Voynich B | Cgm dipl | Cgm anno |
|---|---|---|---|---|
| 0,01 | +0,056 | +0,133 | −0,036 | −0,037 |
| 0,1 | +0,065 | +0,136 | −0,011 | −0,011 |
| 0,5 | +0,068 | +0,145 | +0,002 | +0,002 |
| 1,0 | +0,067 | +0,143 | +0,004 | +0,004 |

Citlivost na α u ostatních schémat: Voynich zůstává kladný ve všech kombinacích (rozsah +0,056 až +0,118 celý korpus); Cgm se znaménkem překlápí s α ve všech schématech (sudé/liché: −0,010 při α = 0,01 → +0,015 při α = 1,0; náhodné: −0,015 → +0,016).

Blokový bootstrap ΔLL (chronologický split, α = 0,1, 200×, průměr obou směrů):

| Korpus | ΔLL bod | Bootstrap průměr | 95% percentilový | 95% basic |
|---|---|---|---|---|
| Voynich ZL3b | +0,065 | +0,054 | [+0,038; +0,070] | [+0,060; +0,092] |
| Voynich ZL3b B | +0,136 | +0,133 | [+0,097; +0,146] | [+0,127; +0,176] |
| Cgm 38 dipl | −0,011 | −0,044 | [−0,080; −0,019] | [−0,002; +0,059] |
| Cgm 38 anno | −0,011 | −0,044 | [−0,079; −0,019] | [−0,002; +0,059] |

**Fakt:** Voynichské ΔLL je kladné ve všech 3 schématech splitu, ve všech 4 α a v obou přepisech (rozsah +0,056 až +0,118). Cgm ΔLL leží ve všech nastaveních v pásmu −0,036 až +0,016, tj. kolem nuly, a jeho znaménko závisí na α. Rozdíl Voynich − Cgm je +0,076 (chrono), +0,109 (sudé/liché) a +0,110 (náhodné) při α = 0,1. Bootstrap ΔLL je vychýlený dolů u obou korpusů (duplikace folií v tréninku zhoršuje model), silněji u Cgm (−0,033) než u Voynicha (−0,011) — proto se percentilový a basic interval u Cgm rozcházejí v tom, zda obsahují 0 (viz §5, K4).

## 5. Verdikt po částech (podle předem zapsaných kritérií K1–K5)

| Kritérium | Výsledek | Zařazení |
|---|---|---|
| K1 absolutní MI při stejném N | Poměr 1,59 (5k) / 1,91 (10k) / 2,14 (16k); intervaly MI se nepřekrývají ani percentilově, ani basic | **Hraniční** (není < 2 na všech N, není ≥ 3 nikde; poměr roste s N) |
| K2 přebytek E | Poměr přebytků 2,55–2,64, stabilní vůči N; intervaly přebytku se nepřekrývají | **Hraniční** (2–3) |
| K2 poměr k baseline R | 4,11× při plném N; 2,76–2,90× při stejném N | **Rozlišené:** výjimečné při plném N, hraniční při stejném N |
| K3 poziční baseline | P ≈ 0 u obou korpusů (max. 0,085 v artefaktem zatížené přesné variantě u Cgm); poměr přebytků po poziční korekci 2,63–2,82 (celý korpus), 3,45–3,78 (B) | **Pozice vysvětluje málo;** po korekci celý korpus hraniční, **Currier B výjimečný i po korekci** |
| K4 held-out ΔLL | Voynich +0,065 až +0,117 ve všech schématech a α; Cgm −0,036 až +0,016, kolem nuly; percentilový CI: V celý > 0 a C celý ≤ 0; basic CI: C obsahuje 0 | **Výjimečná přenositelnost podle percentilového intervalu; hraniční podle basic intervalu.** Bodově je rozdíl kvalitativní (V robustně kladné, Cgm ≈ 0) |
| K5 robustnost | (a) N: zařazení podle K1 se s N mění (5k < 2, 16k > 2); přebytek stabilní. (b) α: strana Voynicha stabilní; strana Cgm překlápí znaménko. (c) Splity: "V kladné, Cgm ≈ 0" platí ve 3/3 schématech | **Částečně robustní:** směr a řád rozdílů drží všude; přesné zařazení závisí na N (K1) a na α (K4, strana Cgm) |

**Moje interpretace shrnutí:** Zpřesnění původní rozlišený verdikt **neobrátilo, ale zúžilo**. Nejsilnější tvrzení, které data unesou, zní: voynichská vazba je vůči náhodě a vůči historické kontrole silnější zhruba 2,6× v přebytku nad baseline (stabilně vůči N, pozici i přepisu) a na rozdíl od historické se přenáší na nová folia; v absolutní MI při stejném N je silnější 1,6–2,1×, tedy **ne několikanásobně**. Poměr k baseline 4,1× při plném N je zčásti artefakt různého N (při stejném N je to 2,8×) a nemá se citovat bez udání N. Kvalitativní rozdíl v held-out přenositelnosti je nejnápadnější, ale jeho formální zařazení podle K4 závisí na volbě bootstrapového intervalu — proto ho uvádím jako bodově kvalitativní, ne jako formálně prokázaný za každou volbu intervalu.

**Vztah k původním kritériím (§7):** Původní verdikt (absolutní MI: srovnatelná/hraniční; poměr k baseline: výjimečná; held-out: kvalitativní rozdíl) **zůstává v platnosti** — nová kritéria ho jen zpřesňují: "srovnatelná" v absolutní MI platí při malém N (5k: 1,59×), při plném/16k N už je to hraniční (2,14×); "výjimečná" v poměru k baseline platí jen při plném N, při stejném N je to hraniční (2,8×). Nic z toho původní verdikt nepřepisuje; obojí platí vedle sebe a rozdíl je dán volbou N.

## 6. Omezení (upřímně)

- **Cgm 38 je jen vzorek 009ra–013ra** (17 folio-jednotek, 693 řádků), ne 17 100 forem. Všechna čísla Cgm platí jen pro tento vzorek — prolog a začátek knihy I, próza. Blokový bootstrap se 17 clustery je hrubý a vychýlený (viz §4.4); intervaly Cgm jsou proto méně spolehlivé než intervaly Voynicha (102 folií).
- **Blokový bootstrap MI a ΔLL je vychýlený** (duplikace folií): percentilové intervaly se u Cgm posouvají (MI vzhůru o +0,014, ΔLL dolů o −0,033). Uvádím proto i basic intervaly; tam, kde se percentilový a basic interval v závěru rozcházejí (K4), je verdikt označen jako závislý na volbě intervalu. Lepší metodou by byl např. subsampling folií bez vracení nebo bias-korigovaný bootstrap — neprovedeno, navrženo jako další krok.
- **Poziční a folio-baseline nejsou přímo srovnatelné v obou směrech:** poziční strata míchají přes folia (ničí mezifoliovou heterogenitu), folio-strata míchají přes pozice. P je proto orientační; závěr "pozice vysvětluje ~0" ale stojí na všech třech pozičních variantách současně, ne jen na jedné.
- **Přesná poziční varianta u Cgm je zatížena singlety** (14,9 % párů se nepermutuje); její P = 0,085 je horní odhad, nikoli bodový odhad podílu pozice.
- **Plug-in MI je vychýlená vzhůru o ~(Kx−1)(Ky−1)/(2N)** — při N = 5 000 asi 0,050 natu. Absolutní MI při malém N se proto nesmí srovnávat bez baseline; přebytek E je vůči tomu robustní, protože baseline nese stejnou výchylku.
- **Held-out u Cgm** má jen 17 folií a model 24×24 kategorií; ΔLL kolem nuly může zčásti odrážet přeučení a rozdíl obsahu mezi polovinami (prolog vs. kniha I). U Voynicha je chrono-split nerovnoměrný v počtu párů, ale všechny tři schémata splitu dávají stejný směr.
- **Jeden historický rukopis, jeden jazyk** (střední horní němčina). Srovnání s jedinou historickou kontrolou nemůže stanovit "běžnou úroveň" historických textů obecně.
- **Currier A/B** je pracovní dělení z literatury, ne fakt z rukopisu. Výsledky pro B se uvádějí jako sekundární řez, ne jako hlavní verdikt.
- **Co to nedokazuje:** Nic z výše uvedeného nerozlišuje syntax / formule / frekvenci / operátory (viz §7 srovnávací zprávy). Silnější a přenositelnější vazba je s každou z těchto alternativ slučitelná.

## 7. Soubory

- Zpráva: `~/workspace/voynich/zpresneni-statistiky.md` (tento soubor)
- Skript: `~/workspace/voynich/test_zpresneni_statistiky.py` (seed 42; 200 permutací baseline, 30× subsampling, 200× blokový bootstrap, α = 0,01/0,1/0,5/1,0, 3 schémata splitu)
- Výsledky: `~/workspace/voynich/zpresneni_statistiky.json`
- Východisko: `~/workspace/voynich/srovnani-voynich-cgm38.md` (§7 původní kritéria), `test-zkratky-historicke.md`, `test-karel-rl.md`; předchozí skripty `test_srovnani_voynich_cgm38.py`, `test_zkratky_historicke.py`, `test_karel_rl.py`

## 8. Poznámka k průběhu výpočtu (protokolární)

- Kritéria K1–K5 (§2) byla zapsána do této zprávy **před** spuštěním jakéhokoli výpočtu v tomto úseku; výsledky (§4–§5) byly doplněny až po něm.
- Při výpočtu byly nalezeny a opraveny dvě chyby skriptu před finálním během: (1) folia Cgm se nejprve sjednotila jen na číslo listu (5 místo 17 jednotek) — opraveno na jednotku "009ra" jako v předchozích testech, přepočítáno; (2) sudé/liché dělení u Voynicha vracelo 0 splitů (folio-labely jako řetězce čísel neprošly regexem) — opraveno, přepočítáno. Obě opravy jsou ve finálním skriptu; čísla ve zprávě jsou z finálního běhu.
