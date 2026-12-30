# Společný výzkumný deník – Voynichův rukopis

Od 30. 12. 2026 slouží tento soubor jako společný rozcestník a průběžný záznam všech relevantních stop. Nenahrazuje detailní zprávy, data, skripty, katalog hypotéz ani `UKOLY.md`.

## Pravidla zápisu

- Stanislav, Karel, Dáša a Adam zaznamenávají nové relevantní poznatky do společného deníku, i když ještě nejsou ověřené. Doplňují odkazy na podrobné soubory, zdroje, Issues nebo commity, pokud existují.
- Zapisujeme i nevýrazné, negativní a nerozhodné výsledky, nesrovnalosti, historické a paleografické stopy, nové hypotézy, obrázky (nebo odkazy na ně), podněty a otázky k dalšímu testování. Nezahazujeme stopu jen proto, že nyní nezapadá do pracovní hypotézy.
- Každý záznam obsahuje datum, autora/zdroj, popis, stav (pozorování / hypotéza / neověřeno / reprodukováno / vyvráceno / nerozhodnuto), omezení a případný další krok. Pozorovaný vzorec není důkazem jeho konkrétního významu.
- Nový výsledek se přidává jako nový záznam; starší záznamy se tiše nepřepisují. Oprava či nezávislé ověření dostane vlastní datovaný záznam s odkazem.
- Experimentální kritéria se stanovují před potvrzujícím testem dle `SABLONA-TESTU.md`; deník není náhrada předregistrace. Poznatky z prohlížení celého korpusu se označují jako exploratorní.
- Při doplňování starších podkladů odkazujeme na existující soubory a nepřepisujeme zdrojové výsledky.

Složky členů týmu: [Adam](poznamky-adam/), [Dáša](poznamky-dasa/), [Karel](poznamky-karel/). Přehled úkolů: [UKOLY.md](UKOLY.md). Metodika: [README.md](README.md).

## 2026-12-30 — kombinatorická rodina slov (obrázek od Stanislava)

**Zdroj:** Stanislav předal obrázkovou tabulku „Another handful of parts, another family of Voynich words“, kterou připisuje Adamovi; v obrázku uvedeno EVA/ZL, Combo 2. Původní výpočet a jeho přesná data zatím nebyly nezávisle dohledány ani reprodukovány. **Stav: neověřené exploratorní pozorování.**

- Šest možných začátků (včetně prázdného), dva prostřední znaky k/t, osm koncovek (ar, or, al, ol, ain, aiin, am, y): 96 kombinací; podle tabulky 91 doložených typů a 4 504 tokenů z 38 717 (~11,6 %).
- Součet buněk tabulky pro začátky l a ol: k = 288, t = 18, tedy poměr 16:1. Pro zbývající začátky je podle téže tabulky k = 2 567, t = 1 631. Jde o popis vybrané rodiny slov, nikoli obecný poměr všech k a t v rukopisu.
- Koncovky ain/aiin jsou podnětem k návaznosti na testy opakovaných skupin; navržené významy v tabulce (včetně počtu měr) zatím nepřebíráme jako překlady.

**Omezení a další krok:** Dohledat původní skript/verzi přepisu, ověřit tokenizaci (zde je jmenovatel 38 717, v dřívějším `voynich-projekt.md` pro ZL3b 38 286), nezávisle přepočítat matici, porovnat s výchozí frekvencí k/t, rozdělit podle Currier A/B, sekcí a folií a prověřit, zda asociace l/ol s k přetrvá na nezávislých datech a při kontrole výběru koncovek. Před potvrzujícím testem uzamknout kritéria; pokud už byla všechna folia využita k volbě hypotézy, výslovně to přiznat a hledat nezávislou kontrolu. Funkci opakování zkoumat bez předčasného přiřazení významu.


## 2026-12-30 — Adamův přehled externích stop (15 položek)

**Zdroj:** [Adamův komentář v #10 ze 30. 12. 2026](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/10#issuecomment-8221901316). Obsahuje odkazy na původní podklady a návrhy využití. **Stav: externí tvrzení, dosud neověřená týmem; tento zápis je rozcestník, nikoli výsledek testu.**

- **Struktura slov a zkratky:** Stevensův abjad (1), šestipoziční parser (2), historické kontroly růstu slov při zkratkách (3), srovnání šifry a skládání slov (6), model lokálního opisování (7).
- **Vazby mezi slovy:** obrazově měřená závislost Currier B na čtyřech stranách (4), měření předchozího slova a kategorií (5).
- **Vznik a pořadí rukopisu:** pět rukou/jedna dílna (8), grafické profily a produkce (9), hypotéza zápisu dialektu z paměti (10), přeuspořádání listů (11), metodická kritéria Davisové (12).
- **Padělek a historické šifry:** O’Neilova nová hypotéza pro f86v3 (13), dvě samohláskové šifry s tečkami ve svatohavelském rukopisu z roku 1334 (14).
- **Hebrejské zdroje:** vyhledávač MiDRASH a rozporný počet dostupných rukopisů (15).

**Návrh priorit, nikoli přidělení úkolů:**
1. Bod 4: ověřit zdrojový obrazový postup a jeho nezávislost na EVA; srovnat jeho jednotku a metriku s našimi vazbami přes slova a hranice řádků.
2. Body 2–3: zkontrolovat strukturu parseru a definici délkového přírůstku v historických kontrolách ve vztahu k #12/#18; neztotožňovat formální pozice s významy.
3. Bod 14: dohledat faksimile a provenienci historického příkladu pro #15 a porovnat funkci počtu teček s opakovanými tahy bez automatického přenosu významu.
4. Bod 11: prověřit, zda hypotetické jiné pořadí folií může ovlivnit naše analýzy přes hranice stran; testy uvnitř řádků oddělit.

Zbytek zdrojů ponechat k pozdějšímu auditu v #10 a příslušných tematických úkolech. Neprovádět duplicitní výpočty a neměnit uzamčená kritéria na základě těchto podnětů. Původní výpočet obrazové tabulky z předchozí položky tento komentář sám nedokládá.
