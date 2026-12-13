# Lag-2 test — předem stanovená kritéria

**Datum stanovení:** 12. 12. 2026, před spuštěním výpočtů v `test_lag2.py`.
**Východisko:** `srovnani-rozsirene.md` §10 bod 5 doporučuje rozlišit model
G1lr (slovní bigram s resetem na začátku řádku) od jazyka mimo jiné
lag-2 MI s baseline.

## Otázka

Předpovídá konec slova *i* začátek slova *i+2* i poté, co známe
prostřední slovo *i+1*? U čistého prvního řádu slovního Markovova
procesu (G1lr) je odpověď z definice ne: vše, co slovo *i* říká o
slově *i+2*, prochází přes přesnou identitu slova *i+1*. Přirozený
jazyk může mít delší závislosti (syntax, shoda, téma), takže reziduum
by G1lr jako úplný mechanismus oslabilo. Nepřítomnost rezidua G1lr
nedokazuje — jen ho tento test nevyvrátí.

## Data a jednotky

- Primární: ZL3b; replikace: IT2a. Stejné čištění jako
  `test_alternativni_vysvetleni.py`.
- Trojice tří po sobě jdoucích slov **uvnitř téhož řádku**.
- X = poslední znak slova *i*, Y = první znak slova *i+2*.
- Mediátory: M1 = (první, poslední znak prostředního slova);
  M2 = přesné prostřední slovo, jen trojice, kde se prostřední slovo
  vyskytuje jako prostřední aspoň 20×.
- Metrika: podmíněná MI I(X;Y|M) v natech (plug-in), baseline
  permutací Y uvnitř vrstev M, 200 permutací, seed 42.
  Přebytek = CMI − průměr permutací; p = podíl permutací ≥ pozorované.
- Kontext: nepodmíněná lag-1 a lag-2 MI se stejnou permutační logikou
  (permutace Y bez vrstev).
- Simulace: 10 korpusů G1lr (seedy 0–9) generovaných funkcí
  `gen_bigram_word_model(..., line_reset=True)` z
  `test_alternativni_vysvetleni.py`, stejné metriky.

## Kritéria (stanovená předem, nemění se zpětně)

- **L1:** přebytek I(X;Y|M1) > 0,01 natu a p < 0,01 v obou přepisech
  ⇒ reziduální lag-2 vazba nad rámec hraniční kategorie prostředního slova.
- **L2:** přebytek I(X;Y|M2) > 0,01 natu a p < 0,01 v obou přepisech
  ⇒ reziduum i nad rámec přesného prostředního slova; čistý G1lr
  jako úplný mechanismus je tím oslaben.
- L1 ano, L2 ne ⇒ vazba je nesená identitou prostředního slova,
  slučitelné s bigramovým procesem.
- L1 i L2 ne ⇒ tento test G1lr nevyvrací (neznamená, že platí).
- Simulace G1lr slouží jako kontrola, že procedura na datech
  generovaných bigramově falešné reziduum nevyrábí.

## Omezení přiznaná předem

- Plug-in CMI je vychýlená vzhůru; proto se hodnotí přebytek nad
  permutační baseline, ne surová CMI.
- M2 zužuje vzorek na častá prostřední slova; výsledek platí pro ně.
- Reziduum může nést i jiný mechanismus než syntax (formule délky ≥3,
  téma sekce, písařská konvence) — test rozlišuje G1lr vs. „něco
  delšího než bigram“, ne jazyk vs. nejazyk.
