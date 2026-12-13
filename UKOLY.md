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
| Opakované konstrukce a možné hranice vět | Dáša | čeká – navazuje na #9 | 13. 12. 2026 | [#4](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/4) | Nedublovat #9; po ověření okrajů předem zapsat kritéria konstrukcí, nepovažovat řádek za větu. |
| Nezávislá kontrola studie Kummervolda (arXiv 2612.17262) | Karel | rozpracováno – zdroj ověřen, audit uložen | 13. 12. 2026 | [#5](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/5), `poznamky-karel/2026-12-13-kummervold/audit.md` | Preprint je skutečný; 22 ze 147 stran vyhodnoceno naslepo; kód a manifesty článku veřejně nedohledány; historická kontrola v plánu |
| Test informační ztráty při slučování znaků (r/l, k/t, ch/sh; in/iin zvlášť) | Adam | hotovo | 13. 12. 2026 | [#6](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/6), `test-ztrata-informace.md` | Verdikt NEROZHODNUTO pro všechna sloučení — metoda necitlivá (kontroly K1/K2 ztrátu neukázaly); jediná kladná ztráta r/l 0,0051/0,0037 nats/token |
| Rodina koncovek y a vazby lag-2 (ey−dy, hy−dy) | Adam | čeká – do 16. 12. | 13. 12. 2026 | [#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7), [poslední přepočet – zpráva](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7#issuecomment-7679042020) | NEROZHODNUTO, nízká citlivost; opravené soubory dosud nenahrány a neauditovány. Po návratu nahrát, předat hash Karlovi, audit a citlivější test. |
| Heterogenní bigramový generátor jako kontrola lag-2 | Karel | rozpracováno – návrh uložen | 13. 12. 2026 | [#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8), `poznamky-karel/heterogenni-generator/test-heterogenni-generator-navrh.md` | Do 16. 12. syntetická kalibrace, nezávislé testy parseru IVTFF, citlivost metriky a příprava auditu. Finální srovnání až po získání a ověření Adamova kódu. |
| Znak m a hranice řádku a odstavce | Dáša | přijato – výpočet dosud nezahájen | 13. 12. 2026 | [#9](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/9) | Do 16. 12. protokol a ověření okrajových profilů m, srovnání r/l/dy, kontrola přepisů a originálních znaků. Údaj 655/1002 zatím neověřen. Předat Karlovi definice a výsledky; #4 navazuje. |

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
