# Úsek 4 — Kontrola dosavadních dat (Voynich vs. Cgm 38)

**Datum:** 10. 12. 2026
**Zpracoval:** Atlas
**Status:** Hotovo — tři opravy dřívějších tvrzení (a), přecenění Currier A/B (b),
konkrétní koncovky v Cgm 38 (c).
**Soubory:** tato zpráva `~/workspace/voynich/kontrola-dat.md`,
skript `~/workspace/voynich/test_kontrola_dat.py`,
výsledky `~/workspace/voynich/kontrola_dat.json`.

## 0. Co je doložený fakt, co hypotéza, co moje interpretace

- **Fakt:** Vše v §1–§4 je spočítáno z níže uvedených souborů; čísla uvádím s N
  a s permutační baseline. Literární údaje cituji se zdrojem.
- **Hypotéza (Dáši, operátorová):** Některé voynichské znaky fungují jako
  operátory ve středověkých systémech zkracování.
- **Moje interpretace:** Odděleně označená. Nepředpokládám jazyk Voynicha
  ani více písařů. "Jazyk A/B" a "ruka A/B" jsou dvě různé klasifikace
  (Currier 1976; Davis 2020) — stránka může být psána jednou rukou
  a přitom nést druhý "jazyk"; jejich obvyklá shoda není identita.

## 1. Hlavní závěry

1. **(a) "17 folií" je chyba. Vzorek Cgm 38 je 17 SLOUPCŮ, 5 folií**
   (009ra–013ra, 693 řádků). Opravuje se tím tvrzení v
   `srovnani-voynich-cgm38.md` (§2, §4, §8) i pole `"n_folios": 17`
   v `srovnani_voynich_cgm38.json` (jde o sloupce). Held-out split
   v tom srovnání byl split podle 17 sloupců (8 trénink / 9 test),
   ne podle folií — výsledek se tím nemění, jen název jednotky.
   Navíc: vzorek 17 sloupců už obsahuje ~16 800 útvarů, tedy ~98 %
   z ReF udávaných "ca. 17 100 WF" pro všechny tři bloky (91 sloupců)
   — metadata ReF jsou vnitřně nesrovnalá, viz §2.3.
2. **(b) Naše dělení Currier A/B je aproximace, která míchá 12 folií
   (23 stran).**
   Proti IVTFF značkám `$L` podle stránky (přímo v datech ZL3b/IT2a)
   a proti Currierově ruce podle stránky (Reeds) se liší na 37 stranách:
   staré B, ale A podle obou zdrojů: folia 49, 51, 52, 53, 54, 56;
   staré A, ale B podle obou zdrojů: folia 34, 41, 43, 46, 48 (+ 33v);
   staré A, ale B podle IVTFF: folia 26, 31, 33r (ruka A), 57r, 66, 94, 95.
   **Přepočet MI pro dělení podle IVTFF ale dosavadní čísla téměř nemění:**
   B 0,1721 → 0,1672; A 0,1076 → 0,0992 (ZL3b); r/l v B TVD 0,310 → 0,309.
   Verdikt srovnání s Cgm 38 se nemění. Jediné folio, kde markery
   ukazují opačně než oba literární zdroje, je **folio 51**
   (IVTFF i Reeds: A; qo- 17,7 %, -dy 14,7 %, P(qo-|-dy) 45 %; malé n).
   Folio 57 jako "opačné" je artefakt míchání stránek 57r (B) a 57v
   (zvláštní stránka bez značky).
3. **(c) V Cgm 38 kontrasty mezi typy zkrácených koncovek NEJSOU průkazné,**
   kontrasty mezi prostými písmeny ano — ale nejsilnější z nich
   (n vs. m, TVD 0,293) je z poloviny nesen jediným slovem "dem".
   Macron-final vs. sup-s-final: MI 0,0289 proti permutačnímu
   průměru 0,0179 a maximu 0,0436 — tj. **pod maximem náhody**,
   TVD 0,208. Macron-n vs. prosté n: MI 0,0056 vs. perm. max 0,0071,
   rovněž pod maximem. Naproti tomu voynichské r/l v B:
   MI 0,0866, baseline 0,0029 (29,9×), TVD 0,310, a přežívá
   minimální páry (or/ol TVD 0,412). Zkracovací značka sama o sobě
   tedy začátek dalšího slova v Cgm 38 nepředpovídá — ani při
   srovnání konkrétních dvojic značek, ne jen binárně.

## 2. (a) Rozsah Cgm 38: 17 sloupců, ne 17 folií

### 2.1 Co tvrdí zdroje (fakt)

Hlavička obou stažených PDF (dipl i anno, shodná) uvádí:

- `reference: Hs.: Blatt (r/v), Kolumne (a/b), Zeile` — referenční systém je
  **folio (recto/verso), sloupec (a/b), řádek**. Značka `009ra` tedy znamená
  folio 9, recto, sloupec a.
- `extent: FnhdC: -; compl: 009ra,01 - 018ra,37; 101va,09-109ra,19; 204rb,15-209vb,17`
- `extent-size: FnhdC: -; compl: ca. 17.100 WF`

Stránka ReF
(https://www.linguistics.ruhr-uni-bochum.de/ref/corpus/details.html,
položka F001, čteno 10. 12. 2026) uvádí totéž:
`Blattangabe: 9ra01-18ra37; 101va09-109ra19; 204rb15-209vb17`,
`Umfang (Wortformen): FnhdC: -; compl: ca. 17.100 WF`.

### 2.2 Co je ve staženém vzorku (fakt, přepočítáno z `F001_dipl.txt` a `F001_anno.txt`)

| Údaj | Hodnota |
|---|---|
| První / poslední reference | 009ra,01 / 013ra,41 |
| Různých referencí (řádků rukopisu) | **693** (dipl i anno shodně; číslování bez mezer) |
| Sloupců | **17**: 009ra, 009rb, 009va, 009vb, 010ra, 010rb, 010va, 010vb, 011ra, 011rb, 011va, 011vb, 012ra, 012rb, 012va, 012vb, 013ra |
| Folií | **5**: 9, 10, 11, 12, 13 |
| Úplná folia (všechny 4 sloupce) | 9, 10, 11, 12 |
| Neúplné folio | 13 — jen sloupec ra |
| Řádků na sloupec | 41, kromě 012ra a 012rb (39; sloupce končí řádkem 39, bez mezery v číslování) |
| Stran PDF | 22 (dipl; `pdfinfo`) |
| md5 dipl / anno PDF | `b56d2425cfca4ae216fc13d34af0c59e` / `79d8c4c15450d8b90a7c573560dbb1d9` |
| Whitespace tokenů dipl / anno | 18 402 / 17 799 |
| Zarovnaných útvarů / párů uvnitř řádku | 16 801 / 16 108 (stejný pipeline jako `test_zkratky_historicke.py`) |

**Oprava dřívějšího tvrzení:** `srovnani-voynich-cgm38.md` uvádí na třech
místech "17 folií" (§2: "693 řádků, 17 folií"; §4 poznámka (a): "Cgm má jen
17 folií"; §8: "17 folií, 693 řádků"). Správně je **17 sloupců, 5 folií**
(z toho 4 úplná). Stejně tak pole `"n_folios": 17` v
`srovnani_voynich_cgm38.json` je špatně pojmenované — jde o sloupce.
`test-zkratky-historicke.md` chybu "17 folií" neobsahuje (uvádí správně
"009ra,01–013ra,41, 693 řádků, 22 stran").

**Druhá, menší oprava:** `test-zkratky-historicke.md` §2 uvádí
"dipl whitespace tokenů 18 444, anno 17 841". Přepočet z týchž souborů
dává **18 402 / 17 799** — a totéž číslo je i v `zkratky_historicke.json`
(`n_dipl_whitespace_tokens: 18402`). Čísla v .md jsou pozůstatkem verze
skriptu před opravou připisování hlaviček/zápatí stránek (rozdíl přesně
42 tokenů v obou vrstvách); správně je 18 402 / 17 799. Počty útvarů
(16 801) a párů (16 108) se tím nemění.

### 2.3 Nesrovnalost v metadatech ReF (fakt + otevřená otázka)

Vzorek 17 sloupců obsahuje 16 801 zarovnaných útvarů (18 402 whitespace
tokenů) — tedy už ~98 % z udávaných "ca. 17 100 WF" pro **všechny tři**
bloky dohromady. Tři bloky z hlavičky mají celkem 91 sloupců
(009ra–018ra: 37; 101va–109ra: 31; 204rb–209vb: 23); při hustotě
vzorku (~990 útvarů na sloupec) by to bylo ~90 000 forem, ne 17 100.
**Metadata ReF jsou tedy vnitřně nesrovnalá:** buď se "ca. 17 100 WF"
vztahuje jen k přepsané části (zhruba našemu vzorku), nebo je údaj
chybný, nebo "WF" počítá něco jiného, než předpokládám. Z PDF samotného
to rozhodnout nelze. PDF končí uprostřed děleného slova na 013ra,41
("Ma="), takže soubor vypadá jako výřez z neúplného přepisu, zatímco
hlavička popisuje zamýšlený plný rozsah. **Pro naše účely se nic nemění:**
všechna čísla Cgm 38 platí pro vzorek 009ra–013ra (5 folií, 17 sloupců,
693 řádků) — jen je teď rozsah popsán přesně.

**Dopad na held-out ve srovnání (fakt):** split "8 trénink / 9 test"
v `srovnani_voynich_cgm38.json` je split podle 17 **sloupců**
(trénink 009ra–010vb, test 011ra–013ra), ne podle folií. Výsledek
(Δ log-likelihood −0,011) se tím nemění; výhrada k přeučení platí dál
(model 24×24 kategorií na ~7 500 tréninkových párech), jen počet
jednotek je 17 sloupců z 5 folií — sloupce téhož folia přitom nejsou
nezávislé, takže efektivní počet nezávislých jednotek je ještě menší,
než "17" naznačuje.

## 3. (b) Přiřazení folií ke Currier A/B

### 3.1 Tři zdroje, které se neshodují (fakt)

**Zdroj 1 — naše dosavadní dělení (rozsahové):** B = folia 39, 40, 49–56,
75–86, 103–116; A = ostatní. Převzato jako standardní shrnutí
z literatury; v `test-karel-rl.md` §1 je výslovně označeno za
přibližné (poměr -dy 1,9× místo literárních ~3×).

**Zdroj 2 — IVTFF značky `$L` podle stránky, přímo v datech.**
Soubory `ZL3b-n.txt` a `IT2a-n.txt` nesou v hlavičce každé stránky
`$L=A` / `$L=B` (Currierův "jazyk") a `$H=1..5` (ruka).
ZL3b: 226 stránek, z toho **114 A, 82 B, 30 bez značky**
(57v, 65r/v, astronomická folia 67–73, 116v). IT2a: 225 stránek,
114 A, 82 B, 29 bez značky; **`$L` se mezi přepisy neliší na žádné
společné stránce.** Křížová tabulka `$H` × `$L` (ZL3b): ruka 1 → A
(112 stran), ruka 2 → B (46), ruka 3 → B (28) + A (58r/v) +
bez značky (65r/v, 116v), ruka 4 → jen bez značky (26 stran —
kruhové/astronomické stránky), ruka 5 → B (7: 41r/v, 48r/v, 57r,
66r/v); stránka 115r má `$L=B` bez `$H`. To odpovídá Davisové
mapování (2020): ruka 1 píše jazyk A, ruky 2, 3 a 5 jazyk B,
ruka 4 kruhové stránky — s jedinou výjimkou 58r/v (ruka 3, jazyk A).

**Zdroj 3 — Currierova ruka podle stránky (Reeds).**
Soubor "Reeds Page Data"
(https://ic.unicamp.br/~stolfi/voynich/Notes/040/reeds-page-data.txt;
"From: Jim Reeds, 9 Dec 91", "A = Currier's hand A (from computer
file)", podle D'Imperio, fig. 4, p. 82) přiřazuje ruku stránkám
folií 1–57r a 75–84 (133 označených stránek: 40 B, 93 A). B podle Reeds:
33v, 34r/v, 39r/v, 40r/v, 41r/v, 43r/v, 46r/v, 48r/v, 50r/v,
55r/v, 57r, 75r–84v; zbytek folií 1–57 je A; folia 58–74, 85–86
a 87–116 nemají značku žádnou. Currierův původní referát je
Currier, P.: "Some Notes and Observations", New Research on the
Voynich Manuscript: Proceedings of a Seminar, 30 November 1976,
Washington DC.

`voynich.nu/extra/lang.html` (Zandbergen, "Currier A and B: two
different languages?") dělení po foliích explicitně neuvádí, ale
popisuje, že herbářová a farmaceutická část vykazují "checkerboard
pattern" pro stránky A a B — tedy střídání po stránkách, ne po
blocích folií — a definuje klastry Herbal-A, Pharma-A, Herbal-B,
Stars-B, Stars-Bio, Bio-B. To je v souladu s tím, že dělení je
primárně **po stránkách**, ne po foliích.

### 3.2 Kde se zdroje liší (fakt): 37 stran

| Skupina | Stránky | Folia |
|---|---|---|
| Staré A, IVTFF B, Reeds B | 33v, 34r/v, 41r/v, 43r/v, 46r/v, 48r/v | 33, 34, 41, 43, 46, 48 (11 stran) |
| Staré A, IVTFF B, Reeds A | 26r/v, 31r/v, 33r | 26, 31, 33 (5 stran) |
| Staré B, IVTFF A, Reeds A | 49r/v, 51r/v, 52r/v, 53r/v, 54r/v, 56r/v | 49, 51–54, 56 (12 stran) |
| Staré A, IVTFF B, Reeds bez značky | 57r, 66r/v, 94r/v, 95r1/r2/v1/v2 | 57, 66, 94, 95 (9 stran) |

**IVTFF `$L` a Reedsova ruka se liší jen na 5 stránkách:**
26r, 26v, 31r, 31v, 33r (ruka A, jazyk B). To není rozpor
k řešení, ale dva různé atributy: ruka je paleografická
klasifikace, "jazyk" statistická. Shodují se na všech ostatních
označených stránkách.

### 3.3 Empirické markery podle folia (fakt, ZL3b; IT2a shodně)

Mediány podle IVTFF značky (ZL3b, folia se shodnou r/v značkou;
A: 54 folií, B: 40 folií):
**qo-: A 0,091 (Q1–Q3 0,071–0,114) vs. B 0,153 (0,112–0,194);**
**-dy: A 0,056 (0,043–0,080) vs. B 0,229 (0,194–0,307).**
-dy je ostřejší diskriminátor (4× rozdíl mediánů), qo- se mezi
skupinami překrývá. Hodnoty podle folia se mezi přepisy ZL3b
a IT2a liší nejvýše o ~0,01 (např. folio 26: qo- 0,115 vs. 0,121,
-dy 0,393 vs. 0,402; folio 51: qo- 0,177 vs. 0,182,
-dy 0,147 vs. 0,152).

Sporná folia podle markerů (ZL3b; IT2a v závorce, shoduje se):

- **26, 31, 33r — markery podporují IVTFF (B), ne ruku (A):**
  -dy 0,39 / 0,20 / 0,23 (26r 0,41, 26v 0,38; 31r 0,24, 31v 0,16;
  33r 0,23), qo- 0,11 / 0,10 / 0,09. Na 5 stránkách, kde se ruka
  a jazyk rozcházejí, statistika textu sleduje **jazyk**, ne ruku.
- **34, 41, 43, 46, 48 — markery podporují B** (-dy 0,26–0,40)
  proti starému A; souhlasí IVTFF i Reeds.
- **49, 54, 56 — markery podporují A** (-dy 0,04 / 0,07 / 0,04;
  P(qo-|-dy) 0,0) proti starému B; souhlasí IVTFF i Reeds.
- **51 — jediné folio, kde markery ukazují opačně než OBA literární
  zdroje (A):** qo- 0,177 (0,182), -dy 0,147 (0,152),
  P(qo-|-dy) 0,45 (0,45; n = 20 párů), obě stránky shodně
  (51r: qo 0,159, -dy 0,148; 51v: qo 0,195, -dy 0,146).
  Malé n (170 tokenů) — není to důkaz přeřazení, ale jediné folio,
  kde se všechny tři zdroje rozcházejí s markery.
- **52, 53 — nejednoznačné:** -dy 0,068 / 0,121, qo- 0,102 / 0,121,
  n_dy jen 8 / 13 párů. Neopravňují žádný závěr.
- **57 — folio-level flag je artefakt:** 57r (B): -dy 0,32, qo- 0,081;
  57v (bez značky, kosmologická/klíčová stránka): -dy 0,029, qo- 0,006.
  Podle stránky je 57r v pořádku B; folio jako celek míchá dvě
  různé stránky.
- **66, 94, 95 — markery podporují B** (-dy 0,25 / 0,22 / 0,23)
  proti starému A; souhlasí s IVTFF.
- **58r/v — markery podporují jazyk A** (-dy 0,059) proti ruce 3
  (která jinde píše B).
- **Page-level:** 10 stránek, kde jsou oba markery blíž mediánu
  opačné skupiny (5r; 40r, 55r/v, 86v5, 105v, 113v v B;
  88v, 93v, 102v1 v A). Hodnoty jsou hraniční (-dy 0,13–0,22)
  a n na stránku malé (54–501 tokenů); beru je jako doklad
  vnitroskupinové variability (např. 105v a 113v mají -dy jen
  0,14–0,15 při n 397–501 — v Receptech je -dy proměnlivá
  i uvnitř B), ne jako návrh přeřazení.

### 3.4 Přepočet MI pro alternativní dělení (fakt)

Stejná metrika jako ve srovnání: MI koncovka → první znak,
páry uvnitř řádku, plug-in odhad, permutační baseline mícháním
uvnitř folia (200×, seed 42). Stará čísla se reprodukují přesně.

| Dělení (ZL3b) | B: MI (n párů) | B: poměr k baseline | A: MI (n párů) | A: poměr k baseline |
|---|---|---|---|---|
| Staré rozsahové | **0,1721** (19 203) | 22,5× | **0,1076** (13 878) | 7,4× |
| IVTFF `$L` podle stránky | **0,1672** (20 821) | 23,6× | **0,0992** (9 731) | 6,7× |
| Reeds ruka podle stránky | **0,1821** (8 128) | 12,6× | 0,1072 (6 644) | 5,3× |
| Reeds ruka, jen herbal (1–57) | 0,2005 (2 101) | 4,6× | 0,1072 (6 644) | 5,3× |

IT2a: staré B 0,1672 / A 0,0934; IVTFF B 0,1619 / A 0,0825;
Reeds B 0,1753 (8 063) / A 0,0870 (6 492);
Reeds-herbal B 0,1782 (2 069) / A 0,0870 (6 492).
Celý korpus beze změny: 0,1315 (ZL3b), 0,1236 (IT2a).

**Reedsovo dělení pokrývá jen folia 1–57 a 75–84** (133 stran;
B 40 stran, A 93 stran; 18 309 párů bez značky: 57v, 58, 65,
67–73, 85–86, 87–116). Jeho B (MI 0,1821, n 8 128) je blízko
IVTFF B (0,1672); nižší poměr k baseline (12,6× vs. 23,6×)
je dán vyšší baseline (0,0145 vs. 0,0071) při menším počtu
folií, ne slabším efektem. Reeds A je čistě herbářová
(6 644 párů), zatímco IVTFF A zahrnuje i farmacii — proto se
A mezi děleními liší složením (0,1072 vs. 0,0992).
Herbářový řez (Reeds, jen 1–57) má při n = 2 101 baseline
nafouknutou plug-in biasem (0,0439, poměr jen 4,6×) — absolutní
MI 0,2005 je přesto v pásmu ostatních dělení.

**r/l a -dy→qo- pro alternativní dělení (ZL3b; IT2a shodně):**

| Míra | Staré B | IVTFF B | Staré A | IVTFF A |
|---|---|---|---|---|
| r/l MI | 0,0866 (n 5 733) | 0,0897 (n 6 035) | 0,0423 (n 4 779) | 0,0318 (n 3 668) |
| r/l TVD | 0,310 | 0,309 | 0,195 | 0,173 |
| P(qo-\|-dy) vs. ostatní | 38,7 % vs. 12,9 % | 35,7 % vs. 12,5 % | 16,1 % vs. 7,1 % | 19,5 % vs. 8,4 % |

(IT2a: IVTFF B r/l MI 0,0863, TVD 0,302; -dy→qo- 35,5 % vs. 12,7 %.)

**Nové zjištění z herbářového řezu (Reeds, jen folia 1–57):** v samotném
herbalu je vazba -dy→qo- slabá v obou skupinách a není B-specifická —
B: 14,0 % vs. 6,6 % (n_dy 594), A: 16,8 % vs. 6,9 % (n_dy 404);
v A je dokonce o něco silnější než v B. Silná je až v biologické
a receptové části (celé B podle IVTFF: 35,7 % vs. 12,5 %).
Naproti tomu r/l vazba v herbalu existuje v obou skupinách
(B: TVD 0,255, n 573; A: TVD 0,178, n 2 296; IT2a shodně:
B 0,251 / A 0,182, dy→qo B 13,8 % vs. 6,9 %, A 16,7 % vs. 7,1 %).
Dva markery se tedy chovají napříč sekcemi různě — to je
vlastnost dat, ne dělení. (Poznámka: herbářové B má jen 573 r/l
párů a 594 -dy párů; závěr o slabosti je směrový, ne přesné číslo.)

### 3.5 Dopad na dosavadní čísla (fakt + moje interpretace)

Změna dělení na IVTFF posune voynichské B z 0,1721 na 0,1672
a A z 0,1076 na 0,0992. Poměr k Cgm 38 (MI 0,0634): B 2,71× →
2,64×; A 1,70× → 1,56×. **Verdikt srovnání se nemění** — ani
absolutní MI, ani poměr k baseline, ani held-out se věcně
neposunou. Staré dělení tedy číslům neublížilo, ale je špatně
popsané: míchá 12 folií (23 stran) proti oběma literárním zdrojům.
Dělení podle Reedsovy ruky dává B 0,1821 — rovněž v pásmu
0,16–0,18, takže ani třetí zdroj čísla nezvrací.

**Moje doporučení (interpretace, ne fakt):** primární dělení
pro další práci = **IVTFF `$L` podle stránky** (je přímo v datech,
shodné v ZL3b i IT2a, konzistentní s Davisovými rukami, až na
58r/v). Staré rozsahové dělení uvádět jen jako aproximaci.
Neznačené stránky (astronomická 67–73, 65r/v, 57v, 116v) držet
mimo A/B, ne je tiše řadit do A. Folio 51 ponechat v A
(literatura je jednotná; markery při n = 170 tokenů nestačí
na přeřazení) a zapsat je jako otevřenou anomálii.

## 4. (c) Konkrétní dvojice koncovek v Cgm 38

### 4.1 Definice (před měřením)

Předchozí token (diplomatická vrstva), kategorie jeho koncovky:

- **macron-final**: poslední grafém nese macron (NFD tvar končí
  U+0304, včetně předkombinovaných ā ē ī ō ū). n = 392 párů.
  Podle posledního písmene: e 159, n 166, a 28, o 23, i 11, m 4, t 1.
- **sup-s-final**: token končí na superscript ˢ. n = 232 párů.
  Podle základového písmene: d 127, z 26, h 21, b 19, g 8, m 9, …
- **plain-\<písmeno\>**: koncovka bez zkracovací značky.
  Nejčastější: n 3 617, t 2 860, r 1 718, z 1 385, h 892, m 650,
  s 554, d 1 040, e 592, i 448.
- **us-final** (ꝰ): n = 17 — příliš málo, netestováno samostatně.

Následující začátek = první základní písmeno dalšího tokenu.
Měřeno pro diplomatickou i modernizovanou vrstvu začátku;
kategorie předchozího tokenu je vždy z diplomatické vrstvy.
Páry uvnitř řádku (n = 16 108), stejný pipeline jako
`test_zkratky_historicke.py`. Binární MI s globální permutační
baseline (míchání následujících začátků, 200×, seed 42) —
stejná metoda jako dřívější binární testy.

### 4.2 Výsledky — kontrasty mezi koncovkami (fakt)

| Kontrast (dipl) | n0 / n1 | Binární MI | Perm. průměr (max) | Poměr | TVD |
|---|---|---|---|---|---|
| macron-final vs. sup-s-final | 392 / 232 | 0,0289 | 0,0179 (0,0436) | 1,62× | 0,208 |
| macron-n vs. plain-n | 166 / 3 617 | 0,0056 | 0,0031 (0,0071) | 1,82× | 0,170 |
| sup-s-final vs. plain-d | 232 / 1 040 | 0,0132 | 0,0084 (0,0161) | 1,57× | 0,157 |
| macron-final vs. plain (vše) | 392 / 15 467 | 0,0012 | 0,0007 (0,0013) | 1,68× | 0,132 |
| plain-n vs. plain-r | 3 617 / 1 718 | 0,0162 | 0,0022 (0,0046) | **7,36×** | 0,152 |
| plain-n vs. plain-t | 3 617 / 2 860 | 0,0175 | 0,0018 (0,0034) | **9,69×** | 0,149 |
| plain-n vs. plain-m | 3 617 / 650 | 0,0323 | 0,0028 (0,0051) | **11,36×** | **0,293** |
| plain-r vs. plain-t | 1 718 / 2 860 | 0,0280 | 0,0025 (0,0049) | **11,04×** | 0,208 |
| plain-r vs. plain-s | 1 718 / 554 | 0,0142 | 0,0054 (0,0103) | 2,65× | 0,151 |

Rozepisované (anno) tvary téhož: finální písmena
n vs. r MI 0,0154, TVD 0,150 (n 3 890 / 1 948);
n vs. t MI 0,0184, TVD 0,154; n vs. m MI 0,0292, TVD 0,286;
r vs. t MI 0,0281, TVD 0,205. Čísla pro diplomatickou
i modernizovanou vrstvu začátku jsou totožná na 3 desetinná
místa — první písmeno dalšího slova se rozepsáním prakticky
nemění a kategorie je definována z diplomatické vrstvy.
Rozepsání tedy kontrasty nemění (stejně jako celkovou MI).

Největší rozdíly v rozděleních (fakt): po prostém -n začíná
další slovo na "d" ve 26,2 % (po -r jen 12,9 %, po -m 9,5 %);
po -m naopak na "h" 10,2 %, "a" 10,2 %, "m" 9,8 %, "l" 8,2 %;
po -r na "s" 13,6 % a "v" 11,1 %; po -t na "v" 13,3 %,
"a" 11,5 %, "e" 8,3 %. Po macron-final na "d" 24,0 %,
po sup-s-final na "s" 16,8 % (po macron 11,0 %).

### 4.3 Interpretace (opatrná, oddělená od faktů)

1. **Kontrasty mezi zkracovacími značkami nejsou průkazné.**
   Macron-final vs. sup-s-final (MI 1,62× nad permutačním
   průměrem, **pod permutačním maximem 0,0436**), macron-n
   vs. plain-n (1,82×, pod maximem 0,0071) i sup-s-final
   vs. plain-d (1,57×, pod maximem 0,0161) jsou všechny
   statisticky k nerozeznání od náhody při daném n.
   Zkracovací značka sama o sobě začátek dalšího slova
   nepředpovídá — ani při srovnání konkrétních dvojic značek,
   ne jen binárně (dříve MI 0,0018, TVD 0,091). To posiluje
   dřívější závěr z `test-zkratky-historicke.md` §4.
   Výhrada: TVD 0,17–0,21 u těchto kontrastů vypadá velké,
   ale při n ≈ 200–400 je TVD silně vychýlené nahoru výběrovým
   šumem; rozhodující je MI proti permutační baseline, ne TVD.
2. **Kontrasty mezi prostými písmeny reálné jsou** (7–11× nad
   baseline, nad permutačním maximem). Ale **nejsilnější z nich,
   n vs. m (TVD 0,293), je z poloviny nesen jediným slovem:**
   skupinu -m tvoří "dem" 323 z 650 (50 %), dále "sam" 92,
   "im" 30, "stim" 26; skupinu -n tvoří "den" 255, "von" 245,
   "in" 241, "an" 208, "ein" 135 z 3 617. Kontrast n/m je tedy
   z velké části kontrastem identity frekventovaných funkčních
   slov (dem/sam vs. den/von/in/an), ne efektem koncového
   písmene jako takového. Podobně -r vede "der" 388 z 1 718
   (23 %) a -t vede "ist" 321 z 2 860. Bez kontroly identity
   slova (minimální páry) nelze říct, že jde o efekt písmene.
3. **Srovnání s Voynichem (reference, fakt):** r/l v Currier B:
   TVD 0,310, MI 0,0866, baseline 0,0029 (29,9×), n 2 811 / 2 922.
   Nejsilnější cgm kontrast (n/m) má sice podobné TVD (0,293),
   ale MI jen 0,0323 (2,7× méně než voynichské r/l) a je nesen
   jedním slovem; voynichské r/l přežívá minimální páry
   (or vs. ol TVD 0,412; ar vs. al 0,450; chor vs. chol 0,379).
   Pro Cgm minimální páry netestovány — to je otevřený bod:
   zda by kontrast n/m přežil při kontrolované identitě zbytku
   slova (např. "dem" vs. "den" se liší i jinak než koncovkou,
   takže čistý minimální pár tu není; vhodnější by bylo
   vyloučení TOP slov z obou skupin a přepočet).
   Macron-vs-sup-s (TVD 0,208) je pod voynichským r/l
   a navíc statisticky neprůkazný proti permutaci.

## 5. Co z toho plyne pro další práci

1. **Opravit popisy rozsahu Cgm 38** ve všech zprávách a v katalogu:
   "009ra–013ra, 5 folií, 17 sloupců, 693 řádků" místo "17 folií";
   held-out split je podle sloupců. Stará JSON pole (`"n_folios": 17`)
   ponechat jako historický záznam a opravu zapsat sem, ne přepisovat.
2. **Primární dělení Currier A/B = IVTFF `$L` podle stránky.**
   Staré rozsahové dělení je aproximace; čísla se přepočtem
   téměř nemění, takže dosavadní závěry stojí, ale nové testy
   mají používat `$L` (a nezařazené stránky držet stranou).
3. **Folio 51 zapsat jako otevřenou anomálii** (markery B-like,
   literatura jednotně A, malé n). Folio 57 nebrat jako anomálii
   (artefakt míchání 57r/57v).
4. **Pro Cgm 38: kontrasty písmen testovat s kontrolou identity
   slova** (vyloučení TOP slov, případně minimální páry) — jinak
   nelze odlišit efekt koncovky od efektu frekventovaného slova.
   Kontrasty značek (macron vs. sup-s) jsou uzavřené jako
   neprůkazné při tomto n; větší vzorek (bloky 101va/204rb)
   by je mohl rozhodnout lépe, ale ten není k dispozici.
5. **Nesrovnalost "ca. 17 100 WF" v ReF metadatech** zůstává
   otevřená; bylo by třeba zjistit u ReF, co údaj počítá
   (nebo získat bloky 101va a 204rb odjinud, např. bavarikon).

## 6. Omezení (upřímně)

- **Currier A/B je pracovní dělení z literatury, ne fakt
  z rukopisu.** `$L` značky v IVTFF jsou kódováním Currierova
  "jazyka" transkriptory, ne měřením z inkoustu; Reedsova data
  jsou z Currierova počítačového souboru přes D'Imperio.
  Ruka a jazyk jsou různé klasifikace a jejich shoda není důkaz
  téhož.
- **Markery qo-/-dy jsou jen dva ukazatele.** Folio může mít
  B-like -dy a A-like qo- (např. 33v, 34, 46, 48) — markery
  samy o sobě folia nepřeřazují, jen ukazují, kde je dělení
  napjaté.
- **Reedsovo dělení pokrývá jen folia 1–57 a 75–84**
  (133 stran; 18 309 párů bez značky: 57v, 58, 65, 67–73,
  85–86, 87–116); jeho A je čistě herbářová, takže A mezi
  děleními není srovnatelná co do složení. Herbářový řez
  (jen 1–57) má při n = 2 101 nafouknutou baseline.
- **Cgm 38 je pořád jen vzorek 009ra–013ra** (prolog a začátek
  knihy I, próza). Kontrasty koncovek v jiných částech
  *Buch der Natur* mohou vypadat jinak.
- **TVD při malém n je vychýlené nahoru** (macron/sup-s n≈200–400);
  u těchto kontrastů je rozhodující MI proti permutační baseline.
- **Binární MI v (c) používá globální permutační baseline**
  (míchání přes celý vzorek), ne within-folio baseline jako
  v (b) — stejná metoda jako v `test-zkratky-historicke.md`,
  takže čísla jsou srovnatelná s dřívějšími binárními testy,
  ne s MI z (b).

## 7. Soubory

- Zpráva: `~/workspace/voynich/kontrola-dat.md` (tento soubor)
- Skript: `~/workspace/voynich/test_kontrola_dat.py`
  (reprodukovatelný; seed 42, 200 permutací)
- Výsledky: `~/workspace/voynich/kontrola_dat.json`
- Vstupy: `~/workspace/voynich/data/ZL3b-n.txt`,
  `data/IT2a-n.txt`;
  `~/workspace/voynich/data-historicke/F001_dipl.pdf`,
  `F001_anno.pdf` (+ extrahované `.txt`)
- Literatura (web, čteno 10. 12. 2026):
  ReF detaily F001 —
  https://www.linguistics.ruhr-uni-bochum.de/ref/corpus/details.html ;
  Reeds Page Data —
  https://ic.unicamp.br/~stolfi/voynich/Notes/040/reeds-page-data.txt ;
  voynich.nu, Currier A and B —
  http://www.voynich.nu/extra/lang.html ;
  Currier 1976: "Some Notes and Observations", Proceedings of
  a Seminar, 30 November 1976, Washington DC.
- Předchozí zprávy: `srovnani-voynich-cgm38.md` (§2, §4, §8 —
  opraveno zde), `test-zkratky-historicke.md` (§2 — opraven počet
  tokenů 18 444/17 841 → 18 402/17 799), `test-karel-rl.md`,
  `test-dy-qo.md`.
