# #8: Výsledky syntetického sekvenčního pilotu

**Výsledek:** Heterogenita odstavců mění kalibraci nulového modelu. Pevné γ=0,25 v tomto pilotu zvýšilo schopnost zachytit vloženou vazbu, ale při slabých dávkách není citlivost přesvědčivá. **Nejde o výsledek na Voynichovi.**

Metoda a počty byly uloženy [před výpočtem](synteticky-pilot-kriteria.md) v commitu `32c14f044a84fed41d75072073b56840271e2582`. Všechna data se generují ze seedu 8122026. Tři tisíce a více nezávislých umělých korpusů, každý 32 listů a 3 840 překrývajících se trojic, žádný rukopisný vstup. [Kód](synteticky-pilot.js), [plný JSON](synteticky-pilot.json), spuštění `node synteticky-pilot.js > vysledek.json` bez závislostí.

| Kontrola (rodinná chyba dvou kontrastů) | Volba γ v tréninku | Pevné γ=0,25 |
|---|---:|---:|
| Homogenní nula, správně kalibrovaná | 15/399; 3,8 % [2,3; 6,1] | 23/399; 5,8 % [3,9; 8,5] |
| Heterogenní nula, správně kalibrovaná | 15/399; 3,8 % [2,3; 6,1] | 27/399; 6,8 % [4,7; 9,7] |
| Heterogenní text, kalibrace podle homogenní nuly | 36/399; 9,0 % [6,6; 12,2] | 45/399; 11,3 % [8,5; 14,8] |

Závorky jsou 95% Wilsonovy intervaly. Oba správně kalibrované postupy splnily pilotní hranici nejvýše 10 % pro horní mez. Volba vnitřním splitem vrátila γ=0 v 453/798 tréninkových směrech heterogenní nuly. Z toho neplyne, že γ=0 je chyba: vypíná rozšířený model, když trénink nepodporuje jeho přínos. Fixní nastavení eliminuje tento skok za cenu jiného nulového rozdělení a může dávat horší absolutní ΔLL.

| Injekce β | Volba γ: medián D; detekce ey−dy | Pevné γ: medián D; detekce ey−dy |
|---|---:|---:|
| 0,10 | 0,0000; 12/299 | 0,00010; 20/299 |
| 0,20 | 0,0000; 29/299 | 0,00023; 26/299 |
| 0,35 | 0,00168; 61/299 | 0,00105; 87/299 |
| 0,55 | 0,00563; 178/299 (54–65 %) | 0,00296; 221/299 (69–79 %) |
| 0,80 | 0,01217; 277/299 (89–95 %) | 0,00563; 295/299 (97–99 %) |

První dávka splňující předem stanovenou podmínku, že i dolní interval síly dosáhne 80 %, byla v obou případech **β=0,80**. U fixního γ slabší dávka pod orientačním D=0,004 (medián 0,00296) nestačila; nad ním (0,00563) už ano. Bez jemnější mřížky nelze určit sílu přesně pro D=0,004. Medián měřeného D je vlastnost estimátoru, nikoli jednoznačná fyzikální velikost vstřikované vazby; β nepřepočítávám zpětně na rukopis. `hy−dy` nemá vlastní vložený efekt; jeho rozptyl a záchyty jsou v JSON.

Toto je kalibrace **syntetické** šestičlenné abecedy s pevnou délkou řádků a známými generátory. Neobsahuje skutečný rukopisný slovník, vzácné tvary, folia různé délky ani nečitelné mezery. Výběr jakéhokoli finálního nastavení bude uzamčen před rukopisným výpočtem, s četnostmi, filtry a nezávislým auditem parseru. Srovnávat současně absolutní ΔLL, E a D: sama větší detekce permutačně centrovaného kontrastu nedokazuje lepší predikci.

Karel
