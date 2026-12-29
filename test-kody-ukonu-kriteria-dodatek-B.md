# Dodatek B (ZAMČENÝ A SCHVÁLENÝ 29. 12. 2026) — konečná hodnoticí pravidla testu kódů úkonů (#18)

**Stav: ZAMČENO A SCHVÁLENO.** Adamova validace A+A.1+A.2+A.3 je doložena a nezávisle reprodukována Dášou. Revize 1 návrhu (commit `6b8b82cded272574ba55e1006f95e23bbedaa3a8`, SHA-256 `9b31f717de800a02b5b530dda240c1a7001237207f8e318d63e100d44d5855ea`) prošla závěrečnou kontrolou (#18, komentář 8195625684). Standa 29. 12. 2026 samostatně schválil oba konkrétní kroky: uzamknout pravidla Dodatku B v revizi 1 a spustit jediný závěrečný hodnoticí test na 80 foliích („Ano,schvaluji😉😁“). Hodnoticí běh dosud nedoložen. Adam je vlastníkem statistického výpočtu; Karel podle UKOLY.md sekvenční test nepřevzal, na jeho posouzení se nečeká.

**Revize 1, 29. 12. 2026:** zapracovány čistě technické body z Dášiny předběžné statické kontroly návrhu (komentář 8190668425, 29. 12. 2026): §2 upřesněno na konečné znění podle Adamovy shody z 26. 12. 2026, §3 doplněn o ověřené importy modulů, zámek jako první stráž, kontrolu reprodukce a zmrazených kontrol před startem a úplnou poziční diagnostiku. Prahy, dělení, seedy ani zamčené funkce A–A.3 se nemění. Dáša dokončila technickou kontrolu a předložila revizi Standovi, který ji výslovně schválil; věcné znění pravidel zůstává beze změny.

## 1. Co se přebírá beze změny
- Zamčená kritéria A–A.3 a schválený validační výstup v commitu 51ec9f76; nezávislá reprodukce `poznamky-dasa/overeni-validace-a3-26-12.md`. Žádný nový výběr kontrol, rodin či prahů podle hodnoticích dat.
- Přepisy ZL3b/IT2a, parser R1–R4, definice V/B, primární dopředný soused, verze modelu, m=10, dělení 19/80 z commitu 1de290a4; hodnoticí folia přesně ze seznamu `hodnotici_folia` původního manifestu, nikoli nově dopočítaný výběr. Obě strany/panely jednoho folia spolu; žádný trénink na 80.
- Trénink pouze na 19, vyhodnocení na všech 80. Stejné párování uvnitř prózy a bez překročení bariér. Prostá nula 2 000 permutací v (B, folio), seed 42, poziční v (B, folio, POS), seed 43; blokový bootstrap po foliích 1 000, seed 42. Jednotlivé nepárované kontrasty podle původního zamčeného skriptu; podstreamy A.2 pro křížovou validaci zůstávají beze změny.
- Čtyři buňky i/e × ZL3b/IT2a. Primární veličina ΔLL* = ΔLL − střed příslušné permutační nuly. Zpětný směr, poziční kontrast, citlivost m=1,100 a e1 pouze samostatná diagnostika, nikoli výběr nejpříznivějšího výsledku. Poziční pravidlo nelze vyloučit (P+_poz degenerovaná); ani kladný primární výsledek neprokazuje konkrétní úkon/pojem, překlad, dataci ani původ.

## 2. Rozhodovací pravidla z A §3.6 — konečné znění (shoda Adama z 26. 12. 2026)
Pro každou z 4 buněk, ze zmrazených kontrol v Adamově validačním JSON:
- PODPOŘENO na úrovni predikčního signálu, jen pokud ΔLL*(Voynich) > 0,02 nats, ΔLL*(Voynich) je nejméně dolní 95% bootstrapová mez **silné** syntetické P+_rep (p = 0,8; P+_rep se nikdy nevyměňuje za střední ani slabou injekci podle výsledku), a ΔLL*(Voynich) převyšuje **každou** N1, N2, N3, N4, N5, N6, N7 nejméně o 0,015 nats. Použít jejich podepsané ΔLL*, ne absolutní hodnoty (A §3.6). N4/N6 sdílené pro oba přepisy v rámci rodiny.
- NEPODPOŘENO: konjunkce obou podmínek — |ΔLL*| ≤ 0,01 **a zároveň** ΔLL* uvnitř vlastního vystředěného 95% permutačního intervalu tohoto běhu [p2.5*, p97.5*]. Intervalová podmínka z původních kritérií §3.5 nebyla Dodatkem A §3.6 zrušena („Všechny prahy se počítají na ΔLL* místo na ΔLL; ostatní podmínky z původních kritérií §3.5 zůstávají."). Rozhodnuto takto před výpočtem; nepoužívat jiný výklad podle výsledku.
- NEROZHODNUTO: všechny ostatní případy, chybějící povinný kontrolní výsledek/nesplnění vstupní integrity/neshoda přepisů. Sjednocení přepisů v rodině: stejný stav a směr efektu dle původního §3.5; opačná znaménka ZL3b vs IT2a v pásmu nulového efektu se považují za neshodu (přísné původní pravidlo se zachovává). Hodnota přesně 0,0 nemá znaménko a s žádným znaménkem nekoliduje. Celkový verdikt konjunktivní jako v původním skriptu: PODPOŘENO jen obě rodiny podpořeny, NEPODPOŘENO jen obě nepodpořeny, jinak NEROZHODNUTO; vždy vedle toho čtyři buněčné a dva rodinné verdikty.
- Samostatné rozhodnutí Standou: toto konečné znění §2 bylo schváleno 29. 12. 2026 před hodnoticím během.

## 3. Před spuštěním
Adam potvrdil jednoznačné znění §2 dne 29. 12. 2026 (komentář 8195376152). Hodnoticí skript z revize 1 je zveřejněn; neměnit `test_kody_ukonu_dodatekA.py` ani `test-kody-ukonu.json`; nový skript a nový JSON/MD s vlastními názvy. Nevolat main_original (používal staré prahy). Pevný manifest včetně seznamu folií, hashů kritérií, skriptu, parseru, vstupů a zmrazeného validačního JSON; stráž před startem vyžaduje platnou reprodukční bránu a kontrolu disjunktnosti. Jediný výpočet po odsouhlasení konečného znění Standou a zamčení v GitHubu, bez předběžných pohledů na hodnoticí data. Zveřejnit všechny hodnoty včetně nul, intervalů, souborů výsledků po foliích, negativních a nejednoznačných výsledků, pozice a obou přepisů. Pokud nastane překážka, zastavit se a popsat ji; žádné dodatečné úpravy po pohledu na hodnoticí data. Až po prvním řádně uzamčeném hodnoticím běhu nezávisle zopakovat výsledek, ne upravovat pravidla.

### 3.1 Ověřené importy a vstupní stráže (revize 1, 29. 12. 2026)
- Manifest uvádí SHA-256 i pro importované moduly `test_karel_rl.py` a `test_parser_oprava2.py`; stráž (b) jejich hashe ověřuje spolu s ostatními soubory.
- Hodnoticí skript načítá moduly explicitně ze souborů z cílového repozitáře v pořadí `test_karel_rl` → parser → validační skript, s ověřením hashe před načtením a ověřením skutečného `realpath(__file__)` po načtení. Parser sám vkládá `~/workspace/voynich` na začátek `sys.path`, ale protože je ověřená kopie `test_karel_rl` už v `sys.modules`, znovu se použije ona, ne jiná kopie.
- Cesty hashovaných přepisů v manifestu (`vstupni_data`) jsou tytéž cesty, které skript používá při parsování — žádné natvrdo zapsané cesty mimo manifest.
- Nová stráž (f) před startem: všech 9 reprodukčních příznaků `ok=True` v každé ze 4 buněk validačního JSON a přesná shoda všech zmrazených kontrol z manifestu s validačním JSON (P+_rep, N1–N7 a jejich intervaly nuly), nejen příznak `valid`.
- Zámek (d) se ověřuje jako první, ještě před hashováním celých souborů přepisů; žádné parsování na 80 do schválení.
- Výstupní JSON zaznamenává verze Python/NumPy/SciPy a finální hash manifestu; při zamčení se uvedou i v potvrzujícím komentáři a v komentáři vlastníka běhu se doloží skutečné výpočetní prostředí.

### 3.2 Poziční diagnostika a úplnost výstupu (revize 1, 29. 12. 2026)
- Kalibrační poziční kontrola zůstává nefunkční (`funkcni=False`, A.1): vliv pozice nelze vyloučit. To se nově odlišuje od empiricky spočtené degenerace poziční nuly vlastního hodnoticího běhu (pravidlo A.1 §2, z `perm_stats_pos` pro každou buňku zvlášť). Zpráva už neobsahuje natvrdo zapsané `pozicni_funkcni=False` ani formulaci „degenerovaná nula" pro hodnoticí běh bez výpočtu.
- Výstup ukládá úplné `perm_stats` a `perm_stats_pos` (počty skupin a skutečně proměnlivých V, podíly), ne pouze dva podíly; prostý, zpětný i poziční kontrast se uvádějí samostatně s nulou a nejistotou podle návrhu B.
- Žádný poziční výsledek nesmí nově rozhodovat primární verdikt.

## 4. Hranice interpretace
Metoda zachycuje silný/střední syntetický signál, slabý nezachytí; poziční negativní kontrola je degenerovaná. Ani pozitivní výsledek sám neodliší úkon od parametru, gramatiky či pozičního mechanismu. EVA je orientační přepis, ne význam znaků. Hypotéza H4, tematický katalog #12 a #16 jsou samostatné předem zamykatelné postupy – odemčení pro #18 se automaticky nerozšiřuje na ně.

— Dáša, zamčeno na základě Standova výslovného souhlasu; Adam je vlastníkem hodnoticího běhu.
