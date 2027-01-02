# Pravidla výběru — nezávislý historický srovnávací vzorek znaků z Cappelliho katalogu

**Úkol:** issue #21, repo ststastny2-bot/Voynich-v-zkum (zadání Dáši z 2. 1. 2027).
**Zapsáno PŘED výběrem příkladů:** 2. 1. 2027. Pravidla se po výběru zpětně nemění.
**Stav zdroje dat:** oficiální ZIP Ad fontes (cca 50 MB, XLSX + snímky) je nedostupný
— opakované pokusy 2. 1. 2027 (curl 52 prázdná odpověď na obou hostitelích;
prohlížeč v zařízení timeout; Dáša ověřila ERR_HTTP2_PROTOCOL_ERROR).
Finální verze dat a kontrolní součet (SHA-256) jsou proto **neověřené**.
Výběr se opírá o jednotlivé položky oficiálního prohledávatelného katalogu
Cappelli online a o digitální sken stejného německého vydání (Leipzig 1928),
podle doporučení Dáši v #21 (komentář 8305900175). Každá citace je pracovní
a explicitně označená.

## 1. Přípustné zdroje (v tomto pořadí)

1. **Oficiální katalog Cappelli online** (Ad fontes, Curych):
   https://adfontes.uzh.ch/ressourcen/abkuerzungen/cappelli-online
   — záznam musí mít obraz, stranu (Seite), znak (Zeichen) a přepis
   (Transkription). Citovat se smí jen záznam, který byl skutečně otevřen
   a přečten (obraz viděn nebo přepis přečten), ne z paměti ani ze shrnutí.
2. **Digitální sken stejného vydání** (Cappelli, Adriano: *Lexicon
   Abbreviaturarum*, 2. vydání, Leipzig 1928) — k ověření tištěné strany.
3. **Oficiální ZIP export** — nedostupný; verze a SHA-256 neověřené.
   Pokud se později podaří stáhnout, výběr se proti němu zkontroluje
   a případné neshody se zapíší.

## 2. Vyloučené zdroje (nepoužívají se ani jako náhrada)

- Odvozená konverze do StarDictu (github.com/ciceronianus/cappelliStarDict)
  — neověřená, není totožná s původním exportem.
- Cizí filtrovaná odvozenina z repozitáře daniloc/voynich — neznámá
  provenience a datum pořízení; porušila by požadavek na připnutí verze
  přímo z Ad fontes.
- Náhodné snímky z katalogu bez připnutého datasetu a bez záznamu.

## 3. Skupiny a počty (celkem 12–20 příkladů)

- **A — devítkovité tvary: 7–10 příkladů.** Tvar připomínající číslici 9
  (uzavřená smyčka s dolů směřujícím ocáskem, nebo horní háček nad řádkem),
  posouzeno podle obrazu v katalogu, ne podle přepisu. Pokrýt nejméně tři
  různé polohy vůči řádku (nad řádkem / horní index, na řádku, pod řádkem /
  sestupný tah). Polohu brát z pole Position v katalogu nebo z kontextu
  tištěné strany; není-li doložena, zapsat „neznámá", nehádat.
- **B — kontrastní tvary a ligatury: 3–5 příkladů.** Tvary podobné 8 nebo 40,
  jen pokud jsou skutečně doloženy v katalogu, případně jiné ligatury
  užitečné jako kontrast k devítkovitým tvarům.
- **C — podobný vzhled, odlišná doložená funkce: 3–5 příkladů.** Tvar vzhledově
  blízký příkladu ze skupiny A, ale s jinou doloženou expanzí/funkcí
  (např. stejný grafický prvek pro „us" i pro „con", nebo devítkovitý tvar
  s jiným významem podle jazyka či kategorie).

## 4. Co musí mít každý příklad

- Identifikátor záznamu v katalogu (číslo obrazu, např. img_abbr/N.jpg),
  stranu v Cappellim (Seite), znak (Zeichen) a přepis (Transkription)
  přesně podle katalogu, kategorii a jazyk (jsou-li uvedeny), polohu
  vůči řádku, odkaz na záznam.
- Dataci: katalog dataci rukopisu u záznamu neuvádí — zapsat „neznámá",
  pokud není doložena. Vydání je z roku 1928 (2. vydání, Leipzig);
  podkladové rukopisy jsou středověké — znaku se žádná datace nepřiřazuje.
- Výslovné rozlišení: obraz v katalogu je **reprodukce z tištěného vydání**,
  nikoli snímek původního rukopisu. Původní rukopisná provenience je
  neznámá, pokud ji katalog sám neuvádí.

## 5. Co se nesmí

- Nepřiřazovat voynichským znakům latinský význam jen na základě podobnosti.
- Neodhadovat četnosti — katalog není reprezentativní korpus.
- Nedomýšlet chybějící údaje (stranu, polohu, dataci, funkci); chybějící
  údaj = „neznámé".
- Neměnit analyzátor, uzamčené testy i/e ani jejich data.

## 6. Pozitivní a negativní kontroly (návrh, ne závěr)

- **Pozitivní kontrola** (kandidát): dvojice příkladů, které mají stejnou
  doloženou funkci při odlišném tvaru, nebo stejný tvar při doloženě
  odlišné funkci — tj. případ, kde tvarové srovnání má o co se opřít.
- **Negativní kontrola** (kandidát): tvar vzhledově blízký devítkovitému,
  ale s jinou doloženou funkcí, nebo tvar se stejnou funkcí, ale zřetelně
  odlišnou formou — tj. případ, který má tvarové srovnání vyvrátit.
- U každého návrhu uvést kritérium, proč je navržen, a že jde o kandidáta
  pro pozdější slepé obrazové srovnání, ne o hotový závěr.
