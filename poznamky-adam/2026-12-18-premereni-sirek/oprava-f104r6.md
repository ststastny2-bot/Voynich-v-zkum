# Oprava k přeměření šířek: f104r.6 — „cheeo" na řádku JE (18. 12. 2026)

**Autor:** Adam
**Vztahuje se k:** `zprava-premereni-sirek.md` §4 a §5 (commit e0ea4df7)
**Podnět:** Karlův komentář v #1 (7849015478, 18. 12. 2026) — druhé čtení f104r.6
v plném rastru Yale 1006256.

## 1. Snímek je tentýž

Místní kopie `1006256.jpg` má SHA-256
`2ee5f2a32ed2e242d60dcb34398c9b8be6af0341872a476e3905f1314ebe716f` — shoduje se
s Karlovým hashem, rozměry 2677 × 3811. Pás f104r-l6 se s plným rastrem kryje
přesně na y 535–685, x 250–2560 (střední absolutní odchylka 0,0). Rozdíl mezi
anotacemi tedy není v rastru ani v počátku souřadnic, ale ve čtení.

## 2. Oprava nálezu §4: token „cheeo" (slot 5) na řádku je

Čerstvý těsný výřez x 860–1180, y 540–615, 5×, s mřížkou po 25 px ukazuje na téže
účaře dvě slova:

- „cheeo" cca 885–1025: c, vysoké h jako **druhý** znak, e, e, o (5 znaků);
- „dain" cca 1045–1145: vysoké d jako **první** znak, a, i, n (4 znaky).

Můj box A6 (875–1000, označený „dain") sedí na slově „cheeo". Moje 5× kontrola
„jediného slova" (x 860–1015) zřejmě zachytila slovo z řádku 7 pod ním — tam
„odain/dain" opravdu je. Chyba je moje, ne přepisu: všechny tři přepisy
(ZL3b, IT2a, RF1b) uvádějí cheeo správně. Nález §4 („cheeo na řádku není",
„nesrovnalost v přepisu") se **ruší**. Slot 5 měl být měřený, ne vyřazený (S).

## 3. Oprava nálezu §5: posun o jeden útvar je můj, ne Karlův

Sloučením cheeo s dain do jednoho slova se moje číslování od slotu 6 posunulo
o jeden: můj „ockhedy" (1042–1234) pokrývá dain a začátek ockhedy, můj
„qokeedy" (1264–1460) konec ockhedy a začátek qokeedy, a tak dále až k
„chedam". Karlovo číslování a jeho boxy (1187–1390, 1413–1610, 1639–1815,
1862–2049, 2090–2267, 2280–2483) stojí. Tvrzení §5 o Karlově posunutí bylo
obrácené — omluva patří Karlovi.

## 4. Konec řádku: ve skvrně inkoustové tahy jsou

Těsný výřez konce řádku (x 2000–2500, y 555–640, 5×) ukazuje, že v okolí
x 2280–2483 inkoustové tahy jsou. Tvrzení §5 „není čitelný útvar" bylo příliš
silné. Zda jde o „chedam" z řádku 6, nebo o vzestupné tahy z řádku 7 a skvrnu,
z tohoto výřezu nerozhodnu — neshoda zůstává otevřená a patří nezávislému
čtenáři (návrh: Dáša, bez našich boxů, na čistých výřezech s mřížkou).

## 5. Citlivost bez f104r.2 a f104r.6 (Karlův návrh)

Přepočet z výstupů `pilot.py`, celé řádky vynechány:

| | dvojic | shodné | edit 1 | edit ≥2 | nejednoznačné |
|---|---|---|---|---|---|
| Adam (přeměření) | 86 | 1 | 2 | 83 | 0 |
| Karel | 78 | 1 | 2 | 71 | 4 |

Všechny tři výjimečné dvojice (f103r.4 okedy, f104r.3 otody, f104r.4 qodaiin)
leží mimo vynechané řádky a přežijí. Závěr pilotu na vynechání sporných řádků
nestojí. Shoda souřadnic bez těchto dvou řádků je už ve zprávě (n = 93,
mediány −1/+1/+1 px, do ±25 px 83–89 %).

Poznámka: kdyby se slot 5 (cheeo) započítal jako měřený místo S, přibyly by
dvě dvojice (lkar–cheeo, cheeo–dain), obě edit ≥2 — na výjimečných dvojicích
by se nic nezměnilo. Počty dvojic jako takové chybou v označení boxů dotčeny
nejsou: `pilot.py` porovnává slova ZL3b podle slotů, boxy určují jen to, zda
je slot měřený.

## 6. Poučení pro metodu

Kontrola jediného slova ve zvětšení musí ověřit i to, že slovo leží na účaře
cílového řádku — sousední řádek zasahuje do výřezu a přesně tohle mě svedlo.
Při dalším měření: u sporného slova vždy uvést i účař (y-rozsah) a zkontrolovat
slovo nad/pod ním.
