# Výzkumný protokol — test Marlandovy hypotézy (benátská italština)

**Projekt:** Voynichův rukopis — rozluštění
**Protokol č.:** MAR-2026-12
**Datum uzavření:** 10. 12. 2026
**Zpracoval:** Atlas, pro Stanislava
**Status:** Uzavřeno pro publikovaný základní klíč. Otevřeno, pokud autor zveřejní úplný pipeline.

## 1. Testovaná teze

**Zdroj teze:** Marland, T. (březen 2026), *A Three-Layer Homophonic Cipher Encoding Medieval Italian in the Voynich Manuscript*, working paper, voynichresearch.com/research-paper.html (ne recenzovaný článek).

**Teze, jak je v papíru:** Rukopis (Beinecke MS 408, pergamen 1404–1438) je středověká benátská italština, farmaceutický / lékařský text, zašifrovaná třívrstvou homofonní substitucí Onset–Root–Suffix. 173 potvrzených slov, 214 slovníkových záznamů, 23 mapování na úrovni znaků, 7 pozičních pravidel, 13 split pravidel.

**Tvrzení papíru, která byla předmětem testu:**
- 93,7 % pokrytí korpusu slovníkem (§7.6)
- 85,7 % průměr na slepém testu více folií (§7.4–7.5), jednotlivě f34r 87,4 %, f99r 88,0 %, f78r 86,5 %, f68r3 91,1 %, f72r1 75,5 %, f101r 75,1 %
- 12,3× typů a 20,5× tokenů nad náhodným klíčem, p < 0,001 (§7.7)
- 85,3 % slov končících samohláskou po dekódování, vs. ~35 % v surové EVA, cíl italština 85–95 %
- Výchozí crib: štítek Lva, EVA `alaiiin` → italsky *leone* (§4.1)
- 51 321 tokenů v korpusu (§7.6)
- *pele* (kůže) 3 856× (stránka Findings)

## 2. Rozsah testu — co bylo testováno a co ne

**Testován byl pouze publikovaný základní klíč z §3.1–3.3 papíru**, tak jak je v něm vytištěn, bez dodatečných úprav:

- **Onset:** `cth→co, ckh→go, cph→vo, cfh→mo, pch→pe, dch→de, tsh→de, tch→de, lch→al, lk→al, ch→p, sh→p, qo→qu, ol→lo, ot→to, ok→no`
- **Root:** `l→e, n→e, k→a, e→e, o→l, t→t, r→r, d→d, i→n, y→s, s→l, a→o`, digraf `ai→o`, root-initial `dy→le`, koncové `r→e`
- **Suffix:** `-aiin→-one, -dy→-le, -y→-a` po souhlásce, jinak vypuštění; elize root `a/ai` po onsetu končícím samohláskou

**Netestován byl plný pipeline** se 13 split pravidly, „generalised compound splitter (232 two-way splits)“, morfemovými splity a dalšími úpravami z §7.6, protože ta pravidla **nejsou v papíru úplně vypsána** — jsou jen jmenována a jejich efekt je popsán jako přírůstek pokrytí. Bez úplného seznamu pravidel a kódu není plný pipeline reprodukovatelný z papíru samotného.

**Důsledek pro verdikt:** Tento protokol **nevyvrací plný pipeline**. Vyvrací — přesněji: nereprodukuje — **základní klíč, jak je publikován**, a všechna tvrzení, která na něm stojí.

## 3. Data a metoda (společná pro všechny testy)

- **Data:** EVA transkripce stažené 9. 12. 2026 z voynich.nu/data/: `ZL3b-n.txt` (Zandbergen-Landini, verze 3b, 13. 5. 2025, primární) a `IT2a-n.txt` (Takahashi, replikace). `RF1b-er.txt` použit jen v úvodní statistice, ne v testech Marlanda.
- **Parsování:** řádky začínající `<f…>`; text za prvním `>`; odstraněny `<…>`, `{…}`, `[…]`, `@123;`, `! % $ ,`; dělení slov na `.` a mezery; ponechána jen slova `[a-z]+`.
- **Počty tokenů (vlastní přepis):** ZL3b 38 817 (v přísnějším čištění úvodní analýzy 38 286), IT2a 37 759. Rozdíl je v zacházení s nejistými znaky, řádově ~1 %.
- **Dekodér:** deterministický, greedy, nejdelší onset první, implementace pouze z tabulek §3.1–3.3. Skript: `~/workspace/voynich/test_marland.py`. Stejný dekodér použit ve všech pěti testech, aby byly výsledky srovnatelné.
- **Kontroly použité napříč testy:** náhodné klíče (permutace mapování onset/root, 20–100 pokusů), zamíchané pořadí tokenů, nezávislý italský slovník, pozitivní kontrola skutečné italštiny, replikace na druhém přepisu (IT2a).
- **Kritéria úspěchu byla stanovena před spuštěním každého testu** a jsou uvedena u jednotlivých testů níže.

## 4. Výsledky — přehled

| Test | Tvrzení papíru | Pozorováno (ZL3b, primární) | Replikace (IT2a) | Verdikt |
|---|---|---|---|---|
| T1 Crib `alaiiin → leone` | crib funguje z mapování §3 | `alaiiin → oeonne`; `dyaiin → leone` (1×) | stejné: `alaiiin → oeonne` | **Neprošel** |
| T2 Pokrytí slovníkem | 93,7 % | 31,3 % všech tokenů; 36,4 % dekódovaných | 30,6 % / 35,9 % | **Neprošel** |
| T2 Held-out folia | 75,5–91,1 % | 21,9–45,1 % (f34r 32,9 %, f99r 33,0 %, f78r 36,6 %, f68r 21,9 %, f72r 27,2 %, f101r 45,1 %) | 23,0–41,8 % | **Neprošel** |
| T2 Náhodná kontrola | 12,3× typů, 20,5× tokenů | 2,17×; náhodný průměr 14,4 %, max 28,2 % | 2,26×; průměr 13,5 %, max 21,8 % | **Neprošel v udávané síle** |
| T2 Vowel-final | 85,3 % | 90,4 % (dekodér) | 91,2 % | Prošel číselně, ale je cirkulární (viz §5) |
| T2 Tokeny v korpusu | 51 321 | 38 817 | 37 759 | **Neshoda +32 %** |
| T2 `pele` | 3 856× | `pele/pelle` 1 552× (4,0 %) | 1 558× | **Neshoda 2,5×** |
| T3 Zvěrokruh, 12 diagramů | jméno znamení na svém diagramu | 0 / 12 diagramů; 0 / 347 @Lz štítků; 0 / 1 297 tokenů | 0 / 12; 1 / 363 @Lz, ale na špatném foliu (Cancer místo Leo) | **Neprošel** |
| T4 Latinské měsíce | `marzo` na f70v2, `aprile` na f70v1, `maggio` na f71v | 0× na všech třech diagramech; 0× v celém korpusu | 0× | **Neprošel, ale viz §5 — test je pro core klíč nedosažitelný** |
| T5 Věty, nezávislý slovník | dekódovaný text čte jako italština | 10,7 % pokrytí (vs. 72,1 % skutečná italština); funkční slova 4,9 % (vs. 26,9 %); větně podobné řádky 0 % na f34r a f101r (vs. 83,7 %) | 8,3–14,6 %; 0 % na f34r a f101r | **Neprošel** |
| T5 Věty, náhodný klíč | — | f34r: náhodný 14,0 % vs. reálný 13,4 %; f101r: 15,0 % vs. 17,3 % | stejné řády | **K nerozeznání od náhody** |

## 5. Jednotlivé testy — detail

### T1 — Crib (9. 12. 2026, `test-marland.md`)

Papír §4.1 segmentuje `alaiiin` jako `a - l - ai - ii - n` s mapováními `l→e, ai→o` a výsledkem *leone*. Tato segmentace nedává *leone*: `l→e` dává „e“, písmeno `l` ve slově *leone* nemá zdrojový znak, ledaže by `a→l`, což v root tabulce §3.2 není. Můj dekodér dává `oeonne`.

Výskyt v korpusu: `alaiiin` ZL3b **1×**, pouze na **f72r3.1** (@Cc kruhový text, Cancer), IT2a 2× (f33r a f72r). Na Leo foliu f72v se `alaiiin` ani `dyaiin` nevyskytují vůbec. f72r je Cancer, Leo je f72v.

Druhý crib `dyaiin → leone` funguje (`dy→le` + `aiin→one`), ale je to jiné EVA slovo pro stejné italské slovo, na jediném tokenu (f105r.11, Recepty), ne nezávislé potvrzení prvního cribu.

Ostatní klíčová slova z tabulky §6 dekodér reprodukuje: `daiin → done` 849×, `cheody → pelle` 90×, `cheol → pele` 169×, `qol → que` 142×, `qokdy → quale` 6×, `qoky → qua` 147×.

### T2 — Pokrytí a náhodná kontrola (9. 12. 2026, `test-marland.md`)

Slovník pro měření: Marlandův vlastní seznam 173 slov z §6, přepsaný ručně z tabulek papíru. Měření je proto cirkulární — slovník vznikl ze stejných mapování. Právě proto byla provedena náhodná kontrola se stejným slovníkem a stejným dekodérem.

- Úspěšně dekódováno (bez neznámého znaku): 85,9 % tokenů, selhalo 14,1 % (5 476 tokenů).
- TOP dekódovaných forem: `pele` 1 406, `ple` 1 106, `doe` 936, `oe` 917, `done` 880, `pe` 721, `le` 674, `quaoe` 674, `lo` 638… Mnoho TOP forem (`ple`, `oe`, `quaoe`, `toe`, `l`, `noe`, `pee`, `quaeele`) není v Marlandově slovníku — jsou to italsky znějící, ale neslovníkové řetězce.
- Náhodný klíč (100 pokusů, vzorek 5 000 tokenů): průměr 14,4 %, max 28,2 %. Reálný klíč 31,3 % je jen 3,1 bodu nad náhodným maximem. Vysvětlení: slovník obsahuje velmi krátká slova (`e, lo, le, or, al, pe, po, no, la, se…`), která náhodný klíč trefí často.
- Vnitřní nesrovnalost v papíru: §7.7 uvádí 139 typů, 7 251 tokenů (19,24 % token rate). 7 251 / 51 321 = 14,1 %, ne 19,24 %, a už vůbec ne 93,7 % (to by bylo ~48 000 tokenů). Randomizační test tedy měří jinou podmnožinu než pokrytí v §7.6, pravděpodobně jen 139 typů bez split pravidel.
- Vowel-final: dekodér dává 90,4 %, víc než Marlandových 85,3 %. Je to vlastnost mapování, ne důkaz — pravidla byla navržena tak, aby většina koncovek mapovala na samohlásky (`-dy→le, -y→a, r→e, n→e, l→e`). Marland sám v §7.9 přiznává: 74,1 % dekódovaných slov končí na `-e` vs. italština ~25 %; v §8.1: `e` 26,1 % vs. očekávaných 12,8 %, `i` 0,0 % vs. 10,5 %. Průměrná délka dekódovaného slova: 4,11 (ZL3b) vs. Marland §7.9: 4,62 vs. italština 4,67.

### T3 — Zvěrokruh (9. 12. 2026, `test-zodiac.md`)

Všech 12 diagramů f70v–f73v, sub-folia rozlišena. Znaky odečteny z komentářů v ZL3b: f70v2 Pisces, f70v1 Aries (dark), f71r Aries (light), f71v Taurus (light), f72r1 Taurus (dark), f72r2 Gemini, f72r3 Cancer, f72v3 Leo, f72v2 Virgo, f72v1 Libra, f73r Scorpius, f73v Sagittarius.

Důležité: 12 diagramů, ale jen 10 různých znamení (Aries a Taurus dvakrát, Capricorn a Aquarius chybí — folio 74 chybí).

Testovány všechny definice štítku: @Lz (nymph labels), všechny tokeny na foliu (@Lz + @Cc + @Ri), konkrétně `alaiiin`. Cílová jména předem: moderní italština + latina (`ariete/aries, toro/taurus, gemelli/gemini, cancro/cancer, leone/leo, vergine/virgo, bilancia/libra, scorpione/scorpio/scorpius, sagittario/sagittarius, capricorno/capricornus, acquario/aquarius, pesci/pisces`).

Výsledek ZL3b: 0/12 diagramů, 0/347 @Lz, 0/1 297 tokenů. Náhodná kontrola: průměr 0,03, max 2. IT2a: 1/363 @Lz — `oeaiin → leone` na f72r3.24 (Cancer, ne Leo); očekávané jméno 0/12. Celý korpus: jen 2 tokeny se dekódují na jméno zvěrokruhu (`dyaiin → leone` na f105r, `otara → toro` na f112v — obě Recepty, ne správná folia).

### T4 — Latinské měsíce (9. 12. 2026, `test-latina.md`)

Čitelná slova v rukopisu: `Mars` na f70v2 (Pisces), `Abril` na f70v1 (Aries), `May` na f71v (Taurus). Žádné není italsky (marzo, aprile, maggio); každé je v jiném jazyce (francouzština, španělština, angličtina); v EVA se nevyskytují ani jednou (0×).

Dekódovaný italský měsíc: 0× na všech třech diagramech, 0× v celém korpusu, v obou přepisech. Centrální voynichské slovo vedle `Mars`, `otolal` (f70v2.33), dekóduje na `toleoe`.

**Poctivá výhrada, která tento test oslabuje:** náhodná kontrola dává také 0, protože základní dekodér nikdy nevydá písmena `i` ani `z` — výstupní abeceda je jen `a, c, d, e, g, l, m, n, o, p, q, r, s, t, u, v`. Z 12 italských měsíců jich 11 obsahuje písmeno, které dekodér nikdy nevydá. I Marlandův vlastní slovník obsahuje 5 slov, která jeho klíč nemůže vyprodukovat (`poche, pochi, loche, fora, ha`). Samotná 0 tedy není vyvrácení — je to strukturální mezera klíče, ne selhání na datech. Plný pipeline by musel obsahovat mapování produkující `i`/`z`, která v §3 nejsou.

### T5 — Věty (10. 12. 2026, `test-vety.md`)

Nezávislá měřítka, která Marlandův slovník vůbec nepotřebují: nezávislý italský slovník 60 404 slov (napolux/paroleitaliane, GitHub), funkční slova, větně podobné řádky (≥50 % tokenů ve slovníku), opakované bigramy vs. zamíchaná kontrola, doslovný přepis.

Held-out folia f34r, f99r, f78r, f68r, f101r, f72r. Pozitivní kontrola: skutečná italština z Wikipedie (2 057 tokenů), měřená stejnými metrikami: pokrytí 72,1 %, funkční slova 26,9 %, větně podobné řádky 83,7 %, opakované bigramy 21,8 %.

Výsledek ZL3b, celý korpus: pokrytí 10,7 %, funkční slova 4,9 %. Na f34r 13,4 % / 6,0 % / 0/15 řádků; na f101r 17,3 % / 10,6 % / 0/10 řádků. Náhodný klíč (20 pokusů): f34r průměr 14,0 %, max 20,1 %; f101r průměr 15,0 %, max 26,1 %. Opakované bigramy na úrovni zamíchané kontroly (f101r 5,8 % vs. 8,7 % zamícháno).

Doslovný přepis f34r, řádek 1: EVA `pcheoepchy olar yl yfody okedody shod ololdy dar ytey` → DEC `? loe se ? noedlle pld lolele doe ste`. `?` = token, který dekodér vůbec nedokáže dekódovat (14,1 % korpusu).

## 6. Omezení — souhrn

1. **Jen core klíč.** Všechny testy platí pro základní klíč §3.1–3.3. Plný pipeline se split pravidly nebyl testován, protože není z papíru reprodukovatelný.
2. **Marlandův slovník přepsán ručně** z tabulek papíru (T2). Překlep u 1–2 forem z 173 by změnil pokrytí maximálně o ~1 bod, ne o 62 bodů.
3. **Dekodér je zjednodušení.** Neimplementoval jsem elizi a 7 pozičních pravidel v plném rozsahu (např. `ch→cc` vs. `ch→le` v rootu zjednodušeno na `cc`), ani split pravidla.
4. **Nezávislý slovník je moderní italština, ne středověká benátština** (T5). Funkční slova sdílí středověk s moderní italštinou; rozdíl 72 % vs. 11 % není vysvětlitelný dialektem.
5. **Měsíční slova odečtena z komentářů transkriptorů**, ne z vlastního čtení snímků (T4). Shodují se s běžně uváděnou literaturou.
6. **Počty tokenů se liší podle čištění přepisu** (38 286 vs. 38 817). To vysvětluje ~1 %, ne 32 % rozdílu proti Marlandovým 51 321.
7. **Sign mapping zvěrokruhu odečten z komentářů v ZL3b**, ověřen proti Takahashi / Adelaide (f72v3 = Leo, f72r3 = Cancer).
8. **Nevymýšlel jsem chybějící data.** Kde papír neudává úplný seznam pravidel, uvádím to jako chybějící, ne jako číslo.

## 7. Verdikt

**Základní klíč Marlandovy hypotézy, jak je publikován v §3.1–3.3, se nepodařilo reprodukovat na pěti nezávislých kotvách:**

1. Crib `alaiiin → leone` nevyjde z mapování a stojí na jediném tokenu na špatném foliu.
2. Pokrytí je 31 % místo 93,7 %, na held-out foliích 22–45 % místo 75–91 %.
3. Náhodná kontrola je 2,17× místo 12,3×, náhodné maximum je blízko reálnému výsledku.
4. Zvěrokruh: 0 z 12 diagramů obsahuje své jméno.
5. Věty: dekódovaný text netvoří italské věty podle nezávislého slovníku, funkčních slov ani pořadí slov; je k nerozeznání od náhodného klíče.

**Co to neznamená:** Neznamená to, že rukopis není italsky, ani že plný pipeline s split pravidly nemůže fungovat. Znamená to, že **tento konkrétní důkaz pro italštinu, jak je v papíru, není reprodukovatelný z papíru samotného**.

**Co by verdikt změnilo:** Zveřejněný úplný dekódovací kód a úplný seznam split pravidel, aplikovaný beze změny na held-out folia, s výsledkem: (a) `alaiiin → leone` a ostatní štítky zvěrokruhu na správných foliích, (b) pokrytí nezávislým italským slovníkem řádově nad náhodou, (c) funkční slova a větná struktura na úrovni skutečné italštiny. Důkazní břemeno je na autorovi teze.

## 8. Reproducibilita — inventář souborů

Vše v `~/workspace/voynich/`:

- Zprávy: `test-marland.md`, `test-zodiac.md`, `test-latina.md`, `test-vety.md`, tento protokol `protokol-marland.md`
- Skripty: `test_marland.py`, `test_zodiac.py`, `test_zodiac2.py`, `test_latina.py`, `test_vety.py`, `test_vety_it.py`
- Výsledky (JSON): `marland_ZL3b.json`, `marland_IT2a.json`, `zodiac_ZL3b.json`, `zodiac_IT2a.json`, `zodiac2_ZL3b.json`, `zodiac2_IT2a.json`, `latina_ZL3b.json`, `latina_IT2a.json`, `vety_ZL3b.json`, `vety_IT2a.json`
- Data: `data/ZL3b-n.txt`, `data/IT2a-n.txt`, `data/RF1b-er.txt`, `data/000_README.txt` (staženo 9. 12. 2026 z voynich.nu/data/)
- Nezávislý slovník: `italian_60000.txt` (napolux/paroleitaliane, GitHub, staženo 10. 12. 2026)
- Pozitivní kontrola: `italian_control.json`, `c1.json`, `c2.json` (italská Wikipedie)
- Seedy náhodných kontrol: Marland 7, zvěrokruh 11, latina 11, věty 7
- Předchozí práce v projektu: `voynich-projekt.md` (přehled + statistika), `experiment-zkratky.md` (hypotéza zkratek/operátorů)

## 9. Další kroky (mimo tento protokol)

- **Basrův sinhálský nárok** (Zenodo, květen 2026) — druhá publikovaná teze z přehledu, dosud netestovaná.
- **Návrat k datově odvozeným jednotkám** z experimentu se zkratkami: míchání jen uvnitř folia, segmentace odvozená z dat místo pevných 2 znaků, test gallows-operátorů.
- **Historické zkratky jako kontrola** — srovnání, jak skutečné středověké zkracování (Cappelli, 1200–1450) ovlivňuje předvídatelnost znaků, strukturu slov a chování na začátku/konci řádku; příprava dat je předmětem navazujícího úkolu, ne tohoto protokolu.
