# Kontrola vybraných Adamových stop — 30. 12. 2026

**Zadání:** Stanislav. **Provedení:** Dáša se dvěma nezávislými kontrolami (jedna historická, jedna metodická/formální). Výsledky níže nejsou novým potvrzujícím testem #12/#18. **Všech 80 hodnoticích folií zůstalo mimo výpočet.**

## 1. Vazba l/ol na k/t — skutečný výpočet
- [Kritéria zapsaná před výpočtem](kt-prefix-kriteria-2026-12-30.md), commit `6591f07cb956f408636d6b5fa140a79b3de7217c`.
- [Reprodukční skript](kt_prefix_calib.py), [úplný JSON](kt-prefix-calib-2026-12-30.json) včetně 96 buněk, četností, všech strat a folií. Spustit `python3 poznamky-dasa/kt_prefix_calib.py`. SHA-256 obou vstupů a whitelistu kontrolováno; počet řádků a tokenů přesně reprodukoval kalibrační katalog v2. Žádné popisky ani 3 rozšiřující folia.
- Pouze 19 zmrazených kalibračních folií, P/P0/Pt a jisté celé EVA tokeny; rodina 6 × 2 × 8 z obrázku, ne další slova.

| Přepis | Všechny jisté tokeny | Typy rodiny z 96 | Tokeny rodiny | l/ol k | l/ol t | ostatní k | ostatní t | Hrubý OR | MH OR (folio × koncovka) | Informativní folia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZL3b | 5412 | 72 | 649 | 28 | 2 | 385 | 234 | 8,51 | 6,84 | 5 |
| IT2a | 6292 | 75 | 723 | 31 | 4 | 412 | 276 | 5,19 | 4,28 | 6 |

Poměr šancí srovnává k/t po l/ol s k/t po ostatních čtyřech začátcích; není to prostý poměr k:t. Stratifikace snižuje, ale neodstraňuje asociaci. Informativních strat 16 a 19; l/ol s t pouze 2 a 4 tokeny. **Verdikt dle předem uzamčených kritérií: NEROZHODNUTO**, protože minimum pěti takových výskytů v každém přepisu nebylo splněno. Směr je shodný, ale malý počet a předchozí znalost celokorpusové tabulky nedovolují potvrzení. Původní tabulka 91/96 a 4504/38717 se nereprodukovala na celém korpusu; nejde o stejný vzorek ani nutně tentýž parser. Nejde o důkaz významu znaků.

## 2. Šestipoziční parser, Adamův bod 2 — formální kontrola bez rukopisu

Zdroj: [Erik Catalan, v2.1.1, zdrojový kód](https://github.com/Seiten09/voynich-cfg-parser/blob/v2.1.1/Voynich/voynich_cfg_parser.py), blob `51639a9d78e2a0983fa72a860a1dc5b81d9ddb08`. Kontrolován konkrétní kód, nikoli novější v4.x. [Skript mechanické kontroly](formalni-kontroly-2026-12-30.py).

Úplná kartézská enumerace terminálů šesti pozic, pět volitelných a povinné jádro, vyloučeny samotné delimitery s/o/y podle v2.1.1. Výsledek nezávisle zopakován: 155 231 povolených slotových sestav, 143 611 různých řetězců, z nich 131 993 s právě jedním rozkladem, 11 616 se dvěma a 2 se třemi. Celkem 11 618 (8,09 %) řetězců připouští více rozkladů.
Např. `aiin` = celé jádro aiin **nebo** jádro a + tally ii + suffix n; stejně `ain` s i. Prioritní regex vybere jediný výstup, ale gramatika jako taková není jednoznačná. Toto není odhad 8,09 % ve skutečném rukopisu. Není to důkaz ani vyvrácení významu i/ii/iii.
Kód režimu Currier v2.1.1 ve skutečnosti rozhoduje výhradně podle podílu koncovky -dy (<12 % A, >18 % B; mezi tím MIXED); qo se měří a vypisuje, ale klasifikaci neurčuje. Vyhnout se vestavěným příkladům folií a původnímu benchmarku v našich uzamčených datech. **Verdikt:** jednoznačnost jako vlastnost gramatiky vyvrácena; jednotlivý deterministický výstup regexu tím není zpochybněn. Význam slotů NEROZHODNUTO.

## 3. Historická tečková šifra, Adamův bod 14 — kontrola katalogu a přehrání
- Primární katalog [Otto von Heinemann, HAB, Cod. Guelf. 17.5 Aug. 4°, č. 3095, s. 205–206 (1900)](https://diglib.hab.de/?catalog=Heinemann&db=mss&hi=Otto+von+Heinemann&id=17-5-aug-4f&list=ms) eviduje na f.91v pozdější šifrované průpovídky a letopočet 1334. Původní kodex je starší (10.–11. stol.). Přesný vztah datovaného zápisu a šifrovaných řádků není paleograficky potvrzen.
- [Cyphersolver, moderní čtení a transkripce](https://cyphersolver.com/stgall1334.html) popisuje dva zápisy téhož latinského přísloví na témže foliu. Autoři explicitně přiznávají neověřenou ruku, nejisté znaky a AI čtení. [HAB Cod. Guelf. 794 Novi, f. 104v](https://diglib.hab.de/?catalog=Butzmann&db=mss&id=794-novi&list=ms) nezávisle dokládá stejné přísloví v čitelné podobě (Walther, Proverbia 19969). Obecné dobové šifrování samohlásek počtem teček je doloženo i v [J. von zur Gathen, Cryptography, 2008, s. 31–32](https://cosec.bit.uni-bonn.de/fileadmin/user_upload/teaching/08ss/08ss-classical-crypto/notes.pdf#page=35).
- Mechanicky přehráno podle zveřejněných dvou transkripcí: kód a/e/i/o/u -> b/f/k/p/x a 1/2/3/4/5 teček přesně generuje 7+7 šifrovaných slov. U písmenné varianty je zpětné čtení b nejednoznačné, protože zastupuje samohlásku a i souhlásku b. U teček vyzkoušeno všech 120 bijekcí, pouze 1 dává všech 7 slov **známé věty**; další nejlepší 4/7. Jde o kontrolu známého plaintextu, nikoli replikaci slovníkového skóre autora či nezávislé čtení skenu. Skript viz bod 2.
- Význam pro nás: počet stejných grafických prvků může kódovat různé kategorie (zde samohlásky), nikoli stupně jedné veličiny. Při našem testu i/ii/iii, e/ee/eee zvážit konkurenční hypotézu diskrétních kategorií, bez převodu konkrétních znaků na samohlásky. Neimplikuje shodu rukopisu s touto šifrou.
**Verdikt:** historická existence šifrových zápisů potvrzena katalogem; mechanická konzistence zveřejněného čtení reprodukována. Paleografická kontrola datace a přesného přepisu neprovedena.

## 4. Obrazová vazba mezi slovy, Adamův bod 4 — audit zdroje, nikoli replikace
[Externí issue č.82](https://github.com/alxbouchard/voynich-research/issues/82) je triážní poznámka shrnující tři příspěvky na X, nikoli dostupný protokol měření. Udávaný výsledek +0,083 bitu/mezeru na 1514 párech, čtyři Currier B strany, testy posunu a hranic řádků. Nejsou přesně uvedeny všechny 4 strany, pravidla segmentace/tříd hran, typ metriky a null; notebook ani `locked_protocol.json` nejsou veřejně k dispozici. Hodnota -0,023 bitu napříč hranicí nemůže být surová nezáporná vzájemná informace; definici je třeba získat, nesmí se porovnávat s našimi metrikami. Skeny nebyly při triáži otevřeny.
**Verdikt:** NEROZHODNUTO; nezávislá replikace nyní neproveditelná, nikoli vyvrácení. Návrh dalšího testu výhradně na kalibračních foliích (po předregistraci): jednotlivě -n → l/q (nižší OR), -r/-s → o, -y → q (vyšší OR) na jistých sousedech, řídit folio, pozici, délku, porovnat lag-2 a skutečně změněný směr, nikoli prohodit proměnné symetrické MI. Jiná metoda než obrazový test, nelze ji vydávat za totožnou replikaci. Později historické/generátorové kontroly.

## Závěr
Čtyři stopy posouzeny, tři skutečné mechanické či korpusové výpočty a jeden zdrojový audit. Žádný nový význam Voynichových znaků nepotvrzen. Významová hypotéza stupňování dostává zajímavou alternativu, rok 1334 sám o sobě neurčuje původ Voynichova rukopisu. Výsledky příznivé i nepříznivé ponechat v deníku.
