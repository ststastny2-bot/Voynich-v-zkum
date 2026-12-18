# Dodatek A.1 ke kritériím testu hypotézy padělku — Karlova kontrola dodatku A (18. 12. 2026)

- Datum: 18. 12. 2026, před jakýmkoli výpočtem.
- Stav: NÁVRH — k připomínkám týmu a ke schválení Standou; výpočet neběží.
- Podnět: Karel, komentář 7831864137 v issue #16 (18. 12. 2026):
  před schválením dodatku A navrhl dvě opravy — (1) bootstrap není
  nulový test sám o sobě, (2) G1lr bez úniku dat. Obě se tímto
  dodatkem zapracovávají do kritérií.
- Původní protokol (`test-hypoteza-padelku-kriteria.md`, 17. 12. 2026)
  i Dodatek A (18. 12. 2026) se zachovávají beze změny; tento dodatek
  je jen opravuje a upřesňuje v bodech A.1–A.3 níže. V případě rozporu
  platí tento dodatek.

## A.1 Bootstrap se používá jen jako interval nejistoty, ne jako nulový test

**Nález Karlovy kontroly (bod 1):** Interval z nepřecentrovaných
přepočtů D popisuje nejistotu kolem pozorovaného D, ne rozdělení pod
nulou. Bootstrap po foliích vypovídá o těchto konkrétních korpusech,
ne o nových rukopisech. Při šesti historických kontrolách nelze
odvozovat „80% sílu" z opakovaných folií.

**Oprava (platí místo příslušné části A1 dodatku A):**

- Bootstrap po foliích uvnitř kontrol se **nadále počítá, ale jen
  jako interval nejistoty pozorovaného D**: hlásí se jeho 99%
  interval a výslovně se uvádí, že jde o nejistotu kolem
  pozorovaného D, ne o rozdělení pod nulou.
- **Interval znaménka:** pro směr verdiktu se testuje, zda
  bootstrapový interval **zahrnuje 0**; zahrnuje-li 0, směr není
  prokázán a verdikt je NEROZHODNUTO.
- **Rozhodovací práh se kalibruje zvlášť na předem určené nule:**
  práh pro D se stanoví kalibrací na syntetických známých
  případech (A1, předběžná kontrola dosažitelnosti), nikoli
  z bootstrapového rozdělení. Kalibrační nula je předem zapsaná
  v dodatku A.1 před spuštěním kalibrace a nemění se podle
  výsledku.
- **Hlášení po jednotlivých rukopisech:** u šesti historických
  kontrol se výsledky uvádějí **po jednotlivých vynechaných
  rukopisech** (leave-one-manuscript-out) a jako **počet správných
  verdiktů z šesti**, ne jako síla odvozená z opakovaných folií.
  Věta o „aspoň 80 % případů" z A1 se ruší a nahrazuje se
  požadavkem: kalibrační známé případy musí dosáhnout správných
  verdiktů ve všech šesti vynechaných rukopisech z šesti
  (leave-one-out), jinak je test prohlášen za nedostatečně citlivý
  a verdikt je NEROZHODNUTO z konstrukce — Voynich se v takovém
  případě vůbec nepočítá, dokud se postup neopraví novým dodatkem.
- Nic z výše uvedeného se nemění po výpočtu na Voynichovi.

## A.2 G1lr bez úniku dat: přesný kód a manifest se zamknou před spuštěním

**Nález Karlovy kontroly (bod 2):** Specifikace G1lr z #8 lze použít
jako výchozí bod, ale zatím není kalibrovaná pro #16. Před spuštěním
je nutné zamknout přesný kód a manifest a vyloučit únik dat mezi
tréninkem, kalibrací a testovaným rukopisem.

**Oprava (platí pro A4 dodatku A, „Generované kontroly"):**

- **Manifest G1lr se zamkne před jakýmkoli výpočtem** a zveřejní
  v repozitáři spolu s hashem: přesný kód generátoru, seed, seznam
  tréninkových folií a jejich oddílů, a pro každé folio obě strany,
  panely i oba přepisy v témže oddílu.
- **Rukopis a jeho vrstvy drží pohromadě:** historický rukopis,
  jeho diplomatická i rozepsaná vrstva patří do téhož oddílu
  (trénink / kalibrace / test) a nikdy se nerozdělují mezi oddíly.
- **Při kalibraci nesmí být zkoušený historický rukopis ani jeho
  druhá vrstva součástí srovnávací skupiny či ladění.** Kalibrace
  probíhá jen na rukopisech, které nejsou předmětem kalibračního
  testu; zkoušený rukopis se do srovnávací skupiny nevrací.
- **Z odložených folií smí generátor převzít jen předem určené
  rozložení** (např. délku řádků a masku mezer), **ne slovník,
  frekvence ani přechody.** Co přesně smí převzít, je zapsáno
  v manifestu před spuštěním.
- **Řádkové promíchání používající slova odložených folií je
  podmíněná kontrola téže předlohy, ne další nezávislý korpus.**
  Hlásí se jako taková a nikdy se nepočítá mezi nezávislé kontroly.
- Specifikace G1lr z #8 je výchozí bod; kalibrace pro #16 se provede
  podle tohoto dodatku a její výsledek (včetně případného selhání)
  se zveřejní před výpočtem na Voynichovi.

## A.3 Provenience: tři raně novověké stopy se drží odděleně

**Nález Karlovy kontroly:** Přípis Hořčického na f. 1r, Barešův popis
z roku 1639 a Marciho průvodní list jsou tři oddělené raně novověké
stopy, s nimiž se musí vypořádat hypotéza o novodobé výrobě celého
svazku. Záznam o Widemannově prodeji knih rukopis neidentifikuje
a vyprávění o Rudolfově koupi není účetní záznam.

**Oprava (platí pro § 1 a § 8, varianta (a)):**

- Hořčického přípis na f. 1r, Barešův popis z roku 1639 a Marciho
  průvodní list se v kritériích i ve zprávě vedou jako **tři
  oddělené doklady**, nikoli jako jeden souhrnný „důkaz provenience".
  Ke každému se uvádí přesný zdroj a co přesně dokládá.
- Záznam o Widemannově prodeji knih se **nepoužívá jako doklad
  identifikace** Voynichova rukopisu; vyprávění o Rudolfově koupi
  se **nepoužívá jako účetní záznam**. Oba se ve zprávě uvádějí
  jen s tímto výslovným omezením.
- Podrobnosti s citacemi jsou v
  `poznamky-karel/2026-12-14-chronologie-voynichova-rukopisu.md`.

## Stav a další kroky

- Dodatek A.1 zapsán 18. 12. 2026; výpočet neběží.
- Další kroky v pořadí: (1) připomínky týmu k tomuto dodatku
  (zejména Karlova kontrola manifestu G1lr a kalibrace; Dáša:
  seznam anachronismů P5 a materiálová větev); (2) schválení
  dodatků A a A.1 Standou; (3) zveřejnění zamčeného manifestu
  G1lr s hashem a zmrazeného seznamu P5; (4) kalibrace na
  předem určené nule a předběžná kontrola dosažitelnosti prahů
  (A.1); (5) teprve pak výpočet větve A podle kritérií ve znění
  dodatků A a A.1. Větev B (fyzická data) je samostatná a na
  výpočtu větve A nezávislá.
