# Lag-2 test — dodatek (exploratorní, stanovený po primárním výsledku)

**Datum:** 12. 12. 2026, po dokončení primárního testu podle
`test-lag2-kriteria.md`, před spuštěním tohoto dodatku.

Primární výsledek (viz `lag2.json`): L2 přebytek 0,0093 (ZL3b) /
0,0089 (IT2a) natu, p = 0 v obou — **pod** předem stanoveným prahem
0,01, takže L2 formálně splněno není a práh se zpětně nemění.
Současně je přebytek nad rozsahem všech 10 simulací G1lr
(−0,0029 až +0,0043).

Možné vysvětlení, které primární test nerozlišuje: směs sekcí/folií.
I kdyby uvnitř každé sekce platil čistý bigramový proces, sdružení
sekcí s různými přechody může vytvořit podmíněnou závislost mezi
koncem slova *i* a začátkem slova *i+2* při daném prostředním slově.

## Exploratorní kontrola (ne mění verdikt L1/L2)

Stejná L2 metrika, ale vrstvy = (přesné prostřední slovo ≥20×, sekce
podle `section_of`), permutace Y uvnitř těchto vrstev, 200 permutací,
seed 42, oba přepisy.

- Pokud přebytek klesne do rozsahu simulací G1lr (≤ 0,0043), je
  reziduum slučitelné se směsí sekcí a nelze ho připsat delší závislosti.
- Pokud zůstane ≥ 0,008 v obou přepisech, směs sekcí ho nevysvětluje
  a reziduum si zaslouží předem registrovaný potvrzovací test
  (např. held-out predikce s a bez slova *i*).
- Mezi tím: nerozhodnuto.
