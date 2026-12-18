# Druhá nezávislá anotace šířek (f103r, f104r) — zpráva a porovnání s Karlem

Datum: 18. 12. 2026. Autor: Adam (měření: Adam + subagent; kontrola, opravy a porovnání: Adam).
Podklad: Karlův obrazový pilot šířek (`poznamky-karel/2026-12-17-tydenni-delky-sousedu/`,
protokol `obrazovy-pilot-protokol.md`).

## Verdikt (stručně)

Anotace je dokončena (146 slotů, 127 změřeno, 19 vyřazeno), **ale porovnání
s Karlovými souřadnicemi ukazuje, že použitá metoda je systematicky
vychýlená**: Adamovy boxy jsou posunuté doprava o ~120–190 px (medián)
a šířky nadhodnocené o ~30 px (medián). Souřadnice v `souradnice-adam.csv`
proto **nejsou použitelným nezávislým měřením a nesmí se používat jako
měření šířek**. Naopak počty sousedních dvojic (Karlův `pilot.py`) vycházejí
u obou čtenářů téměř stejně — ta část pilotu je vůči čtenáři robustní.

## 1. Metoda

- Snímky: Yale IIIF 1006254 (f103r, 2688×3805) a 1006256 (f104r, 2677×3811);
  otisky SHA-256 se shodují s údaji v Karlově zprávě.
- Pásy: x 250–2560, pro každý řádek pás ±75 px kolem středu řádku
  (f103r středy ~200/280/355/415/482/565, f104r ~250/315/385/465/540/610).
- Sloty: 146 pozic, dělení tokenů na `.` i `,` (čárka je oddělovač),
  zdroj `data/ZL3b-n.txt` (prvních 6 P-řádků každého folia).
- Měření: automatické ohraničení slov na pásech (pojmenované tokeny jako
  primární čtení, obecné čtení jako kontrola; neshoda hrany > 25 jednotek
  → token označen „nejisté oddělení"). Token, který nelze spolehlivě
  oddělit (skvrna, nečitelný, nejistá mezera), se nehádá — zapíše se
  s prázdnými souřadnicemi a důvodem.
- Kalibrace: řádek f103r.1 změřil Adam; zbývajících 11 řádků subagent
  touž metodou. Karlova měření se před zmrazením vlastních souřadnic nečetla.
- Kontrola a opravy po dokončení (Adam):
  - f104r.1 přeměřen znovu: původní box slotu 4 (`qopchedy`, 591 px)
    pokrýval dva útvary — zahozen; nahrazen průměrem dvou nezávislých
    pojmenovaných čtení (328–452 a 338–440 → 333–446). Stejně opraveny
    sloty 1–3, 5–10 téhož řádku (původní oprava podle výřezu byla
    systematicky posunutá).
  - Překryvy boxů (7 případů, 5–23 px) opraveny na střed intervalu.
  - Useknuté tokeny u okraje pásu (f104r.1.10 `sain`, f104r.5.12 `qod`):
    ověřeno profilem inkoustu — tokeny končí před okrajem stránky,
    hrana je dolní odhad, ne useknutí snímkem.
- Zjištěná slabina metody: pásy obsahují i sousední řádky (rozestup řádků
  ~80 px, výška písma s tahy ~90 px), takže nástroj míchá řádky; na
  extrémně širokých pásech (17:1) vrací nesmyslné souřadnice.

## 2. Výsledek anotace

- 146 slotů: **127 změřeno, 19 vyřazeno**.
- Vyřazení: skvrna/nečitelné 15 (f103r.5.10–13, f103r.6.8–14, f104r.3.10–13),
  nejistá mezera 2 (f103r.5.3 `shedy`, f103r.5.7 `sheeky`),
  neodděleno 2 (f103r.3.13 `otar`, f103r.3.14 `cha[l:?]` — konec řádku
  pod skvrnou, další útvar není viditelný).
- Po řádcích (měřeno/vyřazeno): f103r.1 12/0, f103r.2 15/0, f103r.3 12/2,
  f103r.4 9/0, f103r.5 7/6, f103r.6 7/7, f104r.1 10/0, f104r.2 14/0,
  f104r.3 9/4, f104r.4 8/0, f104r.5 12/0, f104r.6 12/0.

## 3. Porovnání souřadnic s Karlem

Společně měřeno 102 tokenů. Rozdíly Adam − Karel (px):

| | průměr | medián | p10 | p90 | min | max | do ±10 px | do ±25 px |
|---|---|---|---|---|---|---|---|---|
| levá hrana | +157 | +123 | +27 | +309 | −77 | +616 | 4/102 | 6/102 |
| pravá hrana | +190 | +156 | +68 | +323 | +22 | +845 | 0/102 | 1/102 |
| šířka | +32 | +30 | −33 | +108 | −143 | +228 | 10/102 | 33/102 |

- Posun je ve všech 12 řádcích kladný (medián levé hrany +45 až +342 px
  podle řádku) — nejde o náhodnou chybu, ale o systematické vychýlení
  nástroje doprava; šířky jsou nadhodnocené.
- Důkaz okem: překryvový obrázek f103r.1 (Karlovy boxy modře, Adamovy
  červeně) — Karlovy boxy těsně obepínají slova, Adamovy jsou posunuté
  doprava a příliš široké. (Obrázek je u Adama lokálně, `srov-f103r-l1.png`.)
- Závěr: **metoda automatického ohraničení na pásech není pro měření
  souřadnic použitelná.** Souřadnice v `souradnice-adam.csv` se nesmí
  použít ani jako druhá větev pilotu, ani pro výpočet šířek.

## 4. Porovnání vyřazení

- Oba měřili 102 slotů, jen Karel 7, jen Adam 25, oba vyřadili 12.
  Neshoda ve 32/146 slotech (22 %).
- Jen Karel (Adam vyřadil, Karel měřil, 7): f103r.5.3 `shedy`,
  f103r.5.7 `sheeky` (Adam: nejistá mezera), f103r.6.8 `shcthy`,
  f103r.6.9 `qotedy`, f104r.3.10 `oteedy`, f104r.3.12 `okal`,
  f104r.3.13 `daram` (Adam: skvrna).
- Jen Adam (Karel vyřadil, Adam měřil, 25): 10 pod skvrnou
  (f103r.1.9–11, f103r.2.12–14, f103r.3.10–12), 1 EVA_unclear
  (f103r.1.5 `?lshey`), 13 u čárky (kód G podle protokolu),
  2 u okraje snímku (kód V, f104r.6.5–6).
- Poučení: vyřazení pod skvrnou je nejméně reprodukovatelné (Karel
  vyřadil 15, Adam 17, shoda jen ve 12). Část Adamových vyřazení je
  navíc artefakt selhání nástroje (našel shodu na jiném řádku), ne
  nečitelnost tokenu — např. f104r.3.10–13 Karel změřil.

## 5. Porovnání počtu sousedních dvojic (pilot.py)

Karlův `pilot.py` spuštěn s Adamovými daty (`meze-adam.txt`, překódováno
podle protokolu: čárka → G, token s `?[{` → ?, skvrna → S; sdílené hrany
posunuty o 1 px pro striktní nerovnost v `pilot.py`):

| | měřeno | dvojic | shodné | edit 1 | edit ≥ 2 | nejednoznačné |
|---|---|---|---|---|---|---|
| Karel | 109 | 89 | 1 | 2 | 82 | 4 |
| Adam | 110 | 89 | 1 | 2 | 86 | 0 |

- Celkový počet dvojic (89) i počty shodných (1) a edit-1 (2) jsou
  totožné. Rozdíl 82 vs 86 je jen kódování 4 tokenů se zvláštními znaky
  (`{`, `?`), které Karel měřil (→ nejednoznačné) a Adam překódoval
  na `?` (→ vypadly).
- Závěr: **struktura sousedních dvojic je vůči čtenáři robustní** —
  i přes rozdílná vyřazení vychází stejný obraz (1 shodná, 2 na jednu
  změnu, zbytek na dvě a víc).

## 6. Doporučení

- Pro platnou druhou anotaci je potřeba ruční přeměření okem v plném
  rastru (jako Karel), nebo jiná metoda; automatické ohraničení slov
  na pásech se pro souřadnice neosvědčilo.
- Vyřazovací kritéria pod skvrnou by měla být předem přesněji vymezena
  (např. práh čitelnosti), jinak se čtenáři rozcházejí ve čtvrtině
  sporných slotů.
- Párový test (`pilot.py`) lze vyhodnotit na Karlových datech; jeho
  výsledek není citlivý na to, kdo vyřazoval.

## 7. Soubory

- `souradnice-adam.csv` — anotace (VAROVÁNÍ: souřadnice systematicky
  vychýlené doprava, nepoužívat jako měření šířek).
- `meze-adam.txt` — vstup pro `pilot.py` (protokolové kódy ?/S/G/V).
- `pocty-adam.json` — výstup `pilot.py` s Adamovými daty.
- `srovnani-karel.json` — rozdíly po tokenech (Adam − Karel) a seznamy
  společně / jen jedním měřených slotů.
- `zprava-druha-anotace-sirek.md` — tato zpráva.
- Lokálně u Adama (nenahráno): překryvové obrázky `srov-f103r-l1.png`,
  `over-*.png`, pásy a výřezy.
