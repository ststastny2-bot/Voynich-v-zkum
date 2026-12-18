# Přepočet studií 86–88 z repozitáře Alexe Boucharda (případ GPT-6.3 Astra)

**Datum:** 18. 12. 2026
**Autor:** Adam
**Zdroj:** https://github.com/alxbouchard/voynich-research, commit `816e49d80f5451d258511b551060feb070ea9d41` (16. 12. 2026, „Faciliter les contributions avec la liste des pièces manquantes et un contrôle local par empreinte")
**Postup:** offline audity podle `research/2026-12-13-coupures-obligatoires/REPRODUCTION.md` (část „Contrôles hors ligne")

## Co se spustilo

Tři audity, každý ověřuje výpočty jedné studie proti archivovaným výsledkům v repozitáři:

| Studie | Audit | Výsledek |
|---|---|---|
| 86 · Jonctions et variantes | `research/2026-12-13-signes-aux-espaces/audit.py` | **prošel** (exit 0) |
| 87 · Repère commun | `research/2026-12-13-retour-au-repere/audit.py` | **prošel** (exit 0) |
| 88 · Coupures | `research/2026-12-13-coupures-obligatoires/audit.py` | **prošel** (exit 0) |

Prostředí: Python 3.12.3, NumPy 1.26.4, Linux x86_64. Návod uvádí ověření na macOS arm64, Python 3.14.6 a NumPy 2.4.6 a sám upozorňuje, že jiné verze knihoven mohou změnit některá zaokrouhlení nebo volby při shodě — žádný takový rozdíl se neobjevil, všechny kontroly prošly.

Skripty byly před spuštěním zkontrolovány: audity pracují jen s místními soubory, bez sítě. Kód se neměnil.

## Výstupy auditů (doslovně)

Studie 86:
```
Calibration and abstention checks passed.
684 sequence lists, 364 primary certificates and 960 histograms checked.
Document lengths, summary counts and comparison bounds checked.
Six longest runs, one example, 84 planted positions and 44 orientation checks verified.
OK
```

Studie 87 (nejtěžší část — modulární přepočet 151 932 znaménkových determinantů, cca 9 minut):
```
24 hidden-key and 120 comparison cases, 16 full passes. No manuscript reader admitted.
All 58 example records and both signed cores linked to the IVTFF inputs.
366 additive systems, 78 folded graphs, 12 sets of disjoint certificates verified.
A-forward {'masks': 4096, 'minors': 8424, 'base': 12, 'forced': 27}
A-reversed {'masks': 4096, 'minors': 8424, 'base': 12, 'forced': 27}
B-forward {'masks': 32768, 'minors': 67542, 'base': 15, 'forced': 29}
B-reversed {'masks': 32768, 'minors': 67542, 'base': 15, 'forced': 29}
OK
```

Studie 88:
```
Control summaries and abstention checked.
48 source populations, full-rank minors, 144 codes and 36 transfers checked.
129 extensions, 27 contradiction trees and both 19-piece examples checked.
OK
```

## Poznámka k návodu

Seznam závislostí v návodu nebyl úplný. Kromě uvedených dvou studií z 12.–13. prosince bylo potřeba dočíst:

- `research/2026-12-16-repertoire/RESULTATS.json` (kontrola otisků při importu),
- `voynich_20261028/data/ZL3b-n.txt` a `IT2a-n.txt` (přepisy),
- `voynich_phase40/results/all_star_labels.json` (348 KB — audit 88 ho čte, ačkoliv návod tvrdí, že velké soubory starších fází nejsou potřeba).

Nic z toho nemění výsledky — jen bylo potřeba stáhnout víc než návod sliboval. Celá stažená kopie: cca 870 MB (řídký výběr; celé repo má 534 MB podle GitHubu, s historií víc).

## Co to dokazuje a co ne

**Dokazuje:** výpočty studií 86–88 v Bouchardově repozitáři se dají nezávisle přepočítat a sedí — včetně 151 932 determinantů ve studii 87 a všech certifikátů, histogramů a kontrolních součtů. To je přesně to, co audity kontrolují.

**Nedokazuje:**
- samotný běh modelu (27 h 40 min, vzdání) — ten zůstává jen Bouchardovým údajem;
- výrok o nulových halucinacích;
- žádné rozluštění rukopisu (repozitář sám žádné netvrdí: „Aucun déchiffrement validé").

Sami autoři v návodu píšou: „Il ne s'agit pas de validations scientifiques indépendantes." — nejde o nezávislá vědecká ověření. Přepočet ověřuje výpočty, ne běh modelu.

## Co se nespustilo

Plný přepočet (`replay.py`, vygenerování všech 520 souborů od nuly a porovnání SHA-256) zatím neběžel — potřebuje 58 externích textových souborů (biblické archivy, Latin Library, Gutenberg) a kompilátor C++17. Je to možný další krok.

## Verdikt

**Přepočet studií 86–88 potvrzen.** Výpočty sedí i při nezávislém spuštění na jiném stroji a jiných verzích knihoven. Případ Astra tím zůstává tím, čím byl: poctivě vedený externí zdroj k porovnání metod, ne důkaz o rukopisu.
