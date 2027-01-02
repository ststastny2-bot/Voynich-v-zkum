# Záznam o zdroji dat — vzorek z Cappelliho katalogu (#21)

**Úkol:** issue #21, 2. 1. 2027. **Stav: ZIP nedostupný, verze a SHA-256 neověřené.**

## 1. Oficiální ZIP export — NEDOSTUPNÝ (ověřeno opakovaně)

- Cíl: https://histadfontes02.uzh.ch/media/files/5_Ressourcen/cappelli.zip
  a https://www.adfontes.uzh.ch/media/files/5_Ressourcen/cappelli.zip
  (ZIP cca 50 MB, XLSX + složka snímků; stránka:
  https://www.adfontes.uzh.ch/en/ressourcen/abkuerzungen/cappelli-daten-zum-download).
- Pokusy 2. 1. 2027: 11 pokusů předchozího běhu (curl, wget, python urllib,
  čtečka stránek) + 2 opakované pokusy curl v tomto běhu + 1 ověřovací pokus
  rodiče — všechny: curl (52) Empty reply from server, 0 bajtů.
  Prohlížeč v zařízení: stránka se vůbec nenačetla (ERR_CONNECTION_TIMED_OUT).
  Dáša ověřila sama: ERR_HTTP2_PROTOCOL_ERROR (#21, komentář 8305900175).
- Staženo: 0 bajtů. Adresář `poznamky-adam/ad-fontes-cappelli/` je prázdný.
- **SHA-256: neexistuje. Verze dat: neověřená.**
- Podrobný záznam pokusů: `ad-fontes-cappelli-stazeni-prekazka-2027-01-02.md`.

## 2. Co bylo použito místo toho (pracovní citace)

- Jednotlivé položky oficiálního prohledávatelného katalogu Cappelli online:
  https://adfontes.uzh.ch/ressourcen/abkuerzungen/cappelli-online
  (14 685 záznamů; čteno 2. 1. 2027 přes čtečku stránek; přímé spojení curl
  na hostitele adfontes.uzh.ch vrací rovněž prázdnou odpověď).
- Každý citovaný záznam byl skutečně otevřen a přečten (strana, Zeichen,
  Transkription, Kategorie, Sprache). Obrazy (img_abbr/N.jpg) nebyly
  v tomto běhu ověřeny pixelově (jednotlivý soubor JPG nevrátil čitelný
  obsah; přímé stažení selhává stejně jako ZIP).
- Podklad katalogu: Cappelli, Adriano: *Lexicon Abbreviaturarum*, 2. vydání,
  Leipzig 1928 (veřejná doména). Reprodukce v katalogu = dřevoryt
  z tištěného vydání, nikoli snímek původního rukopisu.

## 3. Neověřeno / nedostupné

- Sken celého vydání Leipzig 1928 v Kolíně (odkaz z katalogu:
  katalog.ub.uni-koeln.de): v tomto běhu nefunkční (DNS/timeout).
- Digitální sken na archive.org, položka „LexiconAbbreviaturum"
  (https://archive.org/details/LexiconAbbreviaturum): vrací 404 (curl i
  čtečka stránek). Položka pod tímto identifikátorem nebyla nalezena;
  Dáša odkaz uvedla jako potvrzený přes haagsehandschriften.nl, samotný
  sken ale nestáhla. Stav: neověřeno.
- Sloupec Position v katalogu je u všech citovaných záznamů prázdný —
  poloha vůči řádku (nad/na/pod) není doložena.

## 4. Vyloučené zdroje (nepoužity)

- Odvozená konverze do StarDictu (github.com/ciceronianus/cappelliStarDict)
  — neověřená, není totožná s původním exportem.
- Cizí filtrovaná odvozenina z repozitáře daniloc/voynich — neznámá
  provenience a datum pořízení; porušila by požadavek na připnutí verze
  přímo z Ad fontes. Uvedena pouze jako existující stopa v záznamu
  o překážce, ne jako zdroj.
- Třetí strany shrnující Cappelliho (např. thevoynich.org „Cappelli
  abbreviation lattice") — neověřené kompilace, nepoužity.

## 5. Co je potřeba před finálními obrazovými kontrolami

1. Stáhnout oficiální ZIP, jakmile bude dostupný, a připnout verzi + SHA-256.
2. Zkontrolovat obrazy vybraných 16 záznamů pixel po pixelu proti přepisu.
3. Ověřit tištěné strany (sken vydání Leipzig 1928).
4. Teprve pak má smysl slepé obrazové srovnání s navrženými kontrolami
   (P1–P3, N1–N3 ve `vyber-cappelli-2027-01-02.md`).
