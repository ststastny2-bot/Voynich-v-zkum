# Test latinských měsíců jako kotvy pro Marlandův klíč

**Datum:** 9. 12. 2026
**Navazuje na:** `test-marland.md` (základní klíč nedal crib ani pokrytí) a `test-zodiac.md` (0/12 diagramů).
**Tento test:** Rukopis obsahuje tři čitelná slova v římské abecedě — měsíce na zvěrokruhových diagramech. Jsou to plaintext, ne voynichština. Obsahuje voynichský text na těchže diagramech po dekódování italské jméno měsíce?

## Kotva — co je v rukopisu čitelné

Odečteno z komentářů v `ZL3b-n.txt` (transkriptorovy popisy obrázků, ne EVA tokeny):

| Diagram | Folio | Čitelné slovo | Jazyk / význam | Znamení a jeho období |
|---|---|---|---|---|
| Pisces (Ryby) | f70v2 | **Mars** | francouzsky březen | Ryby 20. 2.–20. 3. |
| Aries, tmavý (Beran) | f70v1 | **Abril** | španělsky duben | Beran 20. 3.–20. 4. |
| Taurus, světlý (Býk) | f71v | **May** | anglicky květen | Býk 20. 4.–20. 5. |

(ZL3b řádky ~3460, ~3516, ~3581.)

Tři důležité fakty už před jakýmkoli dekódováním:

1. **Žádné z těch tří slov není italsky.** Italsky je březen *marzo*, duben *aprile*, květen *maggio*.
2. **Každé je v jiném jazyce** — francouzština, španělština, angličtina. To je známá zvláštnost rukopisu, ne můj objev.
3. **Nejsou to EVA tokeny.** V tokenovém proudu ZL3b ani IT2a se `mars`, `abril` ani `may` nevyskytují ani jednou (0×). Dekodér je tedy nemůže „dekódovat" — jsou to čitelná slova vedle voynichského textu.

Pro úplnost: další čitelný text v římské abecedě je na f1r — sekvence připomínající abecedu `a, b, c, d, e, f, g, h, i, (j chybí) k, … o, p, q, r` v pravém okraji a podpis „Jacobus de Tepenecz" dole na foliu. Ani ten není italský text.

## Metodika

Skript: `~/workspace/voynich/test_latina.py`
Data: ZL3b-n.txt (primární), IT2a-n.txt (replikace). Sub-folia rozlišena (f70v2 ≠ f70v1).
Dekodér: stejný základní Marlandův dekodér jako v `test_marland.py` (§3.1–3.3).
Seed náhodné kontroly: 11.

**Cílová jména — předem, před dekódováním:** italské měsíce `gennaio, febbraio, marzo, aprile, maggio, giugno, luglio, agosto, settembre, ottobre, novembre, dicembre`. Očekávané na diagramech: f70v2 → `marzo`, f70v1 → `aprile`, f71v → `maggio`. Kontrolně i latinské tvary `martius, aprilis, maius` a původní tvary `mars, abril, may`.

**Předem dané kritérium úspěchu:** očekávané italské jméno měsíce alespoň na většině ze 3 diagramů; náhodná kontrola ~0.

## Výsledky — ZL3b (primární)

| Diagram | Tokenů | Dekódováno | Očekávané jméno | Jakýkoli italský měsíc | Latinský / původní tvar |
|---|---|---|---|---|---|
| f70v2 Pisces | 129 | 115 | `marzo`: **0×** | **0** | 0 |
| f70v1 Aries | 85 | 72 | `aprile`: **0×** | **0** | 0 |
| f71v Taurus | 99 | 84 | `maggio`: **0×** | **0** | 0 |

**Celý korpus (ZL3b, N = 38 817):** dekódovaný italský měsíc **0×** — ani jeden z dvanácti měsíců se nevyskytuje ani jednou. IT2a replikace (N = 37 759): totéž, **0×**.

**Centrální voynichské slovo vedle „Mars":** na f70v2 je ve středu diagramu, vedle dvou ryb a slova Mars, voynichské slovo `otolal` (lokus f70v2.33, @Lz). Dekodér dává `otolal → toleoe` — ne měsíc, ne ryba, ne nic rozpoznatelného. Na f70v1 a f71v žádný centrální voynichský lokus v transkripci není.

## Pozor — proč je 0 tentokrát slabší důkaz, než vypadá

Náhodná kontrola (100 náhodných klíčů, stejný dekodér): hity italských měsíců na 3 diagramech **průměr 0,00, max 0**; v celém korpusu **průměr 0,00, max 0**. Reálný klíč je tedy na tomto testu **k nerozeznání od náhodného** — ale ne proto, že by test byl snadný a klíč selhal, nýbrž proto, že test je pro tento dekodér **v principu nedosažitelný**:

Výstupní abeceda základního dekodéru (ZL3b, 33 341 dekódovaných tokenů) je jen **a, c, d, e, g, l, m, n, o, p, q, r, s, t, u, v**. Nikdy nevydá **b, f, h, i, j, k, w, x, y, z**. (Písmeno `u` jen jako součást `qu`, `m` jen 31× z onsetu `cfh→mo`, `g` jen 170× z `ckh→go`, `v` jen 116×.)

Z 12 italských měsíců jich **11 obsahuje písmeno, které dekodér nikdy nevydá**:

| Měsíc | Chybějící písmeno |
|---|---|
| gennaio, aprile, maggio, giugno, luglio, dicembre | `i` |
| febbraio | `f`, `b`, `i` |
| marzo | `z` |
| settembre, ottobre, novembre | `b` |

Zbývající `agosto` sice písmena má, ale v celém korpusu se dekódované `agosto` nevyskytuje ani jednou — a `g` umí dekodér vydat jen na začátku slova z onsetu `ckh`, takže ani `agosto` není dosažitelné touto cestou.

Stejný problém se týká i Marlandova vlastního slovníku: z 196 slov v seznamu, který jsem přepsal z papíru v `test_marland.py`, jich **5 obsahuje písmeno, které základní klíč nikdy nevydá** — `poche, pochi, loche, fora, ha`. Jeho vlastní slovník tedy obsahuje slova, která jeho základní klíč nemůže vyprodukovat.

A Marland to sám přiznává v papíru (§7.9): dekódované `i` má **0,0 %** místo očekávaných 10,5 % v italštině, `e` 26,1 % místo 12,8 %. To není náhoda dekódování — je to strukturální vlastnost klíče z §3.

## Závěr — poctivě

**Latinská kotva Marlandův klíč nepodporuje, ale samotná 0 není vyvrácení.** Správná interpretace je ostřejší a zároveň poctivější:

1. Jediná čitelná slova v rukopisu **nejsou italsky a jsou ve třech různých jazycích**. To samo o sobě nepopírá šifrovanou italštinu ve voynichském textu — měsíce mohly být dopsány jinou rukou nebo jindy — ale je to fakt, který by italská hypotéza měla vysvětlit, ne ignorovat.
2. **Základní klíč z §3.1–3.3 nemůže italské měsíce vyprodukovat ani v principu**, protože nikdy nevydá `i` ani `z`. To je strukturální mezera klíče, ne selhání na konkrétních datech. Plný pipeline by musel obsahovat mapování produkující `i`/`z`, která v §3 nejsou — a pak by 0 na měsících byla chyba publikovaného klíče, ne důkaz proti italštině jako takové.
3. Centrální slovo `otolal → toleoe` vedle čitelného `Mars` nic nepotvrzuje.

**Co by klíč zachránilo:** zveřejněný úplný pipeline, který (a) umí vyprodukovat `i` a `z` a (b) dá `marzo` na f70v2, `aprile` na f70v1 a `maggio` na f71v. Bez toho je latinská kotva pro základní klíč nedosažitelná — a to je samo o sobě výsledek, který stojí za zaznamenání.

## Omezení

1. Měsíční slova jsou odečtena z komentářů transkriptorů, ne z mého vlastního čtení snímků. Ověřil jsem je jen proti ZL3b; shodují se ale s běžně uváděnou literaturou o rukopisu.
2. Test předpokládá, že by voynichský text na diagramu měl měsíc obsahovat. Je možné, že měsíc je jen v čitelném slově a voynichský text říká něco jiného — pak by 0 nebyla chyba klíče. Bod 2 závěru (nedosažitelnost `i`/`z`) tím ale není dotčen: ten platí bez ohledu na to, co text na diagramech říká.
3. Dekodér je zjednodušený core dekodér. Plný pipeline se split pravidly by mohl vydat jiná písmena — ale právě to by musel papír ukázat.

---
*Skript: ~/workspace/voynich/test_latina.py; výsledky: ~/workspace/voynich/latina_ZL3b.json, latina_IT2a.json*
