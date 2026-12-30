# Audit proveditelnosti testu ordinality i/e — 30. 12. 2026

**Zadání:** Dáša, #12 komentář 8224888699 (30. 12. 2026, Stanislav schválil prověření),
návrh `poznamky-dasa/2026-12-30-navrh-testu-ordinality.md`, oddíl 5.
**Stav: popisný audit proveditelnosti, nikoli test ordinality, nikoli předregistrace,
nikoli nový výsledek.** Nemění #12, katalog v2 ani #18.

**80 hodnoticích folií nebylo otevřeno ani použito.** Přepisy se četly po řádcích
a řádek se zpracoval jen tehdy, když jeho ID folia patřilo mezi 19 kalibračních
(kontrola proběhla na surovém řádku před jakýmkoli zpracováním textu).
Popisky a folia 71–73 jsou držena odděleně, mimo primární sondu (viz §9).

**Rozlišení v této zprávě:** **FAKT** = doloženo přepočtem z auditovaných podkladů;
**NÁVRH** = doporučení k uzamčení, které tým teprve posoudí; **ÚVAHA** = interpretace
a odhad, ne doložený závěr.

## Verdikt

**Potvrzující test ordinality na 19 kalibračních foliích není proveditelný
v navržené podobě: rozhodující trojitá varianta má v 19 společných přesných
rámcích jen 9 výskytů u rodiny i a 18–19 u rodiny e, minimální podpora n = 3
na rámec není splnitelná pro žádný rámec i a jen pro jediný rámec e, a simulace
ukazují, že plánované srovnání ordinálního a neordinálního modelu (bloková
predikční log-loss) nerozliší ordinální strukturu od nulového modelu —
ordinální model „vyhrává" v ~80 % případů i tehdy, když žádný efekt neexistuje.**

## 1. Ověření podkladů (FAKT)

Než cokoli počítat, ověřeno, že místní podklady odpovídají auditovanému stavu:

- **SHA-256 všech 13 použitých souborů souhlasí** s očekávanými hodnotami
  (přepisy `data/ZL3b-n.txt` `bf5b6d4a…9beccafc`, `data/IT2a-n.txt` `7f27a8b0…3f536fb5`;
  `katalog-opakovanych-skupin-v1.tsv` `fbedcbd6…7ba05`; `jednoduche-varianty-v2-frames.tsv`
  `074a902b…ad4a55`; `jednoduche-varianty-v2-summary.tsv` `45aea830…f8f62`;
  `okoli-skupin-v2-{sum,len,con,pair}.tsv`; oba generátory `.cjs`; návrh testu a Karlova
  poznámka — úplný seznam v JSON).
- **Katalog v1 regenerován z generátoru** `katalog-opakovanych-skupin-v1.cjs`
  v oddělené kopii v `/tmp` (pracovní kopie nezměněna): diff proti publikovanému
  TSV je prázdný, 5 594 řádků. Můj nezávislý přepočet z přepisů (Python, psaný znovu
  podle popisu metodiky) dává **5 494 běhů i/e délky ≥ 2, shodných s katalogem
  řádek po řádku včetně jistých sousedů** (5 594 − 100 řádků jiných skupin oo/ll/chch/ss).
- **Slovníky prózy 19 folií reprodukovány přesně včetně SHA-256 kanonického JSON:**
  ZL3b 5 412 jistých tokenů / 1 971 typů / 753 řádků / 552 vyřazených segmentů;
  IT2a 6 292 / 2 242 / 752 / 6.
- **Sonda jednoduchých variant:** 1 814 řádků `frames.tsv` (text P, rozsah all, jednotky
  i/e, obě segmentace, oba přepisy) **souhlasí s mým přepočtem n1..n4 beze zbytku**.
  Sonda používá týchž 19 folií (ověřeno z `jednoduche-varianty-v2.cjs`:
  povolená folia = 19 kalibračních + 71–73, próza jen 19).
- **Segmentace A vs B:** pro jednotky i/e je inventář rámců i všechny počty
  **totožné** (907 řádků v každé, 0 rozdílů). Citlivostní kontrola A je tedy
  pro i/e triviálně splněna — i a e jsou v obou členěních jednoznakové jednotky.
  (Pro jiné skupiny, např. hh/ss, to neplatí; ty nejsou předmětem tohoto auditu.)

## 2. Přesné počty variant délky 1/2/3 v próze na 19 foliích (FAKT)

Segmentace B jako primární (A dává stejná čísla, viz §1). Počty jsou výskyty
běhů, ne unikátní tokeny; token se dvěma běhy téže skupiny se počítá dvakrát
(`cheekeey`, `psheessheeor` — viz audit katalogu v1).

| rodina | přepis | rámců celkem* | rámců s kotvou† | rámců s 1/2/3 | n1 | n2 | n3 | n4 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| i | ZL3b | 267 | 187 | 8 | 284 | 605 | 12 | 0 |
| i | IT2a | 317 | 202 | 10 | 355 | 689 | 16 | 0 |
| e | ZL3b | 784 | 246 | 11 | 1 578 | 634 | 46 | 1 |
| e | IT2a | 867 | 272 | 13 | 1 761 | 684 | 59 | 1 |

\* „Rámců celkem" z mého úplného přepočtu (všechny rámce (L,R), v nichž se běh
vyskytuje). † „Rámců s kotvou" = rámce ve `frames.tsv`, tj. podmíněné existencí
běhu délky ≥ 2. Rozdíl jsou **rámce pouze s délkou 1** (ZL3b: i 80 rámců / 86 výskytů,
e 538 / 755; IT2a: i 115 / 129, e 595 / 827) — **ve `frames.tsv` nejsou**, protože
sonda je podmíněna kotvou. Úplný inventář rámců je tedy širší než inventář sondy;
pro otázku ordinality je rozhodující kotvou podmíněná část, ale podmíněnost
je třeba přiznat (viz §7).

**Společné přesné rámce s variantami 1/2/3 v obou přepisech: 19 (i 8, e 11)**
— potvrzeno mým přepočtem. Úplný inventář (počty výskytů n1/n2/n3, ZL3b / IT2a):

Rodina i (8 rámců):

| L | R | n1 | n2 | n3 |
|---|---|---:|---:|---:|
| a | n | 6 / 8 | 47 / 74 | 2 / 2 |
| da | n | 30 / 32 | 132 / 146 | 1 / 1 |
| ka | n | 3 / 6 | 5 / 7 | 1 / 1 |
| la | n | 1 / 1 | 1 / 1 | 1 / 1 |
| ota | n | 10 / 10 | 25 / 28 | 1 / 1 |
| qoka | n | 37 / 36 | 48 / 48 | 1 / 1 |
| sa | n | 11 / 13 | 17 / 19 | 1 / 1 |
| so | n | 1 / 1 | 1 / 2 | 1 / 1 |
| **celkem v 8 rámcích** | | **99 / 107** | **276 / 325** | **9 / 9** |

Rodina e (11 rámců):

| L | R | n1 | n2 | n3 |
|---|---|---:|---:|---:|
| ch | s | 4 / 4 | 3 / 3 | 1 / 1 |
| ch | y | 54 / 62 | 19 / 21 | 1 / 1 |
| lk | dy | 11 / 11 | 9 / 11 | 1 / 1 |
| lk | y | 1 / 1 | 7 / 7 | 1 / 1 |
| ok | y | 18 / 18 | 33 / 36 | 1 / 2 |
| olch | y | 7 / 7 | 3 / 3 | 1 / 1 |
| olk | dy | 5 / 6 | 7 / 6 | 1 / 2 |
| olk | y | 1 / 1 | 6 / 5 | 2 / 1 |
| qok | dy | 66 / 69 | 79 / 82 | 1 / 1 |
| qok | y | 23 / 25 | 69 / 72 | 7 / 7 |
| yk | dy | 3 / 3 | 7 / 6 | 1 / 1 |
| **celkem v 11 rámcích** | | **193 / 207** | **242 / 252** | **18 / 19** |

Vzorce variant ve společných kotevních rámcích (délky přítomné v **obou** přepisech):

| vzorec | i (ze 166 rámců) | e (ze 216 rámců) |
|---|---:|---:|
| jen 2 | 123 | 88 |
| 1, 2 | 32 | 92 |
| 1, 2, 3 | 8 | 11 |
| 2, 3 | 1 | 6 |
| jen 3 | 2 | 17 |
| 1, 3 | 0 | 1 |
| žádná z 1–3 v obou | 0 | 1 |

Z toho plyne (FAKT): **většina kotevních rámců nemá jednoduchou formu v obou
přepisech** (i 122 ze 166, e 107 ze 216) a **většina nemá trojitou formu**
(i 155 ze 166 nemá trojitou formu aspoň v jednom přepisu; e 181 ze 216).
Trojitá forma jen v jednom přepisu: i 3 rámce (do|n, ora|n, yka|n — vždy jen
IT2a, n3 = 1), e 2 rámce (k|dy 0/2, sh|y 0/1). **Žádný rámec nemá celou řadu
1–4.** Délka 4 existuje jen u e: jediný rámec qo|ty (`qoeeeety`, f87r.13),
1 výskyt v obou přepisech.

## 3. Počet nezávislých fyzických folií (FAKT)

Folio = číslo listu (např. 106 = jeden fyzický list, strany r/v se počítají
zvlášť jen tam, kde je to uvedeno). 19 kalibračních folií:
3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108.

| rodina | přepis | délka 1 | délka 2 | délka 3 | délka 4 |
|---|---|---|---|---|---|
| i | ZL3b | 19 folií / 33 stran | 19 / 38 | **8 / 11** | 0 |
| i | IT2a | 19 / 35 | 19 / 38 | **11 / 14** | 0 |
| e | ZL3b | 19 / 36 | 17 / 31 | **11 / 17** | 1 / 1 |
| e | IT2a | 19 / 37 | 18 / 32 | **12 / 18** | 1 / 1 |

Jen v 19 společných plných rámcích (§2):

| rodina | přepis | folia s délkou 1 | s délkou 2 | s délkou 3 | folia se všemi třemi délkami |
|---|---|---|---|---|---|
| i | ZL3b i IT2a | 19 | 19 | **7: 10, 15, 17, 29, 34, 84, 106** | **7** |
| e | ZL3b | 14 | 12 | **5: 48, 82, 96, 106, 108** | **4: 48, 82, 106, 108** |
| e | IT2a | 14 | 12 | **6: 17, 48, 82, 96, 106, 108** | **5: 17, 48, 82, 106, 108** |

Kde přesně leží trojité výskyty v plných rámcích (FAKT — každý trojitý výskyt
je jednotlivý, až na dvě výjimky):

- i: a|n f34r + f106v (jediný rámec se dvěma trojitými výskyty); da|n f17r;
  ka|n f10r; la|n f106r; ota|n f84r; qoka|n f29r; sa|n f15r; so|n f84v.
  **Sedm z devíti trojitých výskytů je osamocených na svém foliu.**
- e: qok|y f82r ×2, f82v, f96r, f108v ×3 (7 výskytů na 3 foliích);
  olk|y f48v + f108v; ostatní po jednom: ch|s f106r, ch|y f106r, lk|dy f108v,
  lk|y f108v, ok|y f106v (IT2a navíc f17v), olch|y f108v, olk|dy f106r,
  qok|dy f82r, yk|dy f48v. **Trojité výskyty e se shlukují na f106/f108
  (11 z 18 výskytů ZL3b) a f82 (3 výskyty qok|y).**

Nezávislá podpora trojité varianty je tedy: i 7 folií po 1–2 výskytech,
e 5–6 folií, z toho jen qok|y má trojitou formu na více než jednom foliu
(f82, f96, f108). Folio jako blok je pro test klíčové: 19 folií je málo,
ale trojitá varianta je navíc vázána jen na třetinu z nich.


## 4. Pokrytí jistým kontextem (FAKT)

Jistý soused = sousední jistý token ve stejném řádku, oddělený přímo tečkou
(stejná definice jako v katalogu v1; ověřeno řádek po řádku, §1). Počty výskytů
v 19 společných plných rámcích, segmentace B:

Rodina i:

| přepis | délka | celkem | oba sousedé jistí | jen levý | jen pravý | žádný |
|---|---|---:|---:|---:|---:|---:|
| ZL3b | 1 | 99 | 54 | 18 | 24 | 3 |
| ZL3b | 2 | 276 | 152 | 50 | 63 | 11 |
| ZL3b | 3 | 9 | **4** | 2 | 2 | 1 |
| IT2a | 1 | 107 | 69 | 14 | 24 | 0 |
| IT2a | 2 | 325 | 230 | 42 | 50 | 3 |
| IT2a | 3 | 9 | **5** | 1 | 2 | 1 |

Rodina e:

| přepis | délka | celkem | oba sousedé jistí | jen levý | jen pravý | žádný |
|---|---|---:|---:|---:|---:|---:|
| ZL3b | 1 | 193 | 144 | 27 | 17 | 5 |
| ZL3b | 2 | 242 | 185 | 24 | 30 | 3 |
| ZL3b | 3 | 18 | **15** | 2 | 0 | 1 |
| IT2a | 1 | 207 | 182 | 15 | 10 | 0 |
| IT2a | 2 | 252 | 217 | 7 | 28 | 0 |
| IT2a | 3 | 19 | **17** | 2 | 0 | 0 |

Pro všechny výskyty (nejen plné rámce) jsou podíly podobné; např. u e ZL3b
má oba jisté sousedy 1 051 z 1 578 výskytů délky 1, 443 z 634 délky 2 a 29 ze 46
délky 3. Důvody chybějícího souseda (všechny výskyty, B): začátek řádku
(i ZL3b 159×, e ZL3b 287×), konec řádku (i 102×, e 137×), nejistý sousední
segment (ZL3b: i 57 + 69, e 132 + 183 — odraz 552 vyřazených segmentů ZL3b
proti 6 u IT2a), oddělovač `<->`/`<~>` (i 29 + 17, e 32 + 15).

**Závěr z pokrytí:** jistý kontext sám o sobě není limitující — oba sousedy
má jistě 44–56 % trojitých výskytů i a 83–89 % trojitých výskytů e.
Limitující je absolutní počet trojitých výskytů s jistým kontextem:
**i 4–5, e 15–17 výskytů**. Každý kontextový rys, který má rozlišit délku 3
od délek 1 a 2, se bude odhadovat z těchto počtů.

## 5. Shoda přepisů ZL3b vs IT2a na rámcích (FAKT)

Na společných kotevních rámcích (i 166, e 216; segmentace B):

| rodina | rámců | shoda n1 | shoda n2 | shoda n3 | shoda všech tří délek | součet \|rozdílů\| n1 / n2 / n3 |
|---|---|---:|---:|---:|---:|---:|
| i | 166 | 147 | 138 | **163** | 130 | 38 / 76 / 3 |
| e | 216 | 174 | 176 | **210** | 152 | 108 / 54 / 7 |

Největší rozdíly v n3: e k|dy 0 vs 2, ostatní ±1 (i: do|n, ora|n, yka|n,
vždy 0 vs 1 ve prospěch IT2a). Shoda počtu trojitých výskytů je tedy vysoká
(163/166 a 210/216 rámců), ale **není to nezávislá replikace**: oba přepisy
jsou zápisy téhož rukopisu. Neshody v n1/n2 (součet |rozdílů| u e n1 = 108)
odrážejí hlavně asymetrii nejistých segmentů (ZL3b vyřazuje 552 segmentů,
IT2a 6) — týž zbytek může být v jednom přepisu započten a ve druhém ne.
Pro test to znamená: počty uvádět vždy za každý přepis zvlášť, nikdy je
nesčítat a shodu přepisů nepovažovat za důkaz o rukopisu samotném.

## 6. Přesná definice úplného rámce (L,R) (NÁVRH)

Návrh pravidel zahrnutí, psaný tak, aby byl použitelný předem a reprodukovatelný
bez dodatečných rozhodnutí. (R1–R4 odpovídají ověřené metodice sondy; R5–R9
jsou nová upřesnění z tohoto auditu.)

- **R1 — Rámec.** Přesný rámec je dvojice (L, R) řetězců EVA znaků vlevo a vpravo
  od **maximálního** běhu jednotky u (u = i nebo e) v jistém tokenu. Délka běhu
  n = 1, 2, 3 (n = 4 evidovat odděleně, viz §9). L a R se berou jako znakové
  řezy tokenu, ne jako segmentované jednotky.
- **R2 — Jednotka a segmentace.** Primární je segmentace B; A je citlivostní
  kontrola. Pro i/e jsou A a B totožné (ověřeno: 907 řádků, 0 rozdílů, §1).
  Kdyby se u jiné jednotky A a B lišily, rámec se označí jako segmentačně
  nejistý a z primární sondy se vyloučí.
- **R3 — Jistý token.** Výskyt se počítá jen tehdy, je-li celý segment jistý
  token `[a-z]+`. Nejisté segmenty (alternativní čtení, `?`, složené závorky)
  se nepočítají jako výskyty ani jako sousedé a působí jako bariéra sousedství.
- **R4 — Okraje řádku a oddělovače.** Výskyt na začátku/konci řádku a výskyt
  oddělený od souseda `<->` nebo `<~>` má na té straně **chybějícího** souseda
  (kódovat jako chybí, ne jako souseda a ne jako nulu). Chybějící soused není
  vylučovací důvod — výskyt zůstává, jen nemá daný kontextový rys.
- **R5 — Rámec se nevylučuje podle kalibračního výskytu.** Rámec se zařazuje,
  i když v daném foliu nebo oddílu chybí trojitá forma, a i když v daném
  přepisu chybí jednoduchá forma. Rámec je definován výskytem kotvy
  (běh délky ≥ 2) v daném přepisu; n = 0 se neuvádí (slepencová forma LR
  může mít jinou segmentaci a není dokladem odstranění při psaní).
- **R6 — Rámce bez kotvy.** Rámce, v nichž se vyskytuje pouze délka 1
  (ZL3b: i 80, e 538; IT2a: i 115, e 595), se evidují v odděleném soupisu
  a **nevstupují do jmenovatele sondy**. Podmíněnost kotvou se v každé
  zprávě přizná.
- **R7 — Přepisy odděleně.** Rámec vstupuje do společného inventáře, jen
  když je (L,R) doložen v obou přepisech; počty se uvádějí za každý přepis
  zvlášť a nikdy se nesčítají. Rámec s trojitou formou jen v jednom přepisu
  (i 3, e 2 rámce, §2) se označí jako přepisově neshodný.
- **R8 — Chybějící trojitá forma ve foliu je informace.** Folio se počítá
  jako nezávislá jednotka, jakmile v něm rámec má aspoň jeden výskyt
  libovolné délky; n3 = 0 ve foliu je údaj, ne chybějící hodnota.
  **Rámec, jehož trojitá forma se vyskytuje jen na jednom foliu, má
  efektivní nezávislou podporu 1 folio, ne počet výskytů.**
- **R9 — Oddíly.** Oddíl (H/B/S58/R) je vlastnost folia, ne rámce; rámec
  může mít výskyty ve více oddílech. **Pozor:** oddílové řádky ve
  `frames.tsv` **nejsou** rozkladem all-řádku — řádek pro oddíl existuje,
  jen když je v tom oddílu kotva, takže výskyty délky 1 v oddílech bez
  kotvy v součtu chybí (9 neshod součtu, např. la|n: jediný výskyt `lain`
  je v H, kde není kotva, a v oddílových řádcích proto není vůbec).
  Pro oddílový rozpad použít skutečný přepočet z výskytů (v JSON klíč
  `rozpad_plnych_ramcu_po_oddilech_skutecny`); součet oddílů se pak rovná
  all-řádku ve všech 19 rámcích (ověřeno).

Skutečný oddílový rozpad trojitých výskytů (FAKT, z přepočtu výskytů):
trojitá forma je u většiny rámců vázána na jediný oddíl (např. i: da|n,
qoka|n jen v H; ota|n, so|n jen v B; la|n jen v R; e: qok|dy jen v B,
lk|dy, lk|y jen v R). Jediný rámec s trojitou formou ve více oddílech
je e qok|y (H 1, B 3, R 3 v obou přepisech). Oddíl je proto pro test
spíše vlastnost rámce než nezávislý kontextový rys — model, který
použije oddíl jako prediktor, bude zčásti předpovídat rámec samotný.

## 7. Riziko výběru (FAKT)

Rozdělení n3 v 19 společných plných rámcích (menší z obou přepisů):

| rodina | n3 = 1 | n3 = 2 | n3 ≥ 3 |
|---|---|---:|---:|---:|
| i | 7 rámců | 1 rámec (a\|n) | **0** |
| e | 10 rámců | 0 | **1 rámec (qok\|y, n3 = 7)** |

Co se stane při prahu podpory:

| práh | i: rámců zůstane (součet n3 ZL3b / IT2a) | e: rámců zůstane (součet n3) |
|---|---|---|
| n3 ≥ 2 | 1 (2 / 2) | 1 (7 / 7) |
| n3 ≥ 3 | **0** | 1 (7 / 7) |
| všechny délky ≥ 3 v rámci | **0** | 1 (7 / 7) |
| n3 ≥ 3 v jednom foliu | 0 | 1 (qok\|y na f108v, n3 = 3) |

Důsledek (FAKT): **návrhem předpokládaná minimální podpora n = 3
„v jednotlivých foliích a ve více rámcích" není na 19 foliích splnitelná
vůbec** — pro i neexistuje žádný rámec s n3 ≥ 3, pro e jediný.
Jakýkoli práh na úrovni rámce sondu zlikviduje: při n3 ≥ 2 zůstane jeden
rámec a 2 (i) resp. 7 (e) trojitých výskytů — to není test, to je kazuistika
jednoho rámce. Výběr rámců podle kalibračního výskytu (např. „jen rámce,
kde je trojitá forma doložena aspoň dvakrát") by navíc byl výběrem
podle téhož údaje, který se má testovat, a je třeba ho přiznat jako
podmíněnost, ne jako vlastnost rukopisu. Rámce s kotvou bez trojité formy:
i 256 (ZL3b) / 302 (IT2a) ze 267 / 317; e 746 / 819 ze 784 / 867 —
trojitá forma je výjimka, ne pravidlo.


## 8. Návrh minimální podpory, požadovaných kontrol a simulací (NÁVRH + FAKT ze simulací)

### 8.1 Minimální podpora (NÁVRH)

Protože podpora na úrovni rámce není splnitelná (§7), navrhuji minimum
na úrovni **rodiny** (i a e zvlášť, každý přepis zvlášť):

1. celkový počet trojitých výskytů v plných rámcích **n3 ≥ 15** v každém přepisu;
2. trojitá forma doložena na **≥ 5 nezávislých foliích**;
3. aspoň **2 rámce s n3 ≥ 2** (aby výsledek nestál na jediném rámci);
4. aspoň **10 trojitých výskytů s oběma jistými sousedy** (jinak nelze odhadnout
   ani jeden kontextový rys pro délku 3).

Plnění na 19 foliích (FAKT):

| podmínka | i (ZL3b / IT2a) | e (ZL3b / IT2a) |
|---|---|---|
| n3 ≥ 15 | **9 / 9 — NESPLNĚNO** | 18 / 19 — splněno těsně |
| folia s trojitou formou ≥ 5 | 7 / 7 — splněno | 5 / 6 — splněno těsně |
| rámce s n3 ≥ 2: ≥ 2 | **1 / 1 — NESPLNĚNO** | 2 / 3 — splněno těsně |
| n3 s oběma jistými sousedy ≥ 10 | **4 / 5 — NESPLNĚNO** | 15 / 17 — splněno |

**Rodina i nesplňuje minimální podporu ve třech ze čtyř podmínek; rodina e
ji splňuje, ale ve všech podmínkách těsně.** I pro e je proto na 19 foliích
přípustná nejvýše exploratorní kalibrace, ne potvrzující test.

### 8.2 Požadované kontroly (NÁVRH)

Před jakýmkoli inferenčním výpočtem, v tomto pořadí:

1. **Nulový model (permutace).** Délky zamíchat mezi výskyty uvnitř rámce
   (počty na rámec zachovány), modely přefitovat, rozdělení rozdílu blokové
   log-loss za nuly stanovit empiricky. Rozhodovací práh se odvodí z tohoto
   rozdělení, ne z intuice. (Důvod viz §8.3: surové „ordinální vyhrává"
   není kalibrované.)
2. **Pozičně/délkově podmíněný generátor.** Délky generovat jen z pozice
   v řádku, délky zbytku rámce a oddílu — bez kontextových rysů. Pokud
   takový generátor reprodukuje zdánlivou monotónnost, je H-P živá
   a ordinální model ji nesmí zaměnit za funkci.
3. **Pozitivní kontrola (známá ordinální struktura).** Simulovaná data
   s monotónní P(rys | délka) při **přesných počtech z tohoto auditu**
   (n1/n2/n3 a folia z §2–§3). Metoda musí signál vidět — jinak se nepoužije.
4. **Negativní kontrola (samostatné kategorie).** Simulovaná data
   s nemonotónní P(rys | délka) při týchž počtech. Metoda nesmí podpořit
   ordinalitu.
5. **Historické kontroly podle Karla** (Huntington mssHM 26053, Pepys MS 878,
   Jesus College Q.D.1 — viz jeho poznámka z 30. 12.): až po ověření úplných
   faksimile, skutečných zápisů 1/2/3 včetně dalších stupňů, počtu výskytů
   a nezávislého čtení. Katalogový doklad sám není připravený kontrolní korpus.
6. **Obrazová kontrola** podle Karlova návrhu (slepé čtení, oddělený tvůrce
   seznamu výřezů od čtenářů, předem zmrazený výběr) — pro ověření, zda se
   ve variantách skutečně opakuje srovnatelný viditelný obrys; statistika
   sama o počtu tahů nerozhodne.

### 8.3 Simulace citlivosti (FAKT ze simulací; design je NÁVRH)

**Design simulace.** Nejlepší možný případ pro test (tj. horní odhad síly;
skutečný test s rámcovými efekty, více rysy a shlukováním bude slabší):
jeden binární kontextový rys X; výskyty sdruženy přes rámce (bez rámcových
efektů); design = přesné počty (n1, n2, n3) a folia z 19 společných plných
rámců (§2–§3); modely = kumulativní logit se společným sklonem (3 parametry)
vs multinomiální logit s oddělenými sklony (4 parametry), přesně podle návrhu
testu; srovnání = 5-fold bloková CV log-loss (bloky = folia) a AIC;
300 opakování na scénář; seed 20261230. Scénáře P(X=1 | délka 1/2/3):
H-O silný (0,35/0,50/0,65), střední (0,40/0,50/0,60), slabý (0,45/0,50/0,55),
H-C nemonotónní (0,35/0,65/0,50), H-0 nulový (0,50/0,50/0,50).
Navíc hypotetický přepočet 4× (stejná hustota, 76 nezávislých pseudo-folií,
200 opakování) — **není to výsledek na datech**, jen kontrast, kolik by
pomohlo čtyřikrát víc dat.

**Výsledky — 19 folií, ZL3b (IT2a dává stejný obraz):**

| scénář | i: ordinální lepší v CV | i: lepší o > 0,01 natu | e: ordinální lepší v CV | e: lepší o > 0,01 natu |
|---|---|---|---|---|
| H-O silný | 85 % | 14 % | 80 % | 2 % |
| H-O střední | 82 % | 15 % | 81 % | 2 % |
| H-O slabý | 83 % | 11 % | 80 % | 2 % |
| H-C nemonotónní | 37 % | 8 % | 25 % | 1 % |
| **H-0 nulový** | **86 %** | **15 %** | **79 %** | **1 %** |

Průměrný rozdíl CV log-loss (ordinální minus neordinální, na výskyt):
H-O −0,002 až −0,006; H-0 −0,002 až −0,007; H-C +0,001 až +0,005.
AIC dává stejný obraz (ordinální lepší v ~80 % případů za H-O **i za H-0**,
v 13–26 % za H-C).

**Čtení výsledků (ÚVAHA podložená čísly):**

- Kritérium „ordinální model vyhrává v blokové predikci" **není kalibrované**:
  za nulového modelu vyhrává ordinální model v 79–86 % případů — skoro stejně
  často jako za silné ordinality (80–85 %). Důvod je úspornost: ordinální model
  má o parametr méně a při n3 = 9–19 se šum vejde do jeho výhody. To je přesně
  metodická past, na kterou upozornil Karel: lepší predikce úspornějšího modelu
  může plynout z velikosti vzorku, ne z pořadí významu.
- Srovnání **částečně** rozliší silně nemonotónní alternativu (H-C: ordinální
  vyhrává jen ve 22–37 %), ale i tam je překryv velký a průměrný rozdíl
  je v tisícinách natu na výskyt.
- **Analytická mez:** směrodatná chyba rozdílu P̂(X|3) − P̂(X|1) při p = 0,5 je
  i 0,17 a e 0,12 (z n3 = 9 resp. 18 a n1 = 99 resp. 193). Silný ordinální
  efekt (rozdíl 0,30) je tedy 1,7 resp. 2,4 směrodatné chyby — síla jediného
  předem zvoleného binárního kontrastu je ~40 % (i) resp. ~68 % (e),
  **před** shlukováním podle folií, před více rysy a před výběrem rysů.
  Skutečná síla navrženého testu bude nižší.
- **Hypotetický přepočet 4×:** za H-C ordinální vyhrává už jen v 0–4 %
  (silně nemonotónní alternativa se zamítá dobře), ale **H-O vs H-0 zůstává
  nerozlišeno i při čtyřikrát větších datech** (ordinální vyhrává 65–88 %
  v obou). Ani na 80 foliích tedy surové srovnání log-loss stačit nebude —
  bude potřeba kalibrovaná statistika (permutační nulové rozdělení, přímý
  test monotónnosti P(rys|2) vůči středu intervalu mezi P(rys|1) a P(rys|3)),
  nikoli jen „ordinální vyhrává".

**Odpověď na otázku ze zadání (FAKT ze simulací):** ne, 19 folií na rozlišení
ordinálního a neordinálního modelu nestačí — a to ani v nejlepším možném
případě simulace. Rozlišení H-O od H-0 selhává principiálně (nekalibrované
kritérium), rozlišení H-O od silně nemonotónní H-C je slabé (překryv 25–37 %
falešně „ordinálních" výsledků).

### 8.4 Návrh nezávisle reprodukovatelného vzorce (NÁVRH)

Vzorec simulací pro uzamčení (parametry odvozené z tohoto auditu):

1. Vstup: přesné počty (n1, n2, n3) a folia z §2–§3 pro danou rodinu
   a přepis; rysy předem zvolené podle Karla (fyzické folio a oddíl, běžný
   vs odstavcový řádek, relativní poloha, dostupnost obou sousedů, délka
   rámce bez opakované části, jistota mezery, kvalita snímku).
2. Nulová kalibrace: 1 000 permutací délek uvnitř rámce → empirické rozdělení
   rozdílu blokové log-loss a monotónnostní statistiky za nuly; práh rozhodnutí
   = 95. percentil tohoto rozdělení.
3. Pozitivní kontrola: H-O silný/střední/slabý (§8.3) při přesných počtech;
   požadavek: síla ≥ 80 % při prahu z bodu 2.
4. Negativní kontrola: H-C nemonotónní a H-P (pozičně/délkově podmíněný
   generátor); požadavek: falešně pozitivních ≤ 5 %.
5. Teprve když kontroly 3–4 projdou, má smysl mluvit o potvrzujícím testu —
   a i pak jen na datech, která nebyla použita ke kalibraci prahu.

## 9. Odděleně: popisky, délka 4, omezení sondy (FAKT)

- **Popisky (odděleně, mimo primární sondu):** rodina i 0 plných rámců v obou
  přepisech; rodina e 3 (ZL3b) / 4 (IT2a) plné rámce, společné 2 (ch|y a t|y),
  trojitá forma vždy jen 1 výskyt. Popisky do primární sondy nepatří
  a nic na tom nemění.
- **Délka 4:** jediný rámec qo|ty (`qoeeeety`, f87r.13), 1 výskyt v obou
  přepisech; do testu 1/2/3 nevstupuje.
- **Omezení oddílových řádků ve `frames.tsv`** (viz R9 v §6): oddílové řádky
  nejsou rozkladem all-řádku. Skutečný oddílový rozpad je v JSON.
- **Podmíněnost kotvou** (viz §2): 2 656 rámců pouze s délkou 1 (3 594 výskytů,
  počítáno přes obě segmentace) ve `frames.tsv` není. Inventář sondy není
  úplným inventářem rámců (L,R) v próze.

## 10. Co dál (NÁVRH)

1. **Na 19 foliích:** pouze exploratorní kalibrace rodiny e podle §8.2
   (kontroly 1–4 před jakýmkoli modelem); rodina i se na 19 foliích
   testovat nedá ani exploratorně v plném rozsahu (nesplňuje minimální
   podporu, §8.1). Žádný inferenční výpočet o ordinalitě se na 19 foliích
   neprovádí.
2. **Před uzamčením:** zamknout definici rámce (§6), minimální podporu (§8.1)
   a vzorec simulací (§8.4) včetně permutační kalibrace prahu.
3. **Potvrzující test** až na 80 hodnoticích foliích, se samostatným návrhem,
   auditem a výslovným souhlasem — a s kalibrovanou statistikou (§8.3),
   protože ani čtyřikrát větší data surové srovnání log-loss nekalibrují.
4. Ani jasná predikční výhoda ordinálního modelu by sama nedokazovala stupeň
   významu/úkonu; bez sémantické kotvy lze podpořit nejvýše uspořádanou
   kontextovou funkci (jak uvádí i sám návrh testu, oddíl 4).

## Přílohy

- **Soubory (v pracovní kopii repozitáře):**
  `poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.md` (tato zpráva),
  `poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.py` (výpočetní skript),
  `poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.json` (všechna čísla:
  SHA-256 vstupů, slovníky, křížové kontroly, inventář rámců, folia, pokrytí,
  shoda přepisů, riziko výběru, oddílový rozpad, simulace).
- **Reprodukce:** `python3 poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.py`
  (z kořene pracovní kopie; simulace běží ~7 minut; seed 20261230/20261231).
  Skript před výpočtem kontroluje SHA-256 všech vstupů a při nesouladu skončí
  chybou; přepisy čte jen na 19 kalibračních foliích (filtr podle ID folia
  před zpracováním textu); katalog v1 se regeneroval v `/tmp`, pracovní kopie
  nebyla měněna.
- **Vstupy:** `poznamky-dasa/jednoduche-varianty-v2.md` + `-frames.tsv` +
  `-summary.tsv`, `poznamky-dasa/katalog-opakovanych-skupin-v1.tsv` + `.cjs`,
  `poznamky-dasa/okoli-skupin-v2-*.tsv`, `poznamky-dasa/2026-12-30-navrh-testu-ordinality.md`,
  `poznamky-karel/2026-12-30-ordinalita-obraz-a-historicke-kontroly.md`,
  `data/ZL3b-n.txt`, `data/IT2a-n.txt`.

— Adam
