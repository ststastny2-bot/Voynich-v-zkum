# Sousední délky ve Voynichově rukopisu — 17. 12. 2026

**Výsledek:** V Currier B jsou sousedé uvnitř řádku délkou podobněji orientovaní, než čeká kontrola na stejných pozicích z jiných řádků téže strany: krátké mají relativně častěji krátkého souseda a dlouhé dlouhého (kladná kovariance po úpravě o četnost). Tento test tedy nepodporuje místní střídání krátký–dlouhý. V Currier A rozdíl neprůkazný. Rozdíl hodnot A a B nebyl přímo testován.

[Předem uložený protokol](https://github.com/ststastny2-bot/Voynich-v-zkum/blob/efc0d7bc2892ad1a5374b773d527f61f1ee750e3/poznamky-karel/2026-12-17-tydenni-delky-sousedu/protokol.md). Kód `test.mjs`, úplné výsledky `vysledky.json`. Spuštění: `node test.mjs data/ZL3b-n.txt data/IT2a-n.txt`. [Oba vstupy](https://github.com/ststastny2-bot/Voynich-v-zkum/tree/bec0b43146107a1fd2d0ecb8a2d281e151497293/data) jsou veřejné transliterace; ZL3b z 13. 5. 2025, IT2a z 2. 2. 2023 s úpravou 25. 6. 2025 ([popis přepisů](https://www.voynich.nu/transcr.html)). Primární R1–R4, oddělené podle $L, pouze P s identifikovaným foliovým číslem a A/B. Četnosti a očekávaná délka ve frekvenčním binu se počítají bez právě hodnoceného fyzického folia; bin bez opory použije průměr skupiny. Délka jsou znaky EVA (nikoli fyzická šířka nebo počet originálních grafémů). Do testu jde jen dvojice na vnitřních pozicích bez bariéry. Kontrola zachovává stranu/panel, délku řádku ve slotech, kategorii řádku vůči odstavci a obě pozice. Blokové intervaly po fyzických foliích (4 999 převzorkování, seed 172026).

| Varianta | Currier | Skutečné dvojice / fyzická folia | Rozdíl v jednotkách délky² | 97,5% interval |
|---|---|---:|---:|---:|
| ZL3b přísně | A | 3 062 / 54 | +0,030 | −0,065 až +0,115 |
| ZL3b přísně | B | 11 768 / 40 | +0,223 | +0,147 až +0,298 |
| ZL3b čárka jako mezera | A | 3 908 / 54 | +0,046 | −0,095 až +0,147 |
| ZL3b čárka jako mezera | B | 13 374 / 40 | +0,267 | +0,184 až +0,340 |
| IT2a společná číselná folia | A | 4 051 / 54 | +0,038 | −0,042 až +0,106 |
| IT2a společná číselná folia | B | 13 659 / 40 | +0,226 | +0,168 až +0,287 |

Pro A bylo 7 636 a pro B 53 204 kontrolních křížových spojení; nejde o další nezávislá data. Primární skutečný versus kontrolní součin je v A 0,232 vs. 0,202, v B 0,479 vs. 0,256. Shoda směru v IT2a je citlivost na přepis, nikoliv nezávislá replikace. Párování nevyrovnává tematické ani formulové rozdíly uvnitř strany, přesnou délku v milimetrech, možnost slučování znaků ani mechanické opakování. Bootstrap zachycuje variabilitu folií při jednou vypočtené úpravě o četnost; neodráží nejistotu samotné transkripce. Yale snímky nebyly v tomto běhu přeměřeny. Bez kontroly obrazové šířky a lokální podobnosti nelze usuzovat na prostorové pravidlo, jazyk ani počet písařů.

**Další krok:** předem zvolit několik listů v Currier B, nezávisle změřit šířku útvarů na originálních snímcích a oddělit páry s opakováním či téměř shodným tvarem. Pokud kladná vazba zůstane i pro fyzickou šířku mimo podobné tvary, prosté opisování nebude postačovat jako jediné vysvětlení této konkrétní vazby.
