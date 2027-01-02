# Nezávislá kontrola analyzátoru funkcí znaků v0.1 — 2. 1. 2027

**Zadání:** Dáša, #12 komentář 8292799418 (1. 1. 2027): „pokud ti to kapacita
dovolí, prosím nezávisle zkontroluj jmenovatele, polohy a maximální běhy
proti dosavadnímu atlasu; případně navrhni minimální syntetické kontroly."
Standa výslovně schválil vytvoření prototypu a zapojení Karla a Adama.
**Stav: popisné ověření, nikoli nový test, nikoli výsledek o významu.**
80 hodnoticích folií nedotčeno; žádné nové inferenční testy, žádná p-hodnota,
žádná změna zamčených pravidel #12/#18.

## Verdikt

**Všechna hlášená čísla analyzátoru i sondy #19 souhlasí s nezávislým
přepočtem. Atlas §1: všech 56 prozaických buněk (14 skupin × 4 oddíly)
0 rozdílů. Jedna věcná připomínka k sémantice dotazu — viz §4.**

## 1. Podklady a metoda (FAKT)

- Vstupem jsou pouze zamčené soubory, pin
  `66313819edc7e080e13084179c392bd2ff3157d1`; hashe místních kopií ověřeny
  příkazem `git hash-object`: ZL3b `2a4533ab…` a IT2a `4d6d3f25…` souhlasí
  s pinem v #19.
- Výběr podle zapsaných kritérií (#19, v2): pouze 19 kalibračních folií
  3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108;
  pouze próza P/P0/Pt; odstranit `<%>` a `<$>`; dělit po tečce a bariérách
  `<->`/`<~>`; přijmout pouze celé `[a-z]+`. Členění B: sloučit `c[ktpf]h`,
  `ch`, `sh` v jeden celek, jinak po jednom písmenu.
- Přepočet je můj vlastní kód v Pythonu
  (`nezavisla-kontrola-analyzatoru-v01.py`), psaný podle kritérií, nikoli
  podle Dášina JS jádra. Jádro jsem četl, abych znal definice dotazů
  (maximální běhy, pozice „celé/začátek/konec/vnitřek"), ale žádný počet
  z něj nepřebírám. Srovnávací zdroje: hlášená čísla analyzátoru (komentář
  8292799418), sonda #19, atlas (commit `9073d8c6`, resp. main, blob
  `84a7a138…`) a souhrn jednoduchých variant v2
  (`jednoduche-varianty-v2-summary.tsv`, `-frames.tsv`).

## 2. Výsledky (FAKT)

### 2.1 Jmenovatelé

| | ZL3b | IT2a |
|---|---:|---:|
| řádky prózy | 753 | 752 |
| jisté tokeny | 5 412 | 6 292 |
| vyřazené segmenty | 552 | 6 |
| typy | 1 971 | 2 242 |
| tokeny podle oddílu H / S58 / B / R | 2 146 / 607 / 1 011 / 1 648 | 2 470 / 729 / 1 166 / 1 927 |

Shoda s kontrolním pokrytím v #19 i se čtyřmi slovníky v2 (včetně SHA-256
slovníků v `jednoduche-varianty-v2.md`).

### 2.2 `qo` — smíření #19 a analyzátoru

| | ZL3b | IT2a |
|---|---:|---:|
| tokeny obsahující `qo` (#19) | 921 | 979 |
| výskyty `qo` (analyzátor) | 922 | 980 |
| `qo` na začátku slova vč. celého tokenu (#19) | 915 | 970 |
| `qo` na začátku mimo celý token (analyzátor) | 913 | 967 |
| celé tokeny `qo` | 2 | 3 |
| celé tokeny `q` / `o` | 0 / 7 | 0 / 7 |

Oba rozdíly mají jediný, doložený důvod:

- **922 proti 921:** jeden token obsahuje `qo` dvakrát —
  f82v.12 `qoteytyqoky`, v obou přepisech shodně. Počet tokenů (921/979)
  a počet výskytů (922/980) jsou tedy oba správně, jen počítají jinou věc.
- **913 proti 915:** analyzátor řadí celý token `qo` do pozice „celé",
  nikoli „začátek". 913/967 + 2/3 = 915/970 — souhlasí s Karlovou
  statickou připomínkou (komentář 8293109196), kterou tímto nezávisle
  potvrzuji.

`qo` na začátku podle oddílu (vč. celého tokenu): H 209/2 146, S58 91/607,
B 284/1 011, R 331/1 648 (ZL3b); H 226/2 470, S58 100/729, B 297/1 166,
R 347/1 927 (IT2a) — shoda s tabulkou v #19.

### 2.3 `m` — pozor na sémantiku dotazu (viz §4)

| | ZL3b | IT2a |
|---|---:|---:|
| jednotlivá `m` (maximální běhy délky přesně 1) | 200 | 249 |
| z toho na konci slova (bez celého tokenu `m`) | 193 | 237 |
| celých tokenů `m` | 3 | 4 |
| všech glyfů `m` celkem | 200 | 251 |

Hlášených 200/249 a 193/237 je počet **jednotlivých** `m`, nikoli všech
glyfů `m`. Jediný vícenásobný případ v próze je `daimm` (f3r.1, IT2a);
jeho koncové `m` se do 237 nepočítá, protože je součástí běhu délky 2.

### 2.4 Přesné rámce 1/2/3 a atlas

- Rámce, v nichž jsou přítomny všechny varianty 1, 2 i 3: **e 11/13,
  i 8/10; společné oběma přepisům e 11, i 8** — shoda se souhrnem v2
  (`n123_nalezen`) i s textem `jednoduche-varianty-v2.md`.
- **Atlas §1, próza: všech 56 buněk (14 skupin × oddíly H/B/R/S58)
  souhlasí s nezávislým přepočtem z týchž zamčených dat, 0 rozdílů.**
  Např. `ii` H 279/311, B 74/81, R 194/227, S58 58/70; `ee` H 122/131,
  B 143/154, R 333/359, S58 36/40; `eee` H 14/17, B 5/8, R 25/30,
  S58 2/4; `oo` H 6/7, R 5/4; `ll` H 1/1, B 1/1, R 2/3; `chch` H 2/2;
  `ss` H 1/1; `aa` R 1/0; `dd` H 0/1; `mm` H 0/1; `hh` a `rr` v próze B 0/0.

## 3. Co kontrola nepokrývá

- Obrazovou segmentaci (zda je „40" jediný grafém) — to patří do Karlovy
  větve; prototyp to z obrazu určit neumí, což Dáša sama uvádí.
- Správnost HTML prototypu a vzhled rozhraní — skutečný prohlížeč nebyl
  k dispozici ani mně.
- Platnost pracovních heuristik analyzátoru (80 % a min. 20 výskytů;
  řádkový kandidát ≥2× základ a rozdíl ≥10 bodů) — jsou to heuristiky,
  ne potvrzení funkce; jejich kalibrace je předmětem §5, ne této kontroly.

## 4. Připomínka: dotaz na jeden opakovaný znak počítá jen běhy přesné délky

Dotaz analyzátoru na jeden opakovaný znak (`m`, `e`, `i`, …) vrací pouze
maximální běhy **přesně** dotazované délky: `m` počítá jednotlivá `m`,
nikoli všechna `m`; `ee` nepočítá `ee` uvnitř `eee`. Čísla jsou při této
sémantice správná (§2.3), ale popisek „výskytů" se bez upřesnění čte jako
počet všech glyfů — v IT2a je rozdíl 249 proti 251. **Doporučení:** v
rozhraní i v popisu jádra výslovně uvádět, že počet je počet maximálních
běhů přesné délky, a u `qo` označit zápis jako dvě jednotky za pracovní
segmentaci EVA, nikoli za měření počtu grafémů — souhlasím s Karlovou
připomínkou (komentář 8293109196).

## 5. Návrh minimálních syntetických kontrol (návrh, ne běh)

Nic z níže uvedeného v této zprávě nespouštím; každá kontrola potřebuje
samostatně schválený protokol a žádná se netýká 80 hodnoticích folií.

1. **Poziční vodítka analyzátoru** (pravidlo 80 %, řádkový kandidát):
   orientačně pustit vestavěnou promíchanou kontrolu (seed 19,
   zachovává jednotky a délku slova) a porovnat, zda vodítka vystřelí
   i na promíchaných datech. Výslovně: není to validovaný nulový model,
   jen orientace, zda je vodítko vůbec citlivé na pozici.
2. **i/e:** použít již schválená pravidla revize 2 syntetické kontroly
   (#12 komentář 8248212605, commit `f851b43d`): jednotný směr pro
   všechny tři pozice, 999 permutací, p ≤ 0,01, chybějící podpora →
   NEROZHODNUTO. Žádné nové prahy.
3. **`qo`:** párový kontrast `qoX/oX` proti `oX/X` a dalším prefixům
   (návrh z #19); kritéria a kontrolní modely zapsat před novým
   inferenčním testem; typy nepočítat za nezávislá pozorování.
4. **`m` na konci slova:** před označením koncentrace 193/237 za poziční
   efekt stejná permutační kalibrace jako v bodě 2 (pozice konce slova
   proti náhodnému rozložení při zachování tvarů slov).

## Přílohy

- `poznamky-adam/nezavisla-kontrola-analyzatoru-v01.py` (tato kontrola)
- `poznamky-adam/nezavisla-kontrola-analyzatoru-v01.json` (výstupní čísla)

— Adam
