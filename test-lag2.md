# Lag-2 test — je ve Voynichovi závislost delší než bigram?

**Datum:** 12. 12. 2026 · **Kritéria předem:** `test-lag2-kriteria.md`
(+ exploratorní dodatek `test-lag2-dodatek-kriteria.md`)
**Skripty:** `test_lag2.py`, `test_lag2_dodatek.py` ·
**Výsledky:** `lag2.json`, `lag2_dodatek.json` · Seed 42, 200 permutací

## Otázka

Rozšířené srovnání (`srovnani-rozsirene.md` §10) nechalo otevřené, zda
voynichský otisk vysvětluje slovní bigram s resetem na začátku řádku
(G1lr), nebo něco s delší závislostí. U čistého G1lr konec slova *i*
o začátku slova *i+2* neříká nic navíc, známe-li přesné prostřední
slovo *i+1*. Test měří podmíněnou MI I(konec *i* ; začátek *i+2* |
prostřední slovo) na trojicích uvnitř řádku, přebytek nad permutační
baseline (permutace uvnitř vrstev mediátoru).

## Výsledky (přebytek nad baseline, naty)

| Míra | ZL3b | IT2a | G1lr simulace (10 seedů) |
|---|---|---|---|
| lag-1 MI (kontext) | 0,1266 (n=33 081) | 0,1193 (n=32 566) | — |
| lag-2 MI nepodmíněná | 0,0089 (n=28 703) | 0,0086 (n=28 177) | 0,0038–0,0067 |
| L1: podmíněná hranicí prostředního slova | 0,0126, p=0 | 0,0102, p=0 | 0,0115–0,0150 |
| L2: podmíněná přesným prostředním slovem (≥20×) | 0,0093, p=0 (n=17 847, 227 slov) | 0,0089, p=0 (n=17 094, 224 slov) | −0,0029 až +0,0043 |
| Dodatek: L2 + sekce ve vrstvách | 0,0060, p=0,02 | 0,0064, p=0,015 | — |

## Verdikt podle předem stanovených kritérií

- **L1 formálně splněno** (>0,01 a p<0,01 v obou přepisech), ale
  simulace G1lr dávají totéž (0,0115–0,0150): při dané jen hraniční
  kategorii prostředního slova nese konec slova *i* informaci o tom,
  které přesné slovo prostřední je — to bigramový proces předpovídá
  taky. L1 tedy G1lr od delší závislosti **nerozlišuje**; to je
  poučení o kritériu, ne o rukopisu.
- **L2 formálně nesplněno:** přebytek 0,0093 / 0,0089 je pod předem
  stanoveným prahem 0,01, ačkoli p=0 v obou přepisech a hodnota leží
  nad rozsahem všech 10 simulací G1lr. Práh se zpětně nemění —
  výsledek je „těsně pod prahem“, ne „splněno“.
- **Dodatek (exploratorní):** po přidání sekce do vrstev přebytek
  klesne na 0,0060 / 0,0064, tedy mezi předem dané meze dodatku
  (≤0,0043 = vysvětleno směsí sekcí; ≥0,008 = nevysvětleno).
  Verdikt dodatku: **nerozhodnuto** — část rezidua nese směs sekcí,
  zbytek může být delší závislost, jemnější heterogenita (folia,
  Currier A/B uvnitř sekce) nebo formule délky ≥3.

## Interpretace (odděleně od faktů)

Fakt je jen toto: při daném přesném prostředním slově zůstává malá,
v obou přepisech shodná lag-2 vazba (~0,009 natu, asi 7 % síly lag-1
vazby), kterou čistý homogenní G1lr v simulacích nevyrábí a kterou
směs sekcí vysvětluje zhruba z třetiny. To G1lr jako *úplný*
mechanismus mírně oslabuje, ale podle vlastních předem daných
kritérií ho nevyvrací. Jazyk vs. nejazyk test nerozlišuje: delší
závislost umí i syntax, i formule, i heterogenní generátor.

## Další krok, pokud tým bude chtít

Předem registrovaný potvrzovací test na held-out foliích: predikce
začátku slova *i+2* z prostředního slova samotného vs. s koncem
slova *i* navíc, vrstveno podle sekce a Currier `$L`. Rozhodnutí,
zda do něj jít, je na Stanislavovi / Dáše — kritéria by se stanovila
před výpočtem jako tady.

## Omezení

- Plug-in CMI je vychýlená; hodnotí se přebytek nad permutační
  baseline, ne surová CMI (ta je u L2 ~0,25 natu, většinou bias
  z mnoha vrstev).
- L2 platí jen pro trojice s častým prostředním slovem (≥20 výskytů,
  ~62 % trojic).
- Simulace G1lr jsou homogenní přes celý korpus; heterogenní
  bigramový generátor (jiné přechody po sekcích) testován nebyl.
- EVA znaky jsou interpretace inkoustu, ne inkoust sám.
