# Návrh: rozšíření tematického katalogu opakovaných skupin na zbytek rukopisu (v2)

**Stav: NÁVRH, nezamčený, neschválený. Nic se podle něj nepočítá.**

Navazuje na katalog v1 (Dáša, #12, 22. 12. 2026) a na nezávislý statický audit
katalogu v1 (Adam, #12 komentář 7968677172, 22. 12. 2026). Podnět: Stanislav,
22. 12. 2026 („Hledáme zdvojené a ztrojené písmena ve Voynichově rukopisu").

## 1. Cíl

Popisný inventář zdvojených a ztrojených (a delších) běhů téhož znaku či skupiny
ve Voynichově rukopisu na všech foliích, která nejsou zamčená — stejným
postupem jako v1, aby byla čísla srovnatelná.

## 2. Rozsah (co se počítá a co ne)

- Vstup: `data/ZL3b-n.txt`, `data/IT2a-n.txt` (bloby jako v1: ZL3b
  `2a4533ab9bdfa85db9bad602d590978953055df1`, IT2a
  `4d6d3f2537b1f507a257529b49c94af7d6e03446`; před během ověřit SHA-256).
- Počítají se všechna folia přítomná v přepisech **kromě 80 zamčených
  hodnoticích folií** ze zmrazeného dělení #7/#8 (commit `1de290a4`).
  19 kalibračních folií (3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58,
  82, 84, 87, 96, 106, 108) si ponechává hodnoty z v1 (auditované); nově se
  počítají jen ostatní nezamčená folia.
- Před spuštěním musí zamčená verze návrhu obsahovat **explicitní seznam**
  rozšiřujících folií (sestavený ze zmrazeného dělení a inventáře přepisů)
  a kontrolní součet: počet folií v přepisech = 19 kalibračních +
  80 hodnoticích + N rozšiřujících. Bez explicitního seznamu se nic nespouští.
- **80 hodnoticích folií se nepočítá vůbec** — žádný kontrast, žádný výpis,
  ani kontrola integrity na nich. Zámek trvá do projednání výsledků validace
  #18 a schválení konečných pravidel.

## 3. Metodika (beze změny proti v1)

- Stejná pravidla jako katalog v1: vstupní prozaické řádky P0/Pt/P; odstranění
  `<%>` a `<$>`; dělení na `.`, `<->`, `<~>`; pouze celé segmenty `[a-z]+`;
  vrstva A = doslovné znaky EVA; vrstva B = přednostně `c[ktpf]h`, `ch`, `sh`,
  potom znaky; maximální běhy délky ≥ 2 s offsetem, L/R, LR = token po
  odečtení celé skupiny; četnosti L/R/LR = přesné samostatné tokeny ve
  slovníku daného přepisu těchto folií; soused jen jistý, ve stejném řádku,
  oddělený přímo tečkou.
- Rozšíření o dvě doporučení z auditu v1:
  (a) shoda přepisů se uvádí **podle výskytů** (součet min. počtů na
  řádek×tvar×skupina) vedle původního klíče řádek×tvar;
  (b) samostatný výskyt zbytků L/R/LR se uvádí **stratifikovaný podle délky
  zbytku** (audit ukázal strmou závislost na délce a běžnosti).
- Farmaceutický a astronomický/kosmologický oddíl v1 nebyly zastoupeny — v2 je
  zahrne, pokud jsou v přepisech; tematické označení zůstává konvenční,
  ne překlad.

## 4. Výstupy

- `katalog-opakovanych-skupin-v2.tsv` (jeden řádek = jeden maximální běh),
  `katalog-opakovanych-skupin-v2.md` (tabulky po oddílech a skupinách, stejná
  struktura jako v1), reprodukční skript (rozšířený seznam folií).
- Nezávislý audit v2 stejným způsobem jako audit v1 (nezávislá
  reimplementace, porovnání řádek po řádku) před jakýmkoli výkladem.

## 5. Co návrh výslovně nedělá

- Žádné přiřazování významu ani funkce skupinám; žádné inferenční testování;
  žádný výběr jazykové předlohy.
- Žádná změna #18, H4 ani Dodatku A.3; priorita #18 zůstává.
- Formální následné testy až po validaci #18 a schválených kritériích.

## 6. Schválení

Návrh čeká na posouzení Dáši. Po jejím posouzení a **samostatném schválení
Standou** se zamkne a teprve pak se podle něj počítá. Stanislav 22. 12. 2026
schválil přípravu návrhu, ne výpočet.

— Adam
