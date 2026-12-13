# Větný test Marlandova klíče — tvoří dekódovaný text italské věty?

**Datum:** 10. 12. 2026
**Navazuje na:** test-marland.md (9. 12. 2026), test-zodiac.md, test-latina.md
**Testovaná teze:** Marland (březen 2026): rukopis je středověká benátská italština. Pokud ano, dekódovaný text na foliu, které se nepoužilo při tvorbě klíče, musí číst jako italské věty — ne jen jako jednotlivá italsky znějící slova.

## Proč je tohle jiný test než pokrytí

Pokrytí proti Marlandovu vlastnímu slovníku (31 % v minulém testu) je cirkulární: slovník vznikl ze stejných mapování. Tento test proto používá **nezávislá měřítka, která Marlandův slovník vůbec nepotřebuje**:

1. **Nezávislý italský slovník** — 60 404 slov, seznam běžných italských slov (napolux/paroleitaliane, GitHub, staženo 10. 12. 2026). Marlandův slovník se do něj nepromítá.
2. **Funkční slova** — pevný seznam nejčastějších italských funkčních slov (`di, che, e, la, il, lo, le, gli, a, da, in, con, su, per, tra, fra, non, si, un, una, uno, del, della, al, ai, sono, era, più, anche, come, ma, se, o, ne, ci, …`). V každém italském textu tvoří zhruba čtvrtinu až třetinu tokenů. Středověká italština je sdílí s moderní.
3. **Větně podobné řádky** — řádek, na kterém je aspoň 50 % tokenů v nezávislém slovníku.
4. **Opakované bigramy vs. zamíchaná kontrola** — pokud je v textu syntax, stejné dvojice slov se opakují častěji než po zamíchání pořadí tokenů ve foliu. Zamíchání zachová frekvence slov a zničí jen pořadí.
5. **Doslovný přepis dekódovaných řádků** — aby byl výsledek čitelný na první pohled.

## Metodika

- **Dekodér:** stejný core dekodér jako v test-marland.md — pouze publikovaný základní klíč §3.1–3.3, žádná split pravidla. Skript: `~/workspace/voynich/test_vety.py`
- **Data:** ZL3b-n.txt (primární), IT2a-n.txt (replikace).
- **Held-out folia:** f34r, f99r, f78r, f68r, f101r, f72r — stejná folia jako Marlandův slepý test.
- **Pozitivní kontrola:** skutečný italský text z Wikipedie (Erboristeria + Pianta officinale + Farmacia, 2 057 tokenů, staženo přes API 10. 12. 2026), měřený úplně stejnými metrikami.
- **Náhodná kontrola:** 20 náhodných klíčů (seed 7), stejný dekodér, stejný nezávislý slovník, na f34r a f101r.
- **Kritérium úspěchu, odvozené z pozitivní kontroly:** skutečná italština dává pokrytí nezávislým slovníkem ~72 %, funkční slova ~27 %, větně podobné řádky ~84 %. Dekódovaný Voynich by se tomu měl aspoň blížit — ne nutně dosáhnout moderních 72 %, ale být řádově nad náhodou.

## Výsledky — ZL3b

| folio | n | pokrytí nezávislým slovníkem | funkční slova | větně podobné řádky | opakované bigramy (zamícháno) |
|---|---|---|---|---|---|
| f34r | 149 | **13,4 %** | 6,0 % | **0 / 15 (0 %)** | 0,0 % (0,0 %) |
| f99r | 194 | 10,8 % | 3,6 % | 4 / 52 (7,7 %) | 3,6 % (1,2 %) |
| f78r | 295 | 14,6 % | 8,8 % | 3 / 47 (6,4 %) | 10,8 % (9,6 %) |
| f68r | 251 | 10,4 % | 1,6 % | 7 / 90 (7,8 %) | 0,0 % (0,9 %) |
| f101r | 226 | 17,3 % | 10,6 % | **0 / 10 (0 %)** | 5,8 % (8,7 %) |
| f72r | 379 | 8,7 % | 2,1 % | 5 / 84 (6,0 %) | 8,5 % (3,7 %) |
| **celý korpus** | 38 817 | **10,7 %** | **4,9 %** | — | — |
| **pozitivní kontrola (skutečná italština)** | 2 057 | **72,1 %** | **26,9 %** | **246 / 294 (83,7 %)** | 21,8 % |
| **náhodný klíč, f34r** | — | 14,0 % (průměr), max 20,1 % | 4,9 % | — | — |
| **náhodný klíč, f101r** | — | 15,0 % (průměr), max 26,1 % | 7,0 % | — | — |

Replikace na IT2a dává stejné řády: pokrytí nezávislým slovníkem 8,3–14,6 %, funkční slova 1,2–8,8 %, větně podobné řádky 0–8,3 % (f34r 0/15, f101r 0/10).

### Co čísla říkají, bod po bodu

1. **Nezávislý slovník: 10,7 % vs. 72,1 %.** Dekódovaný text je z 89 % složený ze slov, která v běžné italštině neexistují. A to přesto, že Marlandův vlastní slovník dává na stejných foliích 22–45 % — rozdíl mezi 31 % (vlastní slovník) a 11 % (nezávislý slovník) je přesně ta cirkulární část.
2. **Náhodný klíč je stejně dobrý.** Náhodný klíč dává na f34r průměrně 14,0 % pokrytí nezávislým slovníkem, reálný klíč 13,4 %. Na f101r náhodný 15,0 %, reálný 17,3 % — uvnitř rozptylu náhodných klíčů (max 26,1 %). U funkčních slov je to stejné: reálný klíč 6,0 % / 10,6 %, náhodný průměr 4,9 % / 7,0 %.
3. **Funkční slova chybějí.** Skutečná italština má funkční slova v 27 % tokenů, dekódovaný Voynich v 5 %. Věta bez `di, che, e, la, il, non, per` není italská věta — a tady ta slova prostě nejsou. Nejčastější dekódovaná slova jsou `pele` (1 406×), `ple` (1 106×), `doe` (936×), `oe` (917×), `done` (880×) — obsahová slova bez gramatického lešení kolem.
4. **Pořadí nic nepřidává.** Opakované bigramy na foliu jsou na úrovni zamíchané kontroly (f78r 10,8 % vs. 9,6 % zamícháno; f101r dokonce 5,8 % vs. 8,7 % zamícháno). Kdyby dekódovaný text měl syntax, zamíchání by opakování bigramů zničilo. Nezničilo.
5. **Větně podobné řádky: 0–8 % vs. 84 %.** Na f34r a f101r není ani jeden řádek, kde by aspoň polovina slov byla italsky. U skutečné italštiny je to 84 % řádků.

## Doslovný přepis — f34r, prvních 5 řádků (ZL3b)

```
EVA: pcheoepchy olar yl yfody okedody shod ololdy dar ytey
DEC: ? loe se ? noedlle pld lolele doe ste

EVA: ytar sheody o lam octhedy otedy chdain oltey kchy ty
DEC: stoe pelle l ? ? toele pdoe lote acca ta

EVA: qotedy chyty chdaly dar chd otedy qotol okedy dody ody kam
DEC: qutele psta pdoe doe pd toele qutle noele dlle lle ?

EVA: ytedy daiin chey aiin shy chckhy oltchedy otedy dam checthy
DEC: stele done pe one pa ? lotccele toele ? ?

EVA: qoteedy shedy shedy ol okes ar ykeed l chedy otey okaiin
DEC: quteele pele pele lo noel oe saeed e pele toe none
```

A f101r, první řádek (Marlandův slepý test, jím uváděno 75,1 %):

```
EVA: pcheol sheol ol shey qockhol shor yteol sheockhey qpol chear s aiin oleeey qkeey chopcheey checkhey cpheocthy ykchy cheey chekeey dal chey
DEC: peele pele lo pe ? ple stele ? ? peoe l one loeee ? ? ? ? sacca pee peaee doe pe
```

Otazník `?` znamená token, který core dekodér vůbec nedokáže dekódovat (neznámý znak) — v celém korpusu je jich 14,1 %.

## Závěr

**Dekódovaný text na held-out foliích netvoří italské věty.** Ne podle Marlandova slovníku, ale podle nezávislého slovníku, funkčních slov, pořadí slov i pouhého přečtení. Ve všech čtyřech měřítkách je reálný klíč k nerozeznání od náhodného klíče a od zamíchaného textu, a řádově pod skutečnou italštinou.

Tohle je silnější než předchozí test pokrytí, protože nezávisí na Marlandově slovníku ani na tom, jestli je `pele` správně. I kdyby plný pipeline se split pravidly zvedl pokrytí proti vlastnímu slovníku, musel by zároveň vyrobit funkční slova, větnou strukturu a opakované bigramy — a to by muselo být vidět už tady, v pořadí a ve frekvencích.

## Omezení, která musím přiznat

1. **Stejné omezení jako minule: jen core klíč.** Plný pipeline se split pravidly jsem netestoval, protože není z papíru reprodukovatelný. Split pravidla by mohla tokeny rozsekávat jinak — ale aby vznikly věty, musela by systematicky vyrábět právě ta funkční slova a bigramy, které tu chybějí, a to na všech foliích najednou.
2. **Nezávislý slovník je moderní italština, ne středověká benátština.** Skutečný středověký text by měl pokrytí nižší než 72,1 % z pozitivní kontroly — ale funkční slova (`di, che, e, la, il, non, per, con, una, sono`) sdílí středověk s moderní italštinou, a ta tu chybějí stejně. Rozdíl 72 % vs. 11 % není vysvětlitelný dialektem.
3. **Metrika opakovaných bigramů závisí na délce úseku.** Proto ji uvádím jen ve srovnání folio vs. jeho vlastní zamíchaná verze, ne jako absolutní číslo. Celokorpusové číslo (46,9 %) neuvádím jako důkaz — je nafouknuté tím, že pár velmi frekventovaných dekódovaných forem (`pele, ple, doe`) se opakuje napříč folii, ne syntaxí uvnitř folia.
4. **f99r má většinou velmi krátké řádky** (často 1 slovo, popisky), takže metrika větně podobných řádků je tam slabší. Celkový závěr na ní ale nestojí — na f34r a f101r s normálními řádky je 0 %.
5. **Pozitivní kontrola je moderní Wikipedie, ne herbář z 15. století.** Je to kalibrace metrik, ne tvrzení, že Voynich má znít jako Wikipedie. Kalibrace ukazuje, jak vypadá italský text na těchto metrikách — a dekódovaný Voynich vypadá ve všech z nich jako náhoda.

## Co dál

Marlandova linie je teď otestovaná čtyřmi nezávislými kotvami (crib, pokrytí, zvěrokruh, věty) a ve všech selhává na core klíči. Logické další kroky, pokud v tom chceš pokračovat:

- **Basrův sinhálský nárok** — druhá publikovaná teze z přehledu, dosud netestovaná.
- **Test, jestli dekódovaný text vůbec tvoří věty v jakémkoli jazyce** — tj. nechat stranou italštinu a testovat jen vnitřní strukturu dekódovaného textu (opakování, syntax).
- **Nechat Marlanda být a vrátit se k datově odvozeným jednotkám** z experimentu se zkratkami (míchání jen uvnitř folia, segmentace odvozená z dat).

---
*Skripty: ~/workspace/voynich/test_vety.py, test_vety_it.py; výsledky: vety_ZL3b.json, vety_IT2a.json, vety_log.txt; slovník: italian_60000.txt (napolux/paroleitaliane); pozitivní kontrola: italian_control.json, c1.json, c2.json (Wikipedie IT).*
