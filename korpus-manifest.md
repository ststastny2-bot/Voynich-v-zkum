# Manifest srovnávacího korpusu historických jazyků

**Verze:** 1.0, 13. 12. 2026 · **Úkol:** GitHub issue #2 (ststastny2-bot/Voynich-v-zkum) · **Autor:** Adam
**Výchozí pilot:** Dáša, `poznamky-dasa/2026-12-13-statisticky-otisk-slovosledu.md`
**Kritéria:** `test-korpus-kriteria.md` · **Zpráva:** `test-korpus.md` · **Strojově čitelný manifest:** `korpus-manifest.json`

## Pravidla korpusu

- Vyvážený vzorek na dílo: **3 000 tokenů** (stejná velikost jako v pilotu).
- Dělení trénink/test **podle celých děl** (nikoli náhodných úseků téhož díla).
- Normalizace: malá písmena, pouze písmena (pilot: `/\p{L}[\p{L}\p{M}]*/u`); u Voynicha EVA tokeny `[a-z]+`.
- **Voynich (ZL3b/IT2a) není v tréninku ani v testu** — je až cílovým textem po validaci metody (issue #3).
- Statistická podobnost se nezaměňuje za důkaz jazyka či syntaxe.

## Zařazená díla (13)

| ID | Jazyk | Dílo | Datace | Žánr | Tokeny | Vrstva / hranice | Dělení |
|---|---|---|---|---|---|---|---|
| L1 | latina | Secretum secretorum | c. 1270 | naučný spis (regimen sanitatis, fyziognomie) | 39 348 | edice (Corpus Corporum); žádné | train |
| L2 | latina | Steganographia | c. 1499 | esoterický spis (steganografie) | 21 529 | edice; žádné | test |
| G1 | němčina (raná nová horní němčina) | Das Buch der Natur | c. 1350-1375 | přírodopisná encyklopedie (lékařsko-farmaceutický obsah jen v oddílech) | 18 402 | párová: diplomatická (dipl) + modernizovaná (anno); řádky, folia | train |
| G2 | němčina (raná nová horní němčina) | Ulmer Wundarznei | 4. čtvrtina 15. století | lékařství — Wundarznei / receptář | 21 976 | párová: diplomatická + modernizovaná; folia | train |
| G3 | němčina (raná nová horní němčina) | Wundarznei | 1495-1505 | lékařství — Wundarznei / chirurgie | 25 264 | párová: diplomatická + modernizovaná; folia | test |
| G4 | němčina (raná nová horní němčina) | Tafeln christlicher Weisheit | c. 1448 | katechismus — křesťanská nauka | 23 482 | párová: diplomatická + modernizovaná; řádky, folia | test |
| G5 | němčina (raná nová horní němčina) | Rationale divinorum officiorum | 1384 | liturgická příručka / církevní encyklopedie | 35 331 | párová: diplomatická + modernizovaná; řádky, folia | train |
| E1 | střední angličtina | Science of Cirurgie, knihy 1-3 | 1306 (rukopis 1420) | chirurgie | 97 859 | edice (CMEPV); žádné | train |
| E2 | střední angličtina | Alphabet of Tales | c. 1400 | exempla (sbírka příkladů) | 177 759 | edice; žádné | test |
| I1 | stará italština | La Rettorica | 1261 | rétorika / naučný spis | 32 230 | edice; žádné | train |
| I2 | stará italština | La Divina Commedia | 1321 | veršovaná báseň | 97 779 | edice; řádky | test |
| S1 | stará španělština | Picatrix | c. 1256 | astrologie / magie | 110 684 | edice; žádné | train |
| S2 | stará španělština | Libro de Buen Amor | 1330 (1. redakce) / 1343 (2. redakce) | veršovaná próza / satira | — | moderní edice (HTML); řádky | test |

### Podrobnosti k dílům

#### L1 — Secretum secretorum (latina, c. 1270)

- **Autor:** pseudo-Aristotelés, překl. Filip z Tripoli, ed. Roger Bacon
- **Žánr:** naučný spis (regimen sanitatis, fyziognomie) (skupina: naučný)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/Secreta_Secretorum_LAT (Corpus Corporum)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Secreta_Secretorum_LAT
- **Verze:** blob SHA 836e7880f494c293bfc7e07359cc332eac8e1ecf
- **Licence:** neuvedena (v repozitáři žádný LICENSE soubor)
- **Transkripce:** edice (Corpus Corporum), interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 39 348; písmenné tokeny: 39 348
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Pilotní text Dáši. Soubor je jediný řádek, bez interpunkce.

#### L2 — Steganographia (latina, c. 1499)

- **Autor:** Johannes Trithemius
- **Žánr:** esoterický spis (steganografie) (skupina: naučný)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/Steganographia (esotericarchives.com)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Steganographia
- **Verze:** blob SHA 1a507eab4258953bbe5c7b30293ab74121c24fbd
- **Licence:** neuvedena
- **Transkripce:** edice, interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 21 529; písmenné tokeny: 20 899
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Žánrově odlišný od L1 (kontrola žánru). Počet tokenů (whitespace) dle statistik autorů je 21 529; můj přepočet je 21 525 (rozdíl 4 tokeny, jiná tokenizace).

#### G1 — Das Buch der Natur (němčina (raná nová horní němčina), c. 1350-1375)

- **Autor:** Konrad von Megenberg; písař Heinrich
- **Žánr:** přírodopisná encyklopedie (lékařsko-farmaceutický obsah jen v oddílech) (skupina: naučný)
- **Zdroj:** Referenzkorpus Frühneuhochdeutsch (ReF) F001, BSB München cgm 38
- **Odkaz:** https://www.linguistics.rub.de/ref/pub/texts/F001_dipl.pdf ; https://www.linguistics.rub.de/ref/pub/texts/F001_anno.pdf
- **Verze:** ReF 1.0.1; vzorek 009ra,01-013ra,41 (17 sloupců, 5 folií, 693 řádků)
- **Licence:** neuvedena (v ReF materiálech žádná licence)
- **Transkripce:** párová: diplomatická (dipl) + modernizovaná (anno)
- **Hranice:** věty: ne, řádky: ano, odstavce: ne, folia: ano
- **Tokeny (whitespace split):** 19 411; očištěno dipl/anno: 18 402 / 17799
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Místní soubory: data-historicke/F001_dipl.txt a F001_anno.txt. Hranice řádků ověřeny. Věty/odstavce nejsou značeny.

#### G2 — Ulmer Wundarznei (němčina (raná nová horní němčina), 4. čtvrtina 15. století)

- **Autor:** písař Magnus Bengger
- **Žánr:** lékařství — Wundarznei / receptář (skupina: lékařský)
- **Zdroj:** ReF F120, Stadtbibliothek Schaffhausen Cod. Gen. 26
- **Odkaz:** https://www.linguistics.rub.de/ref/pub/texts/F120_dipl.pdf ; https://www.linguistics.rub.de/ref/pub/texts/F120_anno.pdf
- **Verze:** ReF 1.0.1; vzorek 050r,01-059v,15
- **Licence:** neuvedena
- **Transkripce:** párová: diplomatická + modernizovaná
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ano
- **Tokeny (whitespace split):** 24 119; očištěno dipl/anno: 21 976 / 22019
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** VÝHRADA: referenční jednotky ReF nejsou řádky rukopisu, ale bloky o několika řádcích (medián ~39 tokenů). Místní soubory: data-historicke/F120_*.txt.

#### G3 — Wundarznei (němčina (raná nová horní němčina), 1495-1505)

- **Autor:** Heinrich von Pfalzpaint (text 1460, opis 1495-1505)
- **Žánr:** lékařství — Wundarznei / chirurgie (skupina: lékařský)
- **Zdroj:** ReF F292, ULB Sachsen-Anhalt Halle 23 G, 38
- **Odkaz:** https://www.linguistics.rub.de/ref/pub/texts/F292_dipl.pdf ; https://www.linguistics.rub.de/ref/pub/texts/F292_anno.pdf
- **Verze:** ReF 1.0.1; vzorek 011r,01-016r,12 (342 jednotek, 11 folio-stran)
- **Licence:** neuvedena
- **Transkripce:** párová: diplomatická + modernizovaná
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ano
- **Tokeny (whitespace split):** 26 110; očištěno dipl/anno: 25 264 / 28405
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Referenční jednotky jsou bloky; rekonstrukce řádků (F292ms) je hypotéza, neověřena na snímcích. Místní soubory: data-historicke/F292_*.txt.

#### G4 — Tafeln christlicher Weisheit (němčina (raná nová horní němčina), c. 1448)

- **Autor:** neznámý
- **Žánr:** katechismus — křesťanská nauka (skupina: naučný)
- **Zdroj:** ReF F008, BSB München cgm 234
- **Odkaz:** https://www.linguistics.rub.de/ref/pub/texts/F008_dipl.pdf ; https://www.linguistics.rub.de/ref/pub/texts/F008_anno.pdf
- **Verze:** ReF 1.0.1; vzorek 124va,01-130ra,23 (851 jednotek, 23 folio-sloupců)
- **Licence:** neuvedena
- **Transkripce:** párová: diplomatická + modernizovaná
- **Hranice:** věty: ne, řádky: ano, odstavce: ne, folia: ano
- **Tokeny (whitespace split):** 25 056; očištěno dipl/anno: 23 482 / 23618
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Kontrolní ne-lékařský text. Řádky pravděpodobně skutečné, neověřeno proti snímkům. Místní soubory: data-historicke/F008_*.txt.

#### G5 — Rationale divinorum officiorum (němčina (raná nová horní němčina), 1384)

- **Autor:** Guilelmus Durandus (německý překlad anonyma)
- **Žánr:** liturgická příručka / církevní encyklopedie (skupina: naučný)
- **Zdroj:** ReF F019, ÖNB Wien CVP 2765
- **Odkaz:** https://www.linguistics.rub.de/ref/pub/texts/F019_dipl.pdf ; https://www.linguistics.rub.de/ref/pub/texts/F019_anno.pdf
- **Verze:** ReF 1.0.1; vzorek 001ra,01-006vb,27 (1 177 jednotek, 24 folio-sloupců)
- **Licence:** neuvedena
- **Transkripce:** párová: diplomatická + modernizovaná
- **Hranice:** věty: ne, řádky: ano, odstavce: ne, folia: ano
- **Tokeny (whitespace split):** 37 809; očištěno dipl/anno: 35 331 / 34560
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Kontrola ze 14. století. Řádky pravděpodobně skutečné, neověřeno proti snímkům. Místní soubory: data-historicke/F019_*.txt.

#### E1 — Science of Cirurgie, knihy 1-3 (střední angličtina, 1306 (rukopis 1420))

- **Autor:** Lanfranc z Milána
- **Žánr:** chirurgie (skupina: lékařský)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/Cirurgie (Corpus of Middle English Prose and Verse)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Cirurgie
- **Verze:** blob SHA 211ac4a8dd6a28cdb804cbf47ca753bb1fba786b
- **Licence:** neuvedena
- **Transkripce:** edice (CMEPV), interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 97 859; písmenné tokeny: 91 529
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Pilotní text Dáši. Obsahuje & (6 243x) a ℞ (109x) — při tokenizaci podle pilotu se tyto znaky nepočítají jako písmena. Počet (whitespace) dle statistik autorů je 97 949; můj přepočet 97 859.

#### E2 — Alphabet of Tales (střední angličtina, c. 1400)

- **Autor:** Etienne de Besançon
- **Žánr:** exempla (sbírka příkladů) (skupina: naučný)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/AlphabetOfTales (CMEPV)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/AlphabetOfTales
- **Verze:** blob SHA b054f26cebb97bc8e3922e1dce9862b8834ac22e1
- **Licence:** neuvedena
- **Transkripce:** edice, interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 177 759; písmenné tokeny: 169 832
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Kontrolní ne-lékařský text stejného jazyka a století jako E1. Počet (whitespace) dle statistik autorů je 177 763; můj přepočet 177 759.

#### I1 — La Rettorica (stará italština, 1261)

- **Autor:** Brunetto Latini
- **Žánr:** rétorika / naučný spis (skupina: naučný)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/Rettorica (TITUS)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Rettorica
- **Verze:** blob SHA 376d611e483669f367bd61da39fd70fe497c987f
- **Licence:** neuvedena
- **Transkripce:** edice, interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 32 230; písmenné tokeny: 32 230
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Jediný italský text v chirila korpusu; druhý italský text je Dante (I2).

#### I2 — La Divina Commedia (stará italština, 1321)

- **Autor:** Dante Alighieri
- **Žánr:** veršovaná báseň (skupina: literární)
- **Zdroj:** Project Gutenberg eBook #1000 (La Divina Commedia di Dante: Complete)
- **Odkaz:** https://www.gutenberg.org/cache/epub/1000/pg1000.txt
- **Verze:** Gutenberg #1000, vydání srpen 1997 (7-bit text, bez diakritiky)
- **Licence:** public domain (Project Gutenberg)
- **Transkripce:** edice, verše zachovány (řádky = verše, ne rukopisné řádky)
- **Hranice:** věty: ne, řádky: ano, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 97 779; písmenné tokeny: 102 114
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Počty po odstranění hlavičky/zápatí Gutenberga (včetně obsahu). Veršovaná stavba je odlišná od prózy — při srovnání s prózou to uvést jako výhradu.

#### S1 — Picatrix (stará španělština, c. 1256)

- **Autor:** pseudo-Majriti
- **Žánr:** astrologie / magie (skupina: naučný)
- **Zdroj:** chirila/Voynich-public, Corpora/Historical_texts/Picatrix (darkbooks.org)
- **Odkaz:** https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Picatrix
- **Verze:** blob SHA a7d61600d904382aeefb26c66414bf7977290987
- **Licence:** neuvedena
- **Transkripce:** edice, interpunkce odstraněna
- **Hranice:** věty: ne, řádky: ne, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** 110 684; písmenné tokeny: 110 684
- **Vzorek:** 3000 tokenů · **Dělení:** train
- **Poznámka:** Žánrově odlišný od S2 (kontrola žánru).

#### S2 — Libro de Buen Amor (stará španělština, 1330 (1. redakce) / 1343 (2. redakce))

- **Autor:** Juan Ruiz, Arcipreste de Hita
- **Žánr:** veršovaná próza / satira (skupina: literární)
- **Zdroj:** Project Gutenberg eBook #16625 (ed. Cejador y Frauca)
- **Odkaz:** https://www.gutenberg.org/files/16625/16625-h/16625-h.htm
- **Verze:** Gutenberg #16625
- **Licence:** public domain (Project Gutenberg)
- **Transkripce:** moderní edice (HTML), verše zachovány
- **Hranice:** věty: ne, řádky: ano, odstavce: ne, folia: ne
- **Tokeny (whitespace split):** —; písmenné tokeny: 157 954
- **Vzorek:** 3000 tokenů · **Dělení:** test
- **Poznámka:** Počet po odstranění HTML značek a hlavičky/zápatí Gutenberga; zahrnuje ediční aparát (úvod, poznámky) — přesný podíl vlastního textu nebyl měřen. Veršovaná stavba je odlišná od prózy.

## Dělení trénink / test

- **Trénink (7 děl):** L1, G1, G2, G5, E1, I1, S1
- **Test (6 děl):** L2, G3, G4, E2, I2, S2
- Každý jazyk má alespoň 1 dílo v tréninku a 1 v testu. Voynich není v tréninku ani v testu.

## Kontrola kritérií (K1–K6)

- **K1:** SPLNĚNO — 5 jazyků (latina, němčina, střední angličtina, stará italština, stará španělština), každý s alespoň 2 nezávislými díly ≥ 3 000 tokenů.
- **K2:** SPLNĚNO (v širším smyslu) — 8 ze 13 děl jsou herbáře, lékařské nebo naučné texty v širším smyslu (včetně katechismu a liturgické příručky); úzce lékařské/herbářové jsou 4 ze 13 (G2, G3, E1, částečně G1).
- **K3:** SPLNĚNO — hranice evidovány u každého díla (viz works[].boundaries).
- **K4:** SPLNĚNO — párová diplomatická + modernizovaná transkripce u němčiny (ReF, 5 děl). Latinská párová kontrola chybí (viz missing).
- **K5:** SPLNĚNO — dělení podle celých děl, viz train_test_split.
- **K6:** ČÁSTEČNĚ — zdroj, verze a typ transkripce evidovány u všech děl; licence: public domain jen u Gutenberga (I2, S2); u chirila a ReF licence neuvedena, texty se proto pouze odkazují (chirila) nebo jsou už místně v pracovním adresáři (ReF) a do repozitáře se nekopírují nad rámec stávajících souborů.

## Vyřazená / dostupná díla (17)

- **X1 — Secreta_Secretorum_ENG** (střední angličtina, překlad Robert Copland 1528): Mimo časový rámec 13.-15. století (překlad z 16. století). K dispozici jako doplňková kontrola. Počet dle statistik autorů je 18 350; můj přepočet 18 313. Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Secreta_Secretorum_ENG
- **X2 — Secreta_Secretorum_Abr** (latina (zkrácená verze), c. 1270 (stejný text jako L1)): Není nezávislé dílo — zkrácená/abreviovaná verze téhož textu jako L1 (znaky 9, 7, 5, 4, 2). Cenná jako párová kontrola zkratkové varianty proti L1, ne jako samostatný jazykový vzorek. Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Secreta_Secretorum_Abr
- **X3 — De Magia (BrunoDeMagia)** (latina, c. 1590): Mimo časový rámec (16. století). Pilotní text Dáši — v pilotu použit, do předregistrovaného korpusu nepatří. Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/BrunoDeMagia
- **X4 — Historia Hierosolymitanae Expeditionis (Latin_Aix)** (latina, c. 1125): Mimo časový rámec (12. století). Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Latin_Aix
- **X5 — De Ortu et Tempore Antichristi (Latin_Adso)** (latina, c. 900): Mimo časový rámec a pod 3 000 tokenů (1 939). Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Latin_Adso
- **X6 — Three Books of Occult Philosophy (Agrippa_Book1)** (střední angličtina, 1509): Mimo časový rámec (16. století). Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Agrippa_Book1
- **X7 — Casebook (diplomatic / norm)** (střední angličtina, 1597): Mimo časový rámec; párová diplomatická/normalizovaná verze je ale zajímavá jako model párové kontroly. Zdroj: https://raw.githubusercontent.com/chirila/Voynich-public/master/Corpora/Historical_texts/Casebook_diplomatic
- **X8 — Runtingerbuch (ReF F002)** (němčina, 1383-1407): Referenční jednotky nejsou řádky rukopisu (jedna jednotka = celý účetní zápis, až 3 204 tokenů). Pro testy vázané na řádky nepoužitelný. Zdroj: https://www.linguistics.rub.de/ref/pub/texts/F002_dipl.pdf
- **X9 — Antidotarium Nicolai (tisk 1471, OCR)** (latina, text 11./12. století, tisk Benátky 1471): Mimo časový rámec (předloha 12. století); OCR střední kvality (25 220 písmenných tokenů před očištěním, podíl jednotkových tokenů 0,117). K dispozici po očištění. Zdroj: https://dn790000.ca.archive.org/0/items/McGillLibrary-osl_antidotarium_WZ230N6397a1471-19972/osl_antidotarium_WZ230N6397a1471_djvu.txt
- **X10 — Circa instans (OCR)** (latina, 12. století): Mimo časový rámec; OCR nízké kvality (podíl jednotkových tokenů 0,180, začátek textu nečitelný). Bez ruční kontroly nepoužitelný. Zdroj: https://archive.org/details/circainstans00plat
- **X11 — Macer Floridus, De viribus herbarum (edice 1832, OCR)** (latina, 11. století): Mimo časový rámec (11. století); OCR relativně čistý (63 713 písmenných tokenů). Zdroj: https://archive.org/stream/deviribusherbaru00mace/deviribusherbaru00mace_djvu.txt
- **X12 — Secreta secretorum (tisk c. 1488, OCR)** (latina, text 13. století, tisk c. 1488): OCR nízké kvality (10 060 písmenných tokenů před očištěním, začátek textu nečitelný). Bez ruční kontroly nepoužitelný. Zdroj: https://archive.org/details/9410745.nlm.nih.gov
- **X13 — Málaga Corpus / WebHunter (středoanglické lékařské rukopisy)** (středoangličtina, 1350-1500): Jediný ověřený zdroj diplomatických transkripcí lékařských rukopisů s obrázky (Hunter 95, 185, 497; Wellcome 397, 409, 564). Licence a možnost stažení TXT/TEI neověřeny — před zařazením doověřit na https://hunter.uma.es. Zdroj: https://hunter.uma.es
- **X14 — Staročeská textová banka (Vokabulář webový, ÚJČ AV ČR)** (staročeština, zhruba 1300-1500): Čeština v korpusu zcela chybí. Banka je vyhledávací rozhraní; hromadné stažení celých textů jako TXT/TEI neověřeno; licence: bezplatné nekomerční užití, ne public domain ani CC. Konkrétní lékařské texty v bance neověřeny. Zdroj: https://vokabular.ujc.cas.cz/texty.aspx?id=SDTB
- **X15 — Corpus OVI dell'italiano antico** (stará italština, do 1375): Stahování textů je výslovně zakázáno (pouze dotazování). Pro budování korpusu nepoužitelné. Zdroj: http://www.ovi.cnr.it/en/Il-Corpus-Testuale.html
- **X16 — Corpus Corporum (Zürich)** (latina, různé): TEI/TXT ke stažení po jednotlivých textech, nekomerční užití (CC BY-SA, nekomerčně). Zda obsahuje Antidotarium / Circa instans / Macer, nebylo prohledáno. Zdroj: https://mlat.uzh.ch
- **X17 — Corpus of Middle English Prose and Verse (CMEPV)** (středoangličtina, různé): Cca 300 textů, hromadné stažení TEI-XML. Licence jednotlivých textů neověřena; výběr lékařsky relevantních textů nebyl proveden. Zdroj: http://quod.lib.umich.edu/c/cme/

## Co chybí

- Čeština: žádný volně stažitelný staročeský text se nepodařilo ověřit (Staročeská textová banka nemá ověřené hromadné stažení; Křišťan z Prachatic není online jako text; Diabible — export neověřen).
- Latinská párová kontrola (diplomatická + rozvinutá transkripce téhož rukopisu): žádná se nepodařila získat. Párové jsou jen německé texty ReF a (mimo období) anglický Casebook.
- Latinské lékařské texty 13.-15. století jako strojově čitelný text: k dispozici jen OCR tisků 15. století s neověřenou kvalitou (X9-X12), z nichž dva jsou bez ruční kontroly nepoužitelné.
- Italské lékařské texty: žádný ověřený stažitelný text (OVI stahování zakazuje; Egerton 2020 má jen rozvinutou vrstvu v OVI).
- Hranice vět: v žádném zařazeném díle nejsou věty explicitně značeny (chirila: interpunkce odstraněna; ReF: věty neznačeny; Gutenberg: moderní interpunkce edice, ne původní).

## Pokyny pro Karla (issue #3)

1. Stáhni si texty z odkazů v tomto manifestu (u ReF jsou místní soubory v `data-historicke/`, u chirila a Gutenberga pouze odkazy — do repozitáře je nekopíruj, licence to nedovoluje doložit).
2. Pro každé dílo vezmi vyvážený vzorek 3 000 tokenů od začátku použitelného textu; u ReF textů pracuj s očištěnými počty (dipl/anno) a ukonči vzorek na hranici řádku, ne uprostřed slova. U chirila souborů hranice vět/řádků neexistují — vzorek je prostý prefix 3 000 tokenů, uveď to jako omezení.
3. Použij dělení podle celých děl z tohoto manifestu (trénink: L1, G1, G2, G5, E1, I1, S1; test: L2, G3, G4, E2, I2, S2).
4. Metriku a práh úspěchu si předregistruj sám podle SABLONA-TESTU.md (oddělení přínosu pořadí od četností, blokové permutace, heterogenní bigramový model, anonymizované sekvenční profily).
5. Voynich (ZL3b/IT2a) použij až po validaci na známých jazycích; ZL3b a IT2a jsou dva přepisy týchž folií, ne nezávislá data.
6. Výsledky zapiš česky (metodika, kód, data nebo jejich přesné zdroje, pozitivní i negativní výsledky, omezení).
