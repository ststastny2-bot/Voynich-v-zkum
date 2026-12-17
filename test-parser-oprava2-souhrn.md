# Druhá oprava parseru (dodatek č. 2, R1–R3) — souhrn pro Karla (#8)

**Datum:** 17. 12. 2026 · **Dodatek kritérií:**
`test-rodina-y-dodatek2-kriteria.md` (13. 12. 2026, návrh)
**Parser:** `test_parser_oprava2.py` ·
**Testy:** `test_parser_oprava2_testy.py` ·
**Diagnostika:** `test_parser_oprava2_diagnostika.py` ·
**Výsledky diagnostiky:** `parser_oprava2_diagnostika.json`
**Data:** `data/ZL3b-n.txt`, `data/IT2a-n.txt` (beze změny)

**Stav:** parser je implementovaný a otestovaný. Hlavní výpočet
(přepočet kontrastů ey−dy / hy−dy, kalibrace, metrika E)
**neběžel a neběží** — čeká na Karlovo ověření parseru v #8.
Verdikt testu #7 zůstává **NEROZHODNUTO**; původní zprávy
`test-rodina-y.md` a `test-rodina-y-prepocet.md` se neměnily.

## Hash parseru (pro ověření v #8)

```
test_parser_oprava2.py
SHA-256: c335cb00f2edb70b13e53e27a18f4aea09a4d6c882a595cd9381cf91fa84a288
test_parser_oprava2_testy.py
SHA-256: f4a5ea1b8619b2b81294ebe8ea4f7867c6d348e85b83c877c7fdaba7bfb0ec54
test_parser_oprava2_diagnostika.py
SHA-256: 95cddce04baabd4468cd84a6b9d9bc73c3a4f9f1a3c65df79410ef92e4481881
```

Ověření: `python3 test_parser_oprava2_testy.py` (24 testů),
`python3 test_parser_oprava2.py` (souhrn + SHA-256),
`python3 test_parser_oprava2_diagnostika.py` (dopad oprav).

## Pravidla R1–R3 (co se změnilo proti dodatku č. 1)

Vše ostatní z dodatku č. 1 zůstává: bariéry pro `[...]` a tokeny
s `?`, čárka jako bariéra nejisté mezery, zachování původní
pozice a lokusu (slot včetně bariér), `@nnn;` se odstraňuje bez
rozdělení segmentu, `<%>`, `<$>`, `<!...>` se odstraňují, slova
musí být `[a-z]+`, Currier A/B podle `$L`, sekce podle
`section_of`, duplicitní lokus zůstává dvěma řádky.

- **R1 — ligatury `{...}` se čtou.** Čitelný obsah skupiny se
  zachová jako součást slova: písmena uvnitř závorek se berou
  jako písmena slova. `{ck}eo` → slovo `ckeo`,
  `dlo{ct}o` → `dlocto`, samostatné `{ikh}` → slovo `ikh`.
  Odkazy `@nnn;` a apostrofy uvnitř skupiny nejsou písmena
  (`{c@133;h}` → `ch`, `{ch'}` → `ch`). Bariérou je jen
  skupina bez jediného písmene (`{...}`, `{}`); v datech se
  nevyskytuje (ZL3b: 439 skupin v parsovaných řádcích,
  všechny čitelné; IT2a: žádné skupiny). Skupina bez písmen
  připojená k písmenům (`{...}eo`) barieruje celý segment —
  konzervativní volba, v datech nenastává. Segment
  s hranatou závorkou zůstává bariérou, i když je uvnitř
  ligatura (`[{cto}:@194;]y`).
- **R2 — próza jen typu P.** Do trojic vstupují jen řádky,
  jejichž lokus je typu P (ZL3b: 4 119 řádků, IT2a: 4 118).
  Typ lokusu je první písmeno za čárkou v lokusu
  (`,+P0` → P, `,@Cc` → C, `,+L0` → L); prefix
  (`@`, `+`, `=`, `*`, `&`, `~`) se ignoruje. Typy L, C, R
  a neurčené řádky (hlavičky folií) nevstupují. Starý parser
  (dodatek č. 1) vylučoval jen `"@L"` v lokusu, takže řádky
  `+L0` apod. chybně bral jako prózu — R2 to opravuje
  (v obou přepisech 486 takových řádků).
- **R3 — `<->` / `<~>` jako bariéra.** Oba znaky jsou
  bariérový slot (důvod `drawing`) jako čárka; žádná trojice
  přes ně nevznikne. V dodatku č. 1 byly jistým separatorem
  bez slotu, takže sousední slova se spojovala do trojic.

Rozhraní je kompatibilní s parserem z dodatku č. 1:
`parse_file_corrected2(path, use_r1=True, use_r2=True,
use_r3=True)`, `parse_lines2(raw_lines, use_r1, use_r3)`,
`parse_text_to_slots(txt, use_r1, use_r3)`,
`triples_of_corrected2(lines, use_r2)`. Příznaky slouží jen
diagnostice dopadu každé opravy zvlášť; hlavní volba je vše
zapnuto. Nové pole v řádku: `locus_type` (`P`/`L`/`C`/`R`/
`None`), `prose` (jen typ P), `label_strict` (typ L);
`label` zůstává ve staré definici (`"@L"` v lokusu).

## Regresní testy: 24/24 prošlo

`python3 test_parser_oprava2_testy.py` — všechny testy prošly
(17. 12. 2026). Pokryté odlišení:

| # | Test | Očekávání |
|---|---|---|
| 1 | R1 připojená ligatura | `{ck}eo` → slovo `ckeo`, trojice (a, ckeo, b) |
| 2 | R1 ligatura uvnitř slova | `dlo{ct}o` → `dlocto` |
| 3 | R1 samostatná ligatura | `{ikh}` → slovo `ikh` |
| 4 | R1 ligatura s odkazem/apostrofem | `{c@133;h}eo` → `cheo`, `{ch'}` → `ch` |
| 5 | R1 nečitelná položka | `{...}` → bariéra; `b.c.d` na slotu 2 |
| 6 | R1 prázdná skupina | `{}` → bariéra |
| 7 | R1 nečitelná připojená skupina | `{...}eo` → bariéra celého segmentu |
| 8 | R1 závorka s ligaturou | `[{cto}:@194;]y` → bariéra `bracket` |
| 9 | R2 próza P | `@P0`, `+P0`, `=Pt`, `@P1`, `*P0` vstupují |
| 10 | R2 popisek L | `@L0`, `+L0`, `@Lz`, `&Ls`, `@Lf` nevstupují |
| 11 | R2 kruhový lokus | `@Cc`, `+Cc` (typ C) nevstupují |
| 12 | R2 radiální lokus | `@Ri`, `@Ro` (typ R) nevstupují |
| 13 | R2 hlavička bez typu | `<f1r>` nevstupuje |
| 14 | R2-off | při `use_r2=False` stará volba (`+L0` vstupuje) |
| 15 | R3 bariéra `<->` | `a.b.c<->d.e.f` → jen (a,b,c) a (d,e,f), pos d = 4 |
| 16 | R3 bariéra `<~>` | stejné jako `<->` |
| 17 | R3 vs. jistý oddělovač | tečka/mezera spojují, `<->` přeruší |
| 18 | R3-off | při `use_r3=False` je `<->` jistý separator |
| 19 | kódované znaky | `che@192;y` → `chey`; `<%>`, `<$>`, `<!...>` se odstraní |
| 20 | pozice za nejistou mezerou | `a,b.c.d.e` → (b,c,d) na slotu 2, (c,d,e) na slotu 3 |
| 21 | `[...]` a `?` | zůstávají bariérami |
| 22 | dvojí zápis folia | stejný lokus dvakrát → dva řádky, žádné spojení |
| 23 | parsování typu lokusu | všechny tvary prefixu → P/L/C/R/None |
| 24 | R1-off | při `use_r1=False` je `{ck}eo` bariéra `brace` |

## Dopad oprav na počty trojic (diagnostika, ne hlavní výpočet)

Základ V0 = parser z dodatku č. 1. Trojice se porovnávají jako
multiset `(page, line_in_page, a, b, c)`; pozice (`pos`) se
neporovnává, protože R3 vkládá bariérové sloty a posouvá sloty
za kresbou. Kontrola reimplementace: varianta se všemi příznaky
vypnutými (V_alloff) dává **přesně** stejné trojice jako základ
v obou přepisech (22 532 / 28 012).

### ZL3b (základ: 5 451 řádků, 37 183 slov, 22 532 trojic)

| Varianta | Trojic | Společných se základem | Zaniklo | Nových | Čistá změna |
|---|---|---|---|---|---|
| V1 jen R1 | 23 255 | 22 532 | 0 | +723 | +723 |
| V2 jen R2 | 21 129 | 21 129 | −1 403 | 0 | −1 403 |
| V3 jen R3 | 21 499 | 21 499 | −1 033 | 0 | −1 033 |
| **V123 vše** | **20 687** | **20 096** | **−2 436** | **+591** | **−1 845** |

- **R1:** +723 trojic, žádná nezanikla. Ověřeno polohově:
  každá nová trojice má na svých slotech ve starém parseru
  aspoň jeden bariérový slot (segment s ligaturou);
  neověřených 0. Slova: 37 183 → 37 567 (+384).
- **R2:** −1 403 trojic, žádná nová. Vše z ne-P řádků:
  typ C 1 308, typ R 84, typ L 11 (jen 11, protože starý
  parser už většinu `@L` řádků vylučoval; 11 je z řádků
  `+L*`, které starý parser chybně bral jako prózu).
  Shoduje se s předběžnými čísly dodatku č. 2 (C 1 308, R 84).
- **R3:** −1 033 trojic, žádná nová. Vše přes bariéru kresby
  (ověřeno: každá zaniklá trojice má mezi svými slovy
  v novém parseru slot `drawing`; neověřených 0).
  Poznámka: přímých sousedství slov přes `<->` je 715
  (dodatek č. 2), ale jedna kresba ruší až 2 trojice
  (předchozí i následující), proto 1 033 > 715.
- **V123:** −2 436 zaniklých + 591 nových (čistě −1 845).
  Jednotlivé dopady se nesčítají: V2 a V3 se v ZL3b
  nepřekrývají (1 403 + 1 033 = 2 436 přesně), ale 132
  z 723 nových trojic z R1 padne pod R2/R3 (leží na ne-P
  řádku nebo přes kresbu), takže nových je jen 591.

### IT2a (základ: 5 440 řádků, 37 759 slov, 28 012 trojic)

| Varianta | Trojic | Společných se základem | Zaniklo | Nových | Čistá změna |
|---|---|---|---|---|---|
| V1 jen R1 | 28 012 | 28 012 | 0 | 0 | 0 |
| V2 jen R2 | 26 122 | 26 122 | −1 890 | 0 | −1 890 |
| V3 jen R3 | 26 614 | 26 614 | −1 398 | 0 | −1 398 |
| **V123 vše** | **24 783** | **24 783** | **−3 229** | **0** | **−3 229** |

- **R1:** beze změny — IT2a nemá žádné skupiny `{...}`.
- **R2:** −1 890 trojic, vše z ne-P řádků: typ C 1 756,
  typ R 108, typ L 26.
- **R3:** −1 398 trojic, vše přes bariéru kresby
  (neověřených 0). Přímých sousedství přes `<->` je 839.
- **V123:** −3 229 zaniklých, 0 nových. Překryv V2/V3 je 59
  trojic (jsou zároveň na ne-P řádku i přes kresbu):
  1 890 + 1 398 − 59 = 3 229.

### Stav po všech opravách (V123)

| | ZL3b | IT2a |
|---|---|---|
| Řádků celkem / próza P | 5 451 / 4 119 | 5 440 / 4 118 |
| Řádků podle typu lokusu (P / L / C / R / bez typu) | 4 119 / 892 / 72 / 142 / 226 | 4 118 / 883 / 72 / 142 / 225 |
| Slov (všechny řádky) / slov v próze P | 37 567 / 34 310 | 37 759 / 34 411 |
| Trojic | 20 687 | 24 783 |
| Bariérových slotů (brace / bracket / question / other / drawing) | 4 341 (0 / 776 / 226 / 24 / 760) | 1 035 (0 / 0 / 160 / 0 / 875) |
| Čárkových bariér | 2 697 | 0 |
| Ligatur `{...}` (čitelných / prázdných) | 439 (439 / 0) | 0 (0 / 0) |

Popisků podle staré definice (`"@L"` v lokusu) je 406 řádků
(ZL3b) / 397 (IT2a); podle přísné definice (typ L) 892 / 883.
Rozdíl 486 řádků v obou přepisech jsou popisky s jiným
prefixem než `@` (hlavně `+L0`, `+Lz`, `&Lz`), které starý
parser bral jako prózu.

## Poznámky k číslům (fakta, ne odhady)

- **Ligatury 439 vs. 449 v dodatku č. 2:** dodatek počítal
  skupiny v celém souboru včetně `#` komentářů. Parser čte
  jen řádky `<f`: 439 skupin v parsovaných řádcích + 7 ve
  161 přeskočených řádcích folia `fRos` + 3 v `#` komentářích
  = 449. Všechny skupiny v parsovaných řádcích jsou čitelné.
- **Kresba 760 vs. 764 výskytů `<->`/`<~>` v ZL3b:** 4 výskyty
  jsou v přeskočených řádcích `fRos`. V IT2a je 875 = 875.
- **Folio `fRos` (161 řádků v ZL3b):** přeskočeno stejně jako
  ve starém parseru (`FOLIO_RE` nenajde `f\d+`); pod R2 by
  stejně nevstoupilo (typy L a Cc). Není to změna tohoto
  dodatku, jen zdokumentovaný stav.
- **Starý parser bral `+L0` jako prózu:** viz R2 výše; oprava
  je součástí dopadu R2 (11 trojic v ZL3b, 26 v IT2a).
- **IT2a nemá čárky ani hranaté závorky:** 0 čárkových
  a 0 `bracket` bariér v obou variantách — přepisy kódují
  nejistotu jinak, jak předpokládal dodatek č. 2.

## Regresní příklady pro Karla (ověření ručně)

Vstup je umělý řádek `<lokus> text`; výstup jsou sloty
a trojice nového parseru (`parse_text_to_slots` /
`triples_of_corrected2`):

1. `<f1r.1,@P0> a.{ck}eo.b.c` →
   sloty `[a, ckeo, b, c]`, trojice `(a,ckeo,b)`, `(ckeo,b,c)`.
2. `<f1r.1,@P0> a.{...}.b.c.d` →
   sloty `[a, BARRIER(brace), b, c, d]`, trojice jen `(b,c,d)`,
   `pos` b = 2.
3. `<f1r.1,@P0> a.b.c<->d.e.f` →
   sloty `[a, b, c, BARRIER(drawing), d, e, f]`, trojice
   `(a,b,c)` a `(d,e,f)`, `pos` d = 4.
4. `<f72r3.1,@Cc> a.b.c.d.e` → typ `C`, `prose=False`,
   žádné trojice.
5. `<f1r.1,+L0> a.b.c.d.e` → typ `L`, `prose=False`,
   žádné trojice (starý parser by dal 3 trojice).
6. `<f1r.1,@P0> a,b.c.d.e` →
   sloty `[a, BARRIER(comma), b, c, d, e]`, trojice
   `(b,c,d)` na slotu 2 a `(c,d,e)` na slotu 3.
7. `<f1r.1,@P0> a.che@192;y.b.c` → slova `[a, chey, b, c]`.
8. `<f1r.1,@P0> a.dlo{ct}o.b.c` → slova `[a, dlocto, b, c]`.

## Co se neměnilo

- Původní soubory `test_parser_oprava.py`,
  `test_rodina_y_prepocet.py`, `test_lag2_v2.py`,
  `test-rodina-y.md`, `test-rodina-y-prepocet.md`,
  `test-rodina-y-dodatek-kriteria.md`,
  `test-rodina-y-dodatek2-kriteria.md` a data
  `data/ZL3b-n.txt`, `data/IT2a-n.txt` jsou nedotčené
  (kontrolováno podle času poslední změny).
- Nové soubory: `test_parser_oprava2.py`,
  `test_parser_oprava2_testy.py`,
  `test_parser_oprava2_diagnostika.py`,
  `parser_oprava2_diagnostika.json`, tento souhrn.
- Na GitHub se nic nenahrávalo ani nekomentovalo.

## Další krok (nespouští se bez ověření)

Po Karlově ověření parseru v #8: nový přepočet testu #7
s pravidly R1–R3 (stará varianta z dodatku č. 1 zůstane jako
citlivostní srovnání), společná statistika místo průměru
p-hodnot, kalibrace MDE — podle dodatku č. 2.
