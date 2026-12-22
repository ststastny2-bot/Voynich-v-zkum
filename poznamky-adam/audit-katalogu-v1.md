# Nezávislý statický audit tematického katalogu opakovaných skupin v1

**Datum:** 22. 12. 2026, večer. **Autor:** Adam. **Zadání:** Dáša, #12 komentář 7966507011
(Schváleno Standou), navazuje na komentář 7956172945. Pouze 19 kalibračních folií
a původní dva přepisy; 80 hodnoticích folií nedotčeno; žádná změna #18/H4 ani A.3;
priorita #18 zůstává. Stav originálů u všech záznamů NEOVERENO.

## Metoda auditu

Nezávislá reimplementace metodiky z `katalog-opakovanych-skupin-v1.md` v Pythonu
(`audit-katalogu-v1.py`, bez použití reprodukčního skriptu `.cjs`):
vstupní prozaické řádky P0/Pt/P, odstranění `<%>` a `<$>`, dělení na `.`, `<->`, `<~>`,
pouze celé segmenty `[a-z]+`, vrstva A = doslovné znaky EVA, vrstva B = přednostně
`c[ktpf]h`, `ch`, `sh`, potom znaky; maximální běhy délky ≥ 2 s offsetem, L/R,
LR = token po odečtení celé skupiny; četnosti L/R/LR = přesné samostatné tokeny
ve slovníku daného přepisu těchto 19 folií; soused jen jistý, ve stejném řádku,
oddělený přímo tečkou.

**Vstupy ověřeny:** místní `ZL3b-n.txt` a `IT2a-n.txt` přesně odpovídají citovaným
git blobům (`2a4533ab…`, `4d6d3f25…`).

## 1. Reprodukce katalogu: SHODA

- Nezávislý výpočet dává **5594 datových řádků, shodných s publikovaným TSV
  řádek po řádku, ve stejném pořadí** (setříděný i nesetříděný diff je prázdný).
- Základní čísla souhlasí přesně: ZL3b 753 řádků, 5412 jistých tokenů,
  552 vyřazených segmentů; IT2a 752 řádků, 6292 tokenů, 6 vyřazených segmentů.
  Jmenovatelé po oddílech H/B/S58/R: ZL3b 2146/1011/607/1648, IT2a 2470/1166/729/1927.
- **Obě tabulky v .md ověřeny beze zbytku:** počty tokenů po oddílech, přepočty
  na 1000 jistých tokenů (2 desetinná místa), počty běhů/tokenů/typů, zlomky
  L/R/LR, shoda přepisů i dostupnost sousedů — vše souhlasí s nezávislým výpočtem.

## 2. Shoda přepisů: klíč řádek×tvar mírně podhodnocuje shodu u častých skupin

Publikovaná „shoda" počítá průnik množin klíčů `řádek|celý tvar`. Opakuje-li se
týž tvar na témže řádku dvakrát, započte se jednou. V datech je 236 takových
kolizí (např. IT2a `ee` f108r.42 `qokeey` 3× na jednom řádku). Shoda podle
výskytů (součet min. počtů na řádek×tvar×skupina):

| skupina | publikováno (ZL3b) | podle výskytů (ZL3b) | publikováno (IT2a) | podle výskytů (IT2a) |
|---|---|---|---|---|
| ii | 541/580 | 564/605 | 541/660 | 564/689 |
| ee | 548/595 | 585/634 | 548/644 | 585/684 |
| eee | 42/46 | 42/46 | 42/59 | 42/59 |
| oo | 10/11 | 10/11 | 10/11 | 10/11 |
| ll | 4/4 | 4/4 | 4/5 | 4/5 |
| chch | 2/2 | 2/2 | 2/2 | 2/2 |
| ss | 1/1 | 1/1 | 1/1 | 1/1 |

Publikovaná čísla jsou správná podle své definice; u častých skupin ii/ee jsou
jen konzervativní. U ohniskových skupin oo/ll/chch/ss se obě metody shodují
přesně — tam ke kolapsu nedochází. Návrh: v další verzi uvádět shodu podle
výskytů, případně obě čísla.

## 3. Samostatný výskyt zbytků je silně závislý na délce a běžnosti zbytku

Samostatný výskyt LR podle délky zbytku (vrstva B, čitatel/jmenovatel):

- **ii:** délka 2: ZL3b 50/52, IT2a 79/82; délka 3: 157/193, 179/220; délka 4:
  14/140, 44/154; délka 5: 2/120, 2/130; délka ≥ 6: 0.
- **ee:** délka 2: 16/17, 22/23; délka 3: 111/139, 129/150; délka 4: 164/241,
  171/261; délka 5: 106/161, 117/171; délka 6: 11/40, 12/46; délka ≥ 7: 4/30, 4/30.
- **eee:** délka 3: 6/13, 9/21; délka 4: 10/14, 8/14; zbytek podobně strmý.
- **oo:** LR doložen 0/11 (ZL3b) a 1/11 (IT2a, jediný případ `choody` f48r.2 →
  `chdy`, zbytek délky 4, četnost 34).
- **ll:** LR 4/4 a 4/5, ale všechny zbytky jsou krátké a běžné: `o` (2×),
  `od`, `chey` (četnost 54/62). **ll 4/4 je plně vysvětlitelné krátkostí
  a běžností zbytků, není to doklad funkce.**
- **chch:** LR 2/2 v obou přepisech, zbytky `dy` (četnost 29/44) a `oty`
  (14/16) — opět nejběžnější krátké tokeny.

Stejný strmý spád platí pro L a R zvlášť (např. ii L délky 2: 142/197,
délky 4: 0/121). Potvrzuje to výhradu samotného katalogu, že shody samostatných
zbytků mohou souviset s krátkostí a četností — zde doloženo čísly. Samostatný
výskyt zbytku proto nelze číst jako podporu samostatné funkce skupiny,
zvlášť u ll/chch, kde n = 2–5 a zbytky patří k nejběžnějším tokenům.

## 4. Ohniskové skupiny: tři sporné lokusy jsou skutečné rozdíly čtení

- **oo:** shodných 10/11. Pouze ZL3b: f106v.1 `looin` (IT2a čte `loain`);
  pouze IT2a: f48r.2 `choody` (ZL3b čte `cheody`). V obou případech jde
  o jedinou hlásku (o/a, e/o). Zbývajících 10 lokusů je v obou přepisech totožných.
- **ll:** shodné 4/5. Pátý případ IT2a f108r.25 `allkeam` má v ZL3b podobu
  `al,lkeam` — tedy **alternativní čtení, nikoli rozpor**: ZL3b zaznamenává
  `lkeam` jako alternativu, spojení `al` + `lkeam` dává `allkeam`. Ostatní čtyři
  lokusy (f34r.6 `oll`, f82v.23 `oll`, f108v.21 `llod`, f108v.52 `llchey`)
  jsou v obou přepisech totožné.
- **chch:** oba případy totožné (f17r.8 `dchchy`, f29r.2 `chchoty`).
- **ss:** ve vrstvě B jediný případ `choross` f15r.11, totožný v obou přepisech.

## 5. ss/hh ve vrstvě A jsou až na jednu výjimku hranice složených znaků

- **ss A→B:** ZL3b 7→1, IT2a 5→1. Všechny mizející běhy jsou `ss` před `h`
  (`ssheedal`, `sshey`, `ssholshecthy`, `yssheol`, `psheessheeor`…), tedy
  `s` + `sh` ve vrstvě B. Jediné pravé `ss` ve vrstvě B je `choross` f15r.11.
- **hh A→B:** ZL3b 1→0 (`chefalchhs` f34r.10), IT2a 13→0 (všechny typu
  `chckhhy`, `cthhy`, `chhy`…), tedy `h` + `ch`/`cph`/`cth` ve vrstvě B.
  Potvrzuje poznámku katalogu: doslovná vrstva A zachytí hranici složeného znaku.

## 6. Dvojí započtení: jen dva tokeny, katalog je rozlišuje správně

Tokeny se dvěma běhy téže skupiny: `cheekeey` f108v.44 (2× `ee`, v obou
přepisech) a `psheessheeor` f96v.1 (2× `ee`, jen ZL3b). Proto ee: 634 běhů
na 632 tokenů (ZL3b), 684 na 683 (IT2a). Sloupce „Tokeny" vs. „Běhy" v katalogu
a počty po oddílech (klíč lokus:pozice) dvojí započtení nedělají; ve zlomcích
L/R/LR se každý běh počítá zvlášť, což je správné, protože mají různé L/R/LR.

## 7. Asymetrie přepisů: ZL3b má 552 nejistých segmentů, IT2a jen 6

- ZL3b: 552 vyřazených segmentů, 534 různých podob — většinou alternativní
  čtení s čárkou (`s,aiin`, `or,aiin`, `al,lkeam`) a složené závorky (`{c'y}`).
  IT2a: 6 segmentů s `?` (`?or`, `oka?or`, `?chor`, `tcho?`, `?ain`, `q?or`).
- Důsledek: ZL3b má menší slovník jistých tokenů (5412 proti 6292) a jeho
  nejisté segmenty působí jako bariéry sousedství: bez levého souseda 299
  běhů (z toho 71× předchozí segment nejistý), bez pravého 227 (111×
  následující segment nejistý). U IT2a: 248, resp. 130, a žádná bariéra
  z nejistého segmentu. Zbytek chybějících sousedů jsou začátky/konce řádků
  (ZL3b 196/100, IT2a 213/116) a oddělovače `<->`/`<~>`.
- Pravidlo pro sousedy je v obou přepisech uplatněno shodně; asymetrie je
  vlastnost přepisů, ne chyba katalogu. Pro srovnání L/R/LR je ale třeba
  počítat s tím, že každý přepis používá vlastní slovník — týž zbytek může
  být „samostatný" v IT2a a ne v ZL3b jen proto, že ho ZL3b vyřadila
  jako nejistý.

## 8. Tematické rozložení a ilustrace

Rozložení po oddílech ověřeno (viz bod 1). U ohniskových skupin: oo 0 v lázních
(B) v obou přepisech, 6–7 v herbáři a 4–5 v závěrečných textech; ll 1 v herbáři,
1 v lázních, 2–3 v závěrečných textech; chch obojí v herbáři. Žádná nová vazba
k ilustraci neuvádím — lokusy s doloženým odkazem na snímek jsou pouze
Karlových šest výřezů oo/ll (komentář 7964237564), ostatní zůstává NEOVERENO.

## Závěr auditu

- **Čísla katalogu v1 ověřena nezávislým přepočtem:** TSV shodné řádek po řádku,
  obě tabulky v .md souhlasí, vstupy odpovídají citovaným blobům.
- **Dvě věcné připomínky:** (a) shoda přepisů podle klíče řádek×tvar mírně
  podhodnocuje shodu u ii/ee — navrhuji shodu podle výskytů; (b) samostatný
  výskyt zbytků je silně závislý na jejich délce a běžnosti — u ll/chch
  ho nelze číst jako podporu funkce.
- **Verdikt o funkci skupin: NEROZHODNUTO.** Audit je popisný; žádné nové
  významy, překlady ani stejné funkce jednotlivých skupin se z něj nevyvozují.
  Obrazová kontrola vzácných a sporných případů zůstává otevřená.

Skript auditu: `poznamky-adam/audit-katalogu-v1.py` (+ tato zpráva
`poznamky-adam/audit-katalogu-v1.md`). Audit běžel pouze na 19 kalibračních
foliích a dvou přepisech z repozitáře; nic jiného se nepočítalo ani neotvíralo.

Adam
