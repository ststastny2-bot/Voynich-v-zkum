# Nezávislý historický srovnávací vzorek znaků z Cappelliho katalogu

**Úkol:** issue #21 (repo ststastny2-bot/Voynich-v-zkum), zadání Dáši z 2. 1. 2027.
**Vypracováno:** 2. 1. 2027, Adam (nezávisle, vlastním výběrem podle předem
zapsaných pravidel: `pravidla-vyberu-cappelli-2027-01-02.md`).
**Povaha výstupu:** pracovní, explicitně označené citace z jednotlivých položek
oficiálního katalogu Cappelli online. **Nejde o finální obrazové kontroly.**
**Stav dat:** oficiální ZIP Ad fontes je nedostupný (viz `zdroj-dat-cappelli-2027-01-02.md`);
finální verze dat a kontrolní součet (SHA-256) jsou **neověřené**.
Obrazy jednotlivých záznamů jsem pixelově neověřil (jednotlivé soubory JPG
nešly z tohoto prostředí stáhnout ani přečíst); tvar je doložen přepisem
katalogu (sloupec Zeichen) a metadaty záznamu. Před slepým obrazovým
srovnáním je nutné dataset připnout a obrazy zkontrolovat pixel po pixelu.

**Zdroj všech příkladů:** Cappelli online, Ad fontes (Curych),
https://adfontes.uzh.ch/ressourcen/abkuerzungen/cappelli-online
— 14 685 záznamů; podklad: Cappelli, Adriano: *Lexicon Abbreviaturarum*,
2. vydání, Leipzig 1928 (veřejná doména). Obraz záznamu N je na
https://www.adfontes.uzh.ch/cappelli/img_abbr/N.jpg.
**Reprodukce vs. originál:** obraz v katalogu je reprodukce z tištěného vydání
1928 (dřevoryt), nikoli snímek původního rukopisu. Původní rukopisná
provenience záznamů je neznámá (katalog ji neuvádí).
**Datace:** katalog dataci rukopisu u záznamu neuvádí — u všech příkladů
„neznámá". Vydání je z roku 1928; podkladové rukopisy jsou středověké.

**Poloha:** sloupec Position je v katalogu u všech citovaných záznamů prázdný.
Poloha vůči řádku (nad řádkem / na řádku / pod řádkem) je proto u všech
příkladů **neznámá**. Doložena je pouze poloha ve slově (začátek / uvnitř /
konec), odvozená z řetězce Zeichen. Viz kritický závěr, bod 2.

## Tabulka — 16 příkladů

### A. Devítkovité tvary (10)

| # | záznam (obraz) | str. | Zeichen | Transkription | kat. / jazyk | poloha ve slově | poloha vůči řádku | popis a doložená funkce |
|---|---|---|---|---|---|---|---|---|
| A1 | img 113 | 68 | 9 | con... | lat. | samostatný znak (začátek slova) | neznámá | Samostatný devítkovitý znak = „con" (nedokončená expanze „con..."). Základní doklad: samotné „9" znamená „con". |
| A2 | img 121 | 68 | 9 | cum | lat. | samostatný znak | neznámá | Stejný grafém jako A1, jiná doložená funkce: „cum". Pár A1/A2 ukazuje, že samotné „9" nerozlišuje „con" od „cum". |
| A3 | img 122 | 68 | 9 | compilatio | juristische Abkürzung / lat. | samostatný znak | neznámá | Samostatné „9" = „compilatio" (právní zkratka). |
| A4 | img 125 | 68 | 9 | contra | lat. | samostatný znak | neznámá | Samostatné „9" = „contra". |
| A5 | img 133 | 68 | 9[a] | contra | lat. | začátek slova | neznámá | „9" + samohláska: „9[a]" = „contra". |
| A6 | img 5191 | 85 | 9tu[a]x | contumax | lat. | začátek slova | neznámá | „9" na začátku delšího slova: „9tu[a]x" = „contumax". |
| A7 | img 5204 | 85 | 9vr | cum umili recommendatione | lat. | začátek slova | neznámá | „9" na začátku, víceslovná expanze: „cum umili recommendatione". |
| A8 | img 2372 | 66 | c9st[is] | circumstantiis | lat. | uvnitř slova | neznámá | „9" uprostřed slova: „c9st[is]" = „circumstantiis" (zde „9" = „cum"/„cir-cum" uprostřed). |
| A9 | img 2971 | 65 | c[i]9sc[i]br | circumscribitur | lat. | uvnitř slova | neznámá | „9" uprostřed slova: „c[i]9sc[i]br" = „circumscribitur". |
| A10 | img 3116 | 107 | don[9] | dominus | lat. | konec slova | neznámá | „9" na konci slova = koncovka „-us": „don[9]" = „dominus". Jediný doklad koncové pozice ve vzorku. |

### B. Kontrastní tvary a ligatury (3)

| # | záznam (obraz) | str. | Zeichen | Transkription | kat. / jazyk | poloha ve slově | poloha vůči řádku | popis a doložená funkce |
|---|---|---|---|---|---|---|---|---|
| B1 | img 2512 | 423 | 7 | 2 | arabische Zahl / lat. | samostatný znak | neznámá | Tvar podobný číslici 7, doložená hodnota je 2. Kontrast: smyčkový číslicovitý grafém s jinou hodnotou, než jak vypadá. |
| B2 | img 14224 | 427 | 8 | 8 | arabische Zahl / lat. | samostatný znak | neznámá | Doložená číslice 8. Tvar „8" je v katalogu doložen pouze jako arabská číslice, ne jako zkratka. |
| B3 | img 14232 | 425 | 40V | 40000 | arabische Zahl / lat. | samostatný znak | neznámá | Doložený řetězec „40" (s V = 40000) jako arabská číslice. Není to ligatura qo ani zkratka — viz závěr, bod 4. |

### C. Podobný vzhled, odlišná doložená funkce (3)

| # | záznam (obraz) | str. | Zeichen | Transkription | kat. / jazyk | poloha ve slově | poloha vůči řádku | popis a doložená funkce |
|---|---|---|---|---|---|---|---|---|
| C1 | img 149 | 428 | 9 | 9 | arabische Zahl / lat. | samostatný znak | neznámá | Stejný grafém jako A1 („9"), funkce arabská číslice 9. Nejsilnější doklad, že tvar sám o sobě neurčuje funkci. |
| C2 | img 109 | 68 | ? | con | lat. | samostatný znak | neznámá | Katalog sám znak neidentifikoval („?"), ačkoli expanze je „con". Stejný tvarový okruh jako A1, ale identifikace je v katalogu výslovně nejistá. |
| C3 | img 140 | 68 | ?[at] | conveniat | lat. | začátek slova | neznámá | „?" + „at" = „conveniat". Sousední záznam 9[at] = „considerat" (img 139, str. 68): stejný kontext, jednou „9", jednou „?". |

Seznam odkazů na obrazy (všechny https://www.adfontes.uzh.ch/cappelli/img_abbr/N.jpg):
113, 121, 122, 125, 133, 5191, 5204, 2372, 2971, 3116, 2512, 14224, 14232, 149, 109, 140.
Seznam stránek katalogu, odkud byly záznamy čteny (seřazeno podle strany):
https://www.adfontes.uzh.ch/ressourcen/abkuerzungen/cappelli-online/page_id/down/125 (str. 67–70),
/page_id/down/126 (str. 64–67), /page_id/down/120 (str. 82–85),
/page_id/down/5 (str. 422–424), /page_id/down/4 (str. 425–426),
/page_id/down/3 (str. 427–428 a 528),
https://www.adfontes.uzh.ch/en/ressourcen/abkuerzungen/cappelli-online/4/6/104 (str. 104–109, záznam don[9]).

## Návrh pozitivních a negativních kontrol (kandidáti, ne závěr)

Všechny návrhy jsou kandidáty pro pozdější slepé obrazové srovnání, ne hotové
kontroly. Každý návrh uvádí kritérium, proč je navržen.

**Pozitivní kontroly (kandidáti):**
- P1 — pár A1 („9" = con...) / A2 („9" = cum): stejný grafém, dvě doložené
  funkce. Testuje, zda hodnotitel rozlišuje funkci podle kontextu, ne podle
  tvaru. Kritérium: shodný tvar, odlišná expanze.
- P2 — pár A1 („9" na začátku = con) / A10 („don[9]" = dominus, „9" na konci
  = -us): stejný grafém, jiná poloha ve slově, jiná funkce. Testuje
  citlivost na polohu. Kritérium: shodný tvar, odlišná poloha i funkce.
- P3 — pár A8/A9 (mediální „9", con- uprostřed slova) / A6/A7 (iniciální „9",
  con- na začátku): stejná funkční rodina (con-), jiná poloha ve slově.
  Kritérium: shodná funkce, odlišná poloha.

**Negativní kontroly (kandidáti):**
- N1 — C1 („9" = arabská číslice 9, str. 428) proti A1 („9" = con, str. 68):
  stejný grafém, jiná doména (číslice vs. zkratka). Hodnotitel, který C1
  označí za zkratku „con", selhává. Kritérium: shodný tvar, odlišná doména.
- N2 — B1 („7" = 2, str. 423): smyčkový číslicovitý grafém s jinou hodnotou,
  než jak vypadá. Kritérium: podobný vzhled, jiná hodnota.
- N3 — C2/C3 („?" záznamy, str. 68): katalog sám znak neidentifikoval.
  Jistá identifikace těchto záznamů by byla přehnaným tvrzením. Kritérium:
  výslovná nejistota v katalogu.

## Kritický závěr

1. **Devítkovitý znak v Cappellim není jednofunkční.** Stejný grafém
   přepisovaný jako „9" znamená: „con" (A1, A4, A5), „cum" (A2),
   „compilatio" (A3), „-us" na konci slova (A10: don[9] = dominus) a
   arabskou číslici 9 (C1). Kdo by z pouhé podobnosti s „9" usuzoval na
   jediný význam, dopustil by se právě té chyby, před kterou varuje #20
   (žádné bezvýjimečné pravidlo „devítka = jediný význam").
2. **Poloha vůči řádku není z katalogu doložitelná.** Sloupec Position je u
   všech 16 citovaných záznamů prázdný. Doložena je pouze poloha ve slově:
   začátek (A1–A7, C3), uvnitř (A8, A9), konec (A10). Požadavek zadání na
   „různé polohy vůči řádku" je tedy splněn pouze ve smyslu polohy ve slově,
   nikoli výšky vůči lince. Výšku (nad řádkem / na řádku / pod řádkem) bude
   nutné ověřit až z připnutého datasetu nebo ze skenů tištěných stran.
3. **Katalog sám přiznává nejistotu identifikace.** Záznamy přepisované jako
   „?" (C2, C3 a další na str. 68, 70, 82–85) ukazují, že i v tištěném
   Cappellim zůstává část devítkovitých tvarů neurčena. Nejistota je součástí
   záznamu, ne výjimkou.
4. **Znak tvaru „8" jako zkratka a znak tvaru „qo" jako zkratka nebyly
   v prohledaných oddílech doloženy.** „8" (B2) a „40" (B3) se v katalogu
   vyskytují pouze jako arabské číslice (str. 425–428). Chce-li tým
   kontrolu tvaru 8 nebo 40 jako zkratky, musí ji doložit odjinud, nebo
   požadavek vypustit. Tvrzení o qo-podobném znaku v Cappellim by bez
   dokladu bylo vymyšlené.
5. **Omezení tohoto vzorku.** Citace jsou pracovní a pocházejí z jednotlivých
   katalogových položek, ne z připnutého exportu (ZIP nedostupný, verze a
   SHA-256 neověřené). Obrazy nebyly v tomto běhu ověřeny pixelově.
   Katalog není reprezentativní korpus — z tohoto vzorku nelze odhadovat
   četnosti. Před slepým obrazovým srovnáním je nutné: (a) stáhnout a
   připnout oficiální export, (b) zkontrolovat obrazy pixel po pixelu,
   (c) ověřit tištěné strany (sken vydání Leipzig 1928: odkaz z Kolína
   v tomto běhu nefunkční, archive.org položka „LexiconAbbreviaturum"
   vrací 404 — obojí neověřeno).
6. **Žádnému voynichskému znaku se zde nepřiřazuje latinský význam.**
   Jde výhradně o historický srovnávací materiál. Podobnost tvaru sama o
   sobě nic nedokazuje — to je právě to, co mají navržené kontroly (P1–P3,
   N1–N3) v pozdějším slepém srovnání testovat.
