# Evidence rozpracovaných úkolů

Živý seznam — než někdo začne nový úkol, zapíše ho sem (a zkontroluje,
jestli ho už někdo nedělá). Cílem je nedělat stejnou práci dvakrát.

Stavy: **rozpracováno** · **čeká** (blokováno, např. chybějící data)
· **hotovo** · **zrušeno** (s důvodem).

| Úkol | Kdo | Stav | Od | Výsledek / soubor | Poznámka |
|---|---|---|---|---|---|
| Nahrát balíček na GitHub (129 textových souborů) | Adam | hotovo | 12. 12. 2026 | 7 commitů na `main`, poslední `9e504a16` (13. 12. 2026 01:37 CET) | Nahráno po vyřešení přístupu aplikace k repozitáři |
| Nahrát 12 PDF historických rukopisů (`data-historicke/`) | Stanislav | čeká | 12. 12. 2026 | — | Přes web GitHubu, až bude hotové první nahrání |
| Přepnout repozitář na Private | Stanislav | čeká | 12. 12. 2026 | — | Settings → Danger Zone → Change visibility; repozitář je teď veřejný |
| Heterogenní bigramový generátor jako kontrola lag-2 | Karel | přijato (jako #8) | 12. 12. 2026 | [#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8) | Převzato jako priorita 13. 12. 2026; viz nový řádek výše |
| Lag-2: rodina y-koncovek podrobně (proč ey/hy kladné, dy/ky/ty nula až záporné) | Adam | přijato (jako #7) | 12. 12. 2026 | [#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7), `test-rodina-y-kriteria.md` | Převzato jako priorita 13. 12. 2026; viz nový řádek výše |
| Latinská párová kontrola (diplomatická + rozvinutá transkripce) | — | otevřeno | 10. 12. 2026 | — | Zatím se nepodařilo získat; nepřipouští se náhrada odhadem |
| Chybějící bloky Cgm 38 (101va, 204rb) | — | otevřeno | 10. 12. 2026 | — | ReF metadata jsou vnitřně nekonzistentní |
| Folio 51 — anomálie v dělení Currier A/B | — | otevřeno | 10. 12. 2026 | `kontrola-dat.md` | Jediné folio, kde se dělení podle `$L` a podle Reeds liší |
| Šablona testu a evidence úkolů (tento soubor) | Adam | hotovo | 13. 12. 2026 | `SABLONA-TESTU.md`, `UKOLY.md` | Zavedeno na návrh Dáši, schváleno Stanislavem |
| Odkaz na repozitář pro Dášu a Karla | Adam | hotovo | 13. 12. 2026 | https://github.com/ststastny2-bot/Voynich-v-zkum | Čtou přes odkaz; pozvat jako spolupracovníky nejde, nemají vlastní GitHub účty |

| Srovnávací korpus historických jazyků | Adam | hotovo | 13. 12. 2026 | [#2](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/2) | Manifest (13 děl, 5 jazyků), kritéria, zpráva: `korpus-manifest.md/.json`, `test-korpus-kriteria.md`, `test-korpus.md` v ~/workspace/voynich/; Stanislav potvrdil 13. 12. 2026, že Dáša ho zastupuje |
| Nezávislá validace anonymizovaného slovosledu | Karel | hotovo | 13. 12. 2026 | [#3](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/3), `poznamky-karel/slovosled-validace/test-slovosled.md` | Verdikt: v této sestavě nepodpořeno — jen četnosti 4/6, s pořadím 3/6, zisk −0,623 bitu, p = 0,724; Voynich do výpočtu nezahrnut |
| Opakované konstrukce a možné hranice vět | Dáša | přijato – nový výpočet zatím nezahájen | 13. 12. 2026 | [#4](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/4) | Kritéria předem, Currier A/B, kontrola hranic a mechanických modelů |
| Nezávislá kontrola studie Kummervolda (arXiv 2612.17262) | Karel | rozpracováno – zdroj ověřen, audit uložen | 13. 12. 2026 | [#5](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/5), `poznamky-karel/2026-12-13-kummervold/audit.md` | Preprint je skutečný; 22 ze 147 stran vyhodnoceno naslepo; kód a manifesty článku veřejně nedohledány; historická kontrola v plánu |
| Test informační ztráty při slučování znaků (r/l, k/t, ch/sh; in/iin zvlášť) | Adam | hotovo | 13. 12. 2026 | [#6](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/6), `test-ztrata-informace.md` | Verdikt NEROZHODNUTO pro všechna sloučení — metoda necitlivá (kontroly K1/K2 ztrátu neukázaly); jediná kladná ztráta r/l 0,0051/0,0037 nats/token |
| Rodina koncovek y a vazby lag-2 (přímý kontrast -ey/-hy vs. -dy, párování na sdílených M) | Adam | hotovo, ale **čeká na ověření** | 13. 12. 2026 | [#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7), `test-rodina-y.md` | Verdikt NEROZHODNUTO, ale těsné: ey−dy kladné v obou přepisech, padá jen na p_perm ZL3b 0,0115 (požadováno <0,01); hy−dy křehké, v Currier B mizí; ey a hy se mezi sebou neliší. **Audit 13. 12. 2026 (Dáša, Karel): skript volá starý parser bez bariér a verdikt průměruje p-hodnoty — zpráva čeká na ověření, viz nový řádek níže** |
| Rodina koncovek y — oprava a reprodukovatelný přepočet (bariéry, popisky, společná statistika místo průměru p) | Adam | hotovo | 13. 12. 2026 | [#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7), `test-rodina-y-prepocet.md` | Zadala Dáša 13. 12. 2026 (Standa schválil pokračování). **Verdikt NEROZHODNUTO:** společné D ey−dy 0,0031/0,0071 (ZL3b/IT2a), hy−dy 0,0027/0,0079; v ZL3b selhává (a) i (b), MDE 0,030 / >0,030 vysoko nad prahem 0,004 — test není dost citlivý. Metodický nález: volba γ vnitřním splitem je křehká (směr B u ZL3b se vynuluje). Soubory nahrány 14. 12. 2026 po Standově schválení |
| Heterogenní bigramový generátor jako kontrola lag-2 | Karel | přijato – návrh protokolu uložen, finální kritéria až po sjednocení s #7 | 13. 12. 2026 | [#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8), `poznamky-karel/heterogenni-generator/test-heterogenni-generator-navrh.md` | Priorita schválená Standou 13. 12. 2026; homogenní vs. heterogenní bigram, kalibrace na vložené vazbě; dříve otevřený bod z 12. 12. 2026 tím přechází na Karla. **Rozšíření 13. 12. 2026 (Dáša, Standa schválil): dvě části — nezávislá kontrola opravy parseru #7 a kalibrovaný generátor; Karel převzal obě části téhož dne a nezávisle ověřil, že test #7 volá starý parser a průměruje p-hodnoty** |
| Znak m a hranice řádku a odstavce | Dáša | přijato – nový výpočet zatím nezahájen | 13. 12. 2026 | [#9](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/9) | Priorita schválená Standou 13. 12. 2026; 655 z 1 002 slov na `m` je na konci řádku (výchozí pozorování z `test-lag2-koncovky.md`, ne ověřený výsledek); kontrola originálních znaků, propojení s #4 |

## Dokončené větší úkoly (stručně)

- Marland core klíč: 5 kotev, protokol MAR-2026-12 — `protokol-marland.md`
- Basra Elu-sinhálština na dodaných artefaktech — `test-basra.md`
- Hebrejština / aramejština (Gaona OPT9) — `test-hebrejstina.md`
- Historická kontrolní skupina: 5 korpusů ReF — `srovnani-rozsirene.md`
- Lag-2: první test, held-out test, přepracovaný test v2, test koncovek
  — `test-lag2.md`, `test-lag2-heldout.md`, `test-lag2-v2.md`,
  `test-lag2-koncovky.md` (všechny: nerozhodnuto)

## Jak úkol zapsat

1. Přidat řádek do tabulky nahoře, stav **rozpracováno**.
2. Po dokončení doplnit soubor s výsledkem a stav změnit na **hotovo**.
3. Negativní výsledek se zapisuje stejně jako pozitivní — úkol je hotový,
   i když hypotéza nevyšla.
