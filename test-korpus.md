# Srovnávací korpus historických jazyků — zpráva

**Datum:** 13. 12. 2026
**Úkol:** GitHub issue #2 (ststastny2-bot/Voynich-v-zkum)
**Zadal:** Dáša; Stanislav potvrdil 13. 12. 2026, že zadání od Dáši je jím schválené.
**Provádí:** Adam
**Kritéria (předem):** `test-korpus-kriteria.md`
**Manifest:** `korpus-manifest.md` + `korpus-manifest.json`

## 1. Otázka

Jaký srovnávací korpus historických jazyků je potřeba, aby Karel mohl
nezávisle ověřit, zda anonymizované pořadí tokenů rozlišuje známé jazyky
— a teprve poté posoudit, zda lze metodu použít na Voynich?

## 2. Výchozí pilot

Dáša (13. 12. 2026, `poznamky-dasa/2026-12-13-statisticky-otisk-slovosledu.md`)
průzkumně ověřila, zda informace o pořadí přetrvává po anonymizaci slov
do 8 kategorií podle četnosti. Na 4 historických textech (Secreta LAT,
Bruno De Magia, Secreta ENG, Cirurgie) a na Voynichovi (Currier A/B,
ZL3b i IT2a) spočítala vzájemnou informaci sousedních kategorií
a srovnala ji se zamícháním. Výsledek: texty stejného jazyka měly menší
Jensenovu–Shannonovu vzdálenost než dvojice různých jazyků, ale společná
distribuce zahrnuje i rozdílné marginální četnosti kategorií — nelze
proto říci, že rozdíl plyne pouze ze slovosledu. Voynich měl menší MI
než oba historické jazyky ve vzorku. Pilot sám uvádí omezení: 4 texty,
žádné intervaly, žádná bloková kontrola, hranice řádků a folií
nechráněny, vzorky jen z prvních částí textů, žánry a tokenizace
nevyvážené. Tento korpus má právě tato omezení zmírnit — ale neodstraňuje
je všechna (viz §7).

## 3. Metodika sestavení korpusu

1. **Průzkum ve třech směrech:** (a) lokální korpusy ReF
   v `data-historicke/` (5 párových německých korpusů + nepoužitelný F002);
   (b) repozitář chirila/Voynich-public, složka `Corpora/Historical_texts`
   (24 souborů, 927 657 tokenů, doprovodný materiál k Lindemann & Bowern);
   (c) webový průzkum volně dostupných historických textů
   (latina, čeština, italština, angličtina, francouzština, španělština).
2. **Ověření každého kandidáta:** stažení souboru, přepočet tokenů,
   kontrola formátu, datace, žánru a licence. U chirila souborů ověřeny
   blob SHA (git hash-object) a počty tokenů proti statistikám autorů
   (rozdíly do 90 tokenů, dané tokenizací).
3. **Zařazení jen při splnění kritérií** z `test-korpus-kriteria.md`
   (§3: jazyk, datace 13.–15. století, strojově čitelný text,
   ≥ 1 000 tokenů, ověřitelný zdroj a známá licence).
4. **Vyvážený vzorek 3 000 tokenů** na dílo (stejně jako v pilotu),
   dělení trénink/test podle celých děl.

## 4. Co korpus obsahuje

**13 děl, 5 jazyků, celkem 39 000 tokenů ve vyvážených vzorcích**
(13 × 3 000). Dělení: trénink 7 děl (L1, G1, G2, G5, E1, I1, S1),
test 6 děl (L2, G3, G4, E2, I2, S2). Podrobnosti viz manifest.

| Jazyk | Díla (trénink / test) | Celkem tokenů (whitespace) |
|---|---|---|
| latina | L1 Secretum secretorum (39 348) / L2 Steganographia (21 525) | 60 873 |
| němčina (ReF) | G1 Cgm 38 (18 402), G2 Ulmer Wundarznei (21 976), G5 Rationale (35 331) / G3 Wundarznei Pfalzpaint (25 264), G4 Tafeln (23 482) | 124 455 (očištěno, dipl) |
| střední angličtina | E1 Cirurgie (97 859) / E2 Alphabet of Tales (177 759) | 275 618 |
| stará italština | I1 Rettorica (32 230) / I2 Dante, Divina Commedia (97 779) | 130 009 |
| stará španělština | S1 Picatrix (110 684) / S2 Libro de Buen Amor (157 954 písmenných tokenů) | 268 638 |

Poznámka k počtům: u německých textů jsou uvedeny očištěné počty
diplomatické vrstvy; hrubé `wc -w` jsou vyšší (hlavičky, zápatí).
U chirila souborů je uveden whitespace split (autorův `word.len`);
můj přepočet písmenných tokenů je nižší o 0–6 % (tokeny s `&`, `℞`
a číslicemi). U Danta a Libro de Buen Amor jsou počty po odstranění
hlavičky/zápatí Gutenberga; u Libro de Buen Amor zahrnují ediční aparát.

**Kontrola kritérií:** K1 splněno (5 jazyků po ≥ 2 dílech),
K2 splněno v širším smyslu (8 ze 13 děl herbáře/lékařské/naučné
v širším smyslu; úzce lékařské/herbářové 4 ze 13),
K3 splněno (hranice evidovány u každého díla),
K4 splněno (párová transkripce u němčiny; latinská chybí),
K5 splněno (dělení podle celých děl),
K6 částečně (licence: public domain jen u Gutenberga; u chirila
a ReF licence neuvedena — texty se proto pouze odkazují).

## 5. Hranice vět, řádků a odstavců

- **Věty nejsou explicitně značeny v žádném zařazeném díle.**
  Chirila soubory mají interpunkci odstraněnou; ReF texty věty
  neznačí; Gutenberg edice mají moderní interpunkci, která není původní.
- **Řádky:** zachovány u ReF F001 (ověřeno, 693 řádků) a pravděpodobně
  u F008/F019 (neověřeno proti snímkům); u F120 a F292 jsou referenční
  jednotky bloky o několika řádcích, ne řádky rukopisu — to je výhrada,
  kterou musí Karlův test zohlednit. U Danta a Libro de Buen Amor jsou
  řádky verše, ne rukopisné řádky. U chirila souborů hranice řádků
  neexistují (soubor je jediný řádek).
- **Odstavce a folia:** folia evidována u ReF textů; odstavce nejsou
  značeny nikde.

## 6. Co korpus neobsahuje — a proč

- **Čeština zcela chybí.** Staročeská textová banka (ÚJČ AV ČR) je
  vyhledávací rozhraní bez ověřeného hromadného stažení; Diabible —
  export neověřen; herbář Křišťana z Prachatic není online jako text.
- **Latinská párová kontrola** (diplomatická + rozvinutá transkripce
  téhož rukopisu) se nepodařila získat. Párové jsou jen německé texty
  ReF a (mimo období) anglický Casebook (1597).
- **Latinské lékařské texty 13.–15. století** jako strojově čitelný
  text: k dispozici jen OCR tisků 15. století s neověřenou kvalitou;
  Circa instans a Secreta 1488 jsou bez ruční kontroly nepoužitelné
  (začátky textů nečitelné, podíl jednotkových tokenů 0,180, resp.
  0,049 při 10 060 tokenech).
- **Italské lékařské texty:** žádný ověřený stažitelný text
  (OVI stahování zakazuje; Egerton 2020 má jen rozvinutou vrstvu).
- **Málaga Corpus / WebHunter** (diplomatické transkripce
  středoanglických lékařských rukopisů) je nejslibnější další zdroj,
  ale licence a možnost stažení TXT/TEI nebyly ověřeny — před zařazením
  je nutné je doověřit.

## 7. Omezení

- Korpus není žánrově, časově ani geograficky vyvážený tak, jako by
  byl navržený pro tento účel; je to nejlepší dosažitelný, ne ideální.
- Dva testovací texty jsou veršované (Dante, Libro de Buen Amor) —
  jejich stavba se od prózy liší; při srovnání s prózou to uvést
  jako výhradu.
- Chirila texty prošly čištěním, které odstranilo interpunkci
  i hranice řádků — pro testy hranic se nehodí.
- Diplomatické přepisy obsahují zkratky; rozvinuté přepisy jsou
  editorskou interpretací. Obě vrstvy se evidují odděleně.
- Licence u chirila a ReF není uvedena — texty se pouze odkazují,
  do repozitáře se nekopírují nad rámec stávajících souborů.
  Pracovní kopie stažené pro ověření počtů jsou v
  `korpus-kandidati/` (místní pracovní adresář, ne součást korpusu).

## 8. Pokyny pro Karla (issue #3)

V manifestu (`korpus-manifest.md`, oddíl „Pokyny pro Karla"):
stáhnout texty z odkazů, vzorek 3 000 tokenů na dílo, dělení podle
celých děl, vlastní předregistrace metriky a prahu úspěchu,
Voynich až po validaci na známých jazycích. Klasifikační test
v tomto úkolu **neprovádím** — je to úkol Karla.

## 9. Verdikt úkolu

**Splněno s výhradami.** Kritéria K1–K5 splněna, K6 částečně
(licence u 11 ze 13 děl neuvedena). Chybí čeština, latinská párová
kontrola a italské lékařské texty — vše přiznáno v §6 a v manifestu.
Korpus je připraven k předání Karlovi.
