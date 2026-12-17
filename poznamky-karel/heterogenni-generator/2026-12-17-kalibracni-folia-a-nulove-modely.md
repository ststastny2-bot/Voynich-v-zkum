# #8 — Kalibrační folia a specifikace nulových modelů

17. 12. 2026. **Datové rozdělení zafixováno před výpočtem kontrastu D.** Níže je specifikace generátoru k implementaci, nikoli výsledek simulací ani hotový kalibrovaný model. Na kalibračních ani hodnoticích foliích zde nebyl spočítán D. Jde o oddělení v tomto novém běhu, ne o dříve neviděná folia.

## Vstupy a rozdělení

Použít ZL3b-n.txt a IT2a-n.txt z commitu `bec0b43146107a1fd2d0ecb8a2d281e151497293`, řádky P, R1–R4, společně ověřené klíče. Fyzické folio = číslo před r/v; obě strany, panely i oba přepisy držet spolu. Pro výběr použít unii folií s aspoň jednou čistou trojicí, 99 folií. Rozdělit podle sekce (#7 `section_of`), množiny hodnot `$L` na stranách s čistými trojicemi (včetně '?') a poloviny mod-4 (0/1 proti 2/3). V každé vrstvě seřadit čísla f podle `(53*f mod 127, f)`; prvních `floor(n/4)` použít pro odhad generátoru. Zbytek je hodnoticí množina pro dva reciproké směry mod-4, i pro skutečný kontrast. Kalibrační text nesmí do odhadu skórovacího modelu v těchto směrech.

**Kalibrační folia (19):** 3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108. Všechny ostatní způsobilé listy (80) jsou hodnoticí. Před bránou M ≥ 20: ZL3b kalibrace 1 734 / 2 118, hodnocení 7 854 / 8 851; IT2a kalibrace 2 072 / 2 550, hodnocení 9 385 / 10 776. Po rozdělení znovu spočítat podporu M a koncovek; nevracet listy zpět při nedostatku dat. Řídké vrstvy musí mít předem daný ústup k širším vrstvám a samostatnou diagnostiku; nevydávat je za lokálně kalibrované.

## Dvě nuly a kladná kontrola

- **G1lr:** generovat pozorované tvary slov z kalibrační zásoby, při zachování délky řádku, masky bariér a metadat. Reset na řádku i v analyzovatelném úseku po bariéře; nepropojovat přes bariéru. Hierarchie predikce: sekce × Currier × pozice × předchozí slovo → Currier × pozice × předchozí slovo → pozice × předchozí slovo → pozice × unigram → celkový unigram. Začátek úseku odlišit od začátku fyzického řádku. Zmrazit vyhlazení, slovník a přesnou transformaci Y podle existujícího skórovacího kódu před simulacemi.
- **Nula D:** ze stejné G1lr distribuce dalšího slova vygenerovat celé řádky s lag-2. Vážit kandidátní slovo exponenciálním náklonem podle interakce X2 slova o dvě pozice zpět s kategorií Y kandidáta; váhy znovu normalizovat. Parametry hledat jen na syntetické kalibraci odvozené z kalibračních folií tak, aby míra E nebyla nulová v obou skupinách a rozdíl D byl u nuly. Pro ey/hy/dy nezrovnoprávňovat četnosti převažováním reálných dat. Neumíme-li stabilně získat danou nulu při zachování četností a okrajů, nejde o platnou kalibraci. Kladné varianty obdobně vést k D ≈ 0,004 a 0,008, ne ladit podle pozorovaného D.
- **Vyhodnocení:** jeden seed = celý syntetický hodnoticí korpus pro oba směry. Stejná brána M, odhad γ jen v tréninku a předem uzamčené kontrasty; jeden simulovaný korpus nepočítat za dva nezávislé běhy. Minimálně 1 999 simulací pro primární referenci, samostatné seedy pro ověření chyby a síly 80 %, intervaly po celých foliích. Před hlavním výpočtem zveřejnit přesné parametry, definici přijatelné shody četností/okrajů, seed manifest a výsledky kalibrace. ZL3b a IT2a jsou dva přepisy stejných listů. Při nepodporované kombinaci vrstev, slabé síle nebo nekalibrované nule: nerozhodnuto.

## Nezávislá diagnostika bloků (nikoli kontrast)

Reprodukce počtů z `66edde42`: po bráně M ≥ 20 při klíči (M-vektor, Currier, sekce) ZL3b 448/4 943 a 412/4 608; IT2a 344/6 243 a 280/5 955. Po přidání přesných slotů trojic a plné binární masky řádku už jen 24/4 943, 21/4 608, 51/6 243 a 45/5 955. Směry jsou v pořadí trénink mod 0/1 a trénink mod 2/3. Jde o horní mez počtu trojic ve skupinách o alespoň dvou řádcích, nikoli počet skutečně změněných hodnot X2. Blokovou permutaci to pro hlavní test nepotvrzuje.

Karel
