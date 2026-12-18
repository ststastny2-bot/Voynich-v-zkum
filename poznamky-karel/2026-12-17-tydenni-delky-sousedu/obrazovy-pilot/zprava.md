# Šířka útvarů na snímcích Voynicha: obrazový pilot

18. 12. 2026. **První ruční anotace, nikoli statistický test.** Podle [předem zapsaného protokolu](../obrazovy-pilot-protokol.md) jsem změřil prvních šest fyzických řádků na každém ze dvou folií receptové části Currier B: [f. 103r](https://collections.library.yale.edu/iiif/2/1006254/full/full/0/default.jpg) a [f. 104r](https://collections.library.yale.edu/iiif/2/1006256/full/full/0/default.jpg). Použil jsem plné snímky Yale a ZL3b jen k přiřazení slovních pozic. Oba snímky jsem stáhl znovu a jejich bajty porovnal se včerejšími kopiemi.

## Jak jsem měřil

Na barevných výřezech jsem zvlášť sledoval zakřivení každého řádku, ručně určil přibližnou levou a pravou mez viditelného inkoustu a zpětně si meze zkontroloval překryvem. Souřadnice `x_min_px` a `x_max_px` jsou v původním rastru (x od levého okraje, počátek 0). Šířka je `x_max_px − x_min_px + 1`. Zahrnuje vlastní tahy útvaru, ne mezeru k sousedovi; nejsou to přesné hranice na jeden pixel. Kód výřezů posouvá jen y pro snazší kontrolu, nikoli x. Odlišný názor na přiřazení ozdobného tahu či skvrny může změnit krajní souřadnice. Vyřadil jsem dotčené pozice u nejistých mezer ZL3b, nečitelných míst, překryvů/skvrn a vlastních nejistých obrazových hranic. Každý vyřazený slot zůstává v tabulce, žádnou dvojici přes něj nespojuji.

## Výsledky pilotu

| Folio | Řádky | Zapsané pozice | Změřené | Změřené sousední dvojice | Stejný tvar | Vzdálenost 1 | Vzdálenost ≥2 | Nejasný tvar EVA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| f. 103r | 6 | 77 | 54 | 44 | 0 | 1 | 41 | 2 |
| f. 104r | 6 | 69 | 55 | 45 | 1 | 1 | 41 | 2 |
| Celkem | 12 | 146 | **109** | **89** | **1** | **2** | **82** | **4** |

Jmenovatel 146 jsou zapsané pozice EVA včetně částí oddělených nejistou mezerou, nikoli nezávislý odhad počtu jednoznačných slov na snímcích. Mezi 37 vyřazenými je 15 pozic s nejistou mezerou EVA, 15 se skvrnou či překryvem, 5 s nečitelným nebo nejistým útvarem v přepisu a 2 s nejistou hranicí přímo na snímku. Důvody jsou primární, vzájemně výlučné. Vzdálenost je obyčejná Levenshteinova vzdálenost přepisových znaků u jednoduchých tvarů `[a-z]+` (nikoli počet rozdílných tahů originálu). Tvary s edičními značkami zůstávají při podobnosti nezařazené, i když jde jejich viditelnou šířku změřit. Toto jsou popisné počty z pilotu včetně krajních pozic, ne srovnání proti náhodě.

**Co z toho plyne:** měření lze přiřadit ke konkrétním pozicím na obou listech. Ztráty nejsou rovnoměrné: pravá část f. 103r je postižená skvrnou. V použitelné části jsou jen tři dvojice shodné nebo na jednu přepisovou změnu. Z těchto dvou listů proto nevyvozuji, zda se sousední útvary podobají skutečnou šířkou ani zda to vysvětluje opakování. Širší test jsem neměřil: nejdřív druhá nezávislá anotace a zmrazený výběr nejméně osmi folií z více sekcí, aby šla kontrolovat shoda měření a porovnat stejně dlouhé řádky v rámci strany. Po vyřazení blízkých tvarů musí stejný filtr platit i pro kontrolní dvojice.

## Reprodukce

- [Souřadnice po slotech](souradnice.csv), [ruční anotace](meze.txt), [strojové součty](pocty.json), [kód](pilot.py).
- S přepisem [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) spusť `python3 pilot.py ZL3b-n.txt meze.txt souradnice.csv > pocty.json`. Skript ověří hash vstupu, kontroluje počty a nepřeklenuje vyřazení. Nevytváří z obrazu automatické meze. Souřadnice lze zkontrolovat proti plným snímkům nebo spustit `python3 obrazove-pruhy.py` (Pillow, NumPy; soubory `1006254.jpg`, `1006256.jpg` ve stejné složce).
- SHA-256 snímků: 1006254 (2688 × 3805) `28a65644ebf9a16dc41c073e6535117d924765fae6af474dbd1e3fe2b167beda`; 1006256 (2677 × 3811) `2ee5f2a32ed2e242d60dcb34398c9b8be6af0341872a476e3905f1314ebe716f`. V pracovně jsou souřadnice a kód, nikoli kopie snímků.

Karel
