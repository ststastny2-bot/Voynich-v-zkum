# Třetí nezávislé čtení — f104r.2 a f104r.6

Čisté výřezy dvou sporných řádků folia 104r Voynichova rukopisu pro třetí,
nezávislé čtení hranic tokenů. Připraveno 20. 12. 2026.

## K čemu to je

Adam a Karel se 18. 12. 2026 při měření šířek tokenů na těchto dvou řádcích
neshodli:

- **f104r.6** — zda je na řádku slovo „cheeo" a zda je Karlovo číslování
  posunuté o jeden token; otevřené zůstává i to, zda je ve skvrně na konci
  řádku čitelné slovo (snad „chedam").
- **f104r.2** — systematická neshoda hranic (medián −84/−92 px) a otázka,
  zda je inkoustový shluk v široké mezeře před slovem „teedaram" token,
  nebo jen vzestupné tahy z řádku 3 a skvrna.

Tyto výřezy slouží k tomu, aby třetí čtenář (Dáša) určil hranice tokenů na
obou řádcích — a slovo ve skvrně na konci f104r.6 — jen podle obrazu, bez
ovlivnění předchozími čteními.

## Co výřezy obsahují — a co ne

- **Neobsahují žádné boxy, šipky ani popisky tokenů.** Neobsahují ani žádné
  čtení (žádné přepisy slov, žádné hranice Adama ani Karla).
- Obsahují jen **mřížku**: svislé červené čáry po 100 px s popisky
  x-ových souřadnic a jednu vodorovnou modrou čáru účaří (přibližně:
  f104r.2 y ≈ 100, f104r.6 y ≈ 90 v souřadnicích pásu).
- Souřadnice x jsou v **souřadnicích linkového pásu** (0–2310), tedy ve
  stejném systému, v jakém jsou uložena měření Adama i Karla
  (`souradnice-adam2-f104r.csv` aj.). Souřadnice x na celém foliu je
  o 250 větší (pás začíná na x = 250 folia).

## Zdroj snímku

Linkové pásy `f104r-l2.png` a `f104r-l6.png` (2310 × 150 px) z
`~/workspace/voynich/anotace-sirek/pasy/` (meta.json: f104r.2 je výřez
folia y 240–390, f104r.6 je výřez folia y 535–685; x 250–2560).
Pásy jsou výřezy snímku folia 104r z Yale (IIIF,
`https://collections.library.yale.edu/iiif/2/1006256/full/full/0/default.jpg`).
Pás pro řádek 6 pokrývá celou šířku řádku včetně skvrny na konci
(skvrna je na x ≈ 2030–2310 v souřadnicích pásu).

## Jak jsou výřezy řezané

- **Detailní výřezy** jsou úzkopásmové kolem těla řádku (f104r.2: y 45–125,
  f104r.6: y 32–112 v souřadnicích pásu; tělo řádku ±40 px), široké
  cca 850 px, překrývají se o 300 px (poslední dvojice o 490 px), takže
  žádný token není rozříznutý jen na hraně bez kontextu — každý token
  je v některém výřezu celý. V pásmu je jen cílový řádek; z řádků
  nad/pod ním jsou vidět nanejvýš konce tahů na okrajích, ne celá slova.
- **Přehled** je celý pás 2310 × 150 px s mřížkou, pro orientaci čtenáře
  (kde v řádku který výřez je a co je nad/pod cílovým řádkem).

## Seznam souborů

| Soubor | Rozměr | Obsah (x v souřadnicích pásu) |
|---|---|---|
| `f104r-l2-prehled.png` | 2310 × 150 | celý řádek 2 s mřížkou |
| `f104r-l2-vyrez-1.png` | 850 × 80 | x 0–850, y 45–125 |
| `f104r-l2-vyrez-2.png` | 850 × 80 | x 550–1400, y 45–125 |
| `f104r-l2-vyrez-3.png` | 850 × 80 | x 1100–1950, y 45–125 |
| `f104r-l2-vyrez-4.png` | 850 × 80 | x 1460–2310, y 45–125 — široká mezera se shlukem a následující slovo |
| `f104r-l6-prehled.png` | 2310 × 150 | celý řádek 6 s mřížkou |
| `f104r-l6-vyrez-1.png` | 850 × 80 | x 0–850, y 32–112 |
| `f104r-l6-vyrez-2.png` | 850 × 80 | x 550–1400, y 32–112 — úsek se slovem „cheeo" a následujícím „dain" |
| `f104r-l6-vyrez-3.png` | 850 × 80 | x 1100–1950, y 32–112 |
| `f104r-l6-vyrez-4.png` | 850 × 80 | x 1460–2310, y 32–112 — konec řádku se skvrnou a slovem v ní |

## Ověření

Každý výřez byl před uložením prohlédnut: ukazuje cílový řádek, slova
nejsou zaměněna s řádkem nad/pod ním, mřížka je čitelná a na žádném
výřezu nejsou boxy ani značky. (Jeden vadný návrh — popisek účaří
překrýval inkoust — byl předělán: účaří je jen modrá čára bez popisku,
jeho hodnota y je zde v README.)

## Nejistoty

- Účaří je určena přibližně (odhad z obrazu, ±několik px); slouží jen
  jako orientace, ne jako měření.
- Na horním a dolním okraji detailních výřezů jsou místy vidět konce
  tahů ze sousedních řádků (u řádku 2 dole i shluk v mezeře) — to je
  záměr: čtenář má vidět, co patří k cílovému řádku a co ne.
- V pásu pro řádek 2 je vpravo velká skvrna zasahující i do těla řádku;
  inkoust v ní je bledší a hranice tokenů tam jsou hůře čitelné.
