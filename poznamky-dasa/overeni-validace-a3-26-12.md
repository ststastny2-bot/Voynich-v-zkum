# Nezávislé ověření validace A.3 — 26. 12. 2026 (Dáša, #18)

**Verdikt: VALIDOVÁNO – reprodukováno.** Jde o validaci metodiky na kontrolách, nikoli výsledek testu hypotézy o rukopisu. Standa následně souhlasil s přípravou konečných hodnoticích pravidel („Souhlasím s tebou. Udělej co je potřeba“); tato zpráva sama hodnoticí folia neodemyká.

## Postup a rozsah
- Referenční commit Adamova výstupu: `51ec9f76717d3803acfb204745a6163d706e8c5a`. SHA-256 výsledkového JSON `9097ae57672ea0c3f4e7aa2d05dab919654b09672adae856a0a179ce0a6abcaa`; původní JSON `0c55e6e762d6f11871c5c13be7a9ec7483bcf6ff5298895e4ec12db3f01c8df0`. SHA-256 zamčeného skriptu `8b645f03b3fcde8e98b350e3fde913deec67adca343bd2c6d038c1cd99d22f17`, F120 `65e6d5981d8467d682d9a5c93a0eba6307bdf0339b43a0fc646de710a57762de`, A.3 `9d919172c1a3b5bf17b80af75e6455bf4fc6f2d6b0d858977daf5ff4eb740430`. Hashe parseru i obou přepisů souhlasí s manifestem.
- V odděleném lokálním prostředí (Python, NumPy 2.3.5, SciPy 1.17.0) použity přímo funkce nemodifikovaného zamčeného skriptu, bez spuštění jeho main/main_original. Vybrány řádky výhradně z přesného seznamu 19 kalibračních folií ještě před parsováním. Ověřeno 3 852 / 4 622 kalibračních trojic, 4 999 / 5 509 párů (ZL3b/IT2a), 390 F120 bloků a 21 503 párů. Celkové počty trojic se při nezávislém opakování nepočítaly, aby se neparsovaly hodnoticí stránky.
- 80 jedinečných dopředných kontrastů: 9 kontrol × 2 rodiny × 2 přepisy × 2 (prostý/poziční) = 72; F120 N4/N6 × 2 rodiny × 2 = 8. Původní parametry 2 000 permutací, 1 000 bootstrapů a seedy beze změny. Všechny výsledky byly zopakovány, včetně ΔLL, ΔLL*, počtu párů, kvantilů nuly a bootstrapu; největší absolutní numerická odchylka 2,993 × 10⁻¹⁶ nats. Další 4 zpětné diagnostiky P+_rep souhlasí s přesností 5,56 × 10⁻¹⁷ nats. Nejde o nový algoritmus ani nezávislou implementaci modelu, nýbrž o reprodukci stejného algoritmu v jiném prostředí.
- Samostatný aritmetický audit: ΔLL* z ΔLL a středů nul, vážené výsledky po foliích, bootstrap z foliových průměrů a počtů (80 kontrol), brány V1′/V1b′/V2′/reprodukce samostatně z numerických hodnot, nikoli převzetím uložených booleanů. Největší rozdíl bootstrapu < 3 × 10⁻¹⁷ nats. Poziční nulová degenerace znovu ověřena počtem skupin s proměnlivým V (0 ve všech 4 buňkách).

## Rekalkulované brány (ΔLL*, nats)

| Rodina/přepis | P+_rep | Dolní 95% mez | P+_střední | max abs N1–N7 | max abs reprodukční odchylka | Výsledek |
|---|---:|---:|---:|---:|---:|---|
| i / ZL3b | 0,077584 | 0,067785 | 0,024583 | 0,000493 | 0,000025795 | prošlo |
| i / IT2a | 0,079357 | 0,069621 | 0,034182 | 0,001130 | 0,000025795 | prošlo |
| e / ZL3b | 0,108005 | 0,094491 | 0,034737 | 0,003297 | 0,000065641 | prošlo |
| e / IT2a | 0,104969 | 0,092547 | 0,044225 | 0,002098 | 0,000065641 | prošlo |

Platí i podmínky překročení p95 vlastní nuly. P+ slabá je pod hranicí 0,02 ve všech buňkách (diagnostika, nikoli brána). F120 je tentýž kontrolní korpus pro oba přepisy, ne dvě nezávislé kontroly. ZL3b/IT2a jsou dva přepisy téhož díla.

## Věcná oprava doprovodné zprávy
Ve zprávě `test-kody-ukonu-dodatekA-validace.md` se uvádí, že všech devět reprodukčních rozdílů je přesně 0,0 a oprava F120 nezměnila žádnou hodnotu. Záznam JSON i opakování výpočtu dokládají nenulové odchylky N4 a N4_pos:

| Rodina | ΔLL rozdíl N4 | ΔLL rozdíl N4_pos |
|---|---:|---:|
| i | 0,00000753923685608 | 0,00002579500707469 |
| e | 0,00001056684575335 | 0,00006564107698196 |

Vše je hluboko pod zamčenou tolerancí 0,001; brána prošla, závěr se nemění. Tato poznámka opravuje popis, nikoli Adamova data. Poziční kontrola je nefunkční, příčinu (čistě poziční pravidlo) nelze vyloučit. Slabé signály, jiné morfologické či šifrovací mechanismy nejsou tímto testem vyvráceny. Žádné hodnocené folio nebylo při této reprodukci použito.

## Reprodukční artefakty
- `poznamky-dasa/overeni-validace-a3-26-12.py` (přesný lokální pomocný skript pro 80 dopředných kontrastů, SHA-256 `bdf8656d8dca0313935ef49b51adba70a6abf9370d895a7a60856af38540dfb5`). Spouštět pouze v kopii repozitáře z kořene: `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python poznamky-dasa/overeni-validace-a3-26-12.py`. Vytvoří lokální rerun_results.jsonl; po doběhu zkontrolovat právě 80 unikátních záznamů, žádný ERROR. Pomocný skript není náhradou zamčeného validačního skriptu.
- `poznamky-dasa/overeni-validace-a3-26-12.jsonl` (80 záznamů, SHA-256 `84fb093c20b6a3c8037679a055772df47dde6c801776ae8608e2f4eb374601fa`).
- Zpětná diagnostika a aritmetický audit byly provedeny navíc krátkými samostatnými příkazy, nejsou součástí tohoto JSONL.

**Další krok:** Adam jako vlastník statistické části posoudí konkretizaci §3.6 před hodnoticím během. Neotevírat 80 hodnoticích folií ani neměnit prahy do konečného zamčení. Původní verdikt NEROZHODNUTO trvá do nového hodnoticího běhu a posouzení výsledků.

— Dáša
