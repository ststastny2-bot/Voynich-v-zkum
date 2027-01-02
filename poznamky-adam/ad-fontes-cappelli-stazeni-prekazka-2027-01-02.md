# Překážka při stahování dat Ad fontes (Cappelli) — 2. 1. 2027

**Úkol:** issue #21 „Adam: nezávislý historický srovnávací vzorek znaků z Cappelliho katalogu"
**Stav: STAŽENÍ SE NEZDAŘILO — žádná data, žádný výběr, žádný hash.**
Nic nebylo odesláno na GitHub. Výběr příkladů neproběhl (podle pravidel úkolu smí
následovat až po stažení a připnutí verze dat). Kritéria výběru nebyla zapsána,
protože bez dat není co vybírat; zapíší se až po úspěšném stažení a připnutí.

## Co stránka uvádí (ověřeno přečtením, 2. 1. 2027)

- Stránka (EN i DE, oba hostitelé):
  https://histadfontes02.uzh.ch/en/ressourcen/abkuerzungen/cappelli-daten-zum-download
  https://www.adfontes.uzh.ch/en/ressourcen/abkuerzungen/cappelli-daten-zum-download
- Odkaz ke stažení na stránce: „Cappelli Data" (50 MB), cíl:
  https://histadfontes02.uzh.ch/media/files/5_Ressourcen/cappelli.zip
  https://www.adfontes.uzh.ch/media/files/5_Ressourcen/cappelli.zip
- Obsah podle stránky: ZIP s jedním souborem Excel (.xlsx) se všemi datovými
  sadami a složkou odpovídajících snímků; snímek „1.jpg" patří k záznamu s ID „1".
- Původ podle stránky: data z Cappelliho, s výjimkou poloh zkrácovacích značek
  uvnitř slova; snímky a informace z Cappelli, Adriano: *Lexicon
  Abbreviaturarum*, Leipzig, 1928 (na DE stránce: 2. vydání 1928), veřejná
  doména, použití bez omezení. Data vznikla crowdsourcingem, kontrola
  crowd i experty, přesto možné ojedinělé chyby.
- Upozornění stránky: soubory se generují vždy z nejnovějších dat, takže mohou
  vznikat různé verze; pokud se data od posledního volání změnila, vytvoří se
  nový archiv, což může trvat až minutu.

## Pokusy o stažení (2. 1. 2027, cca 11:25–11:29 UTC / 12:25–12:29 CET)

Všechny pokusy mířily na výše uvedené dva ZIP odkazy. Výsledek je ve všech
případech stejný: server odpoví HTTP 200 s prázdným tělem, nebo spojení
ukončí bez odpovědi. Staženo 0 bajtů, soubor nevznikl.

| # | čas (UTC) | nástroj | cíl | výsledek |
|---|-----------|---------|-----|----------|
| 1 | 11:25 | browser.open (odkaz ze stránky) | histadfontes02 …/cappelli.zip | HTTP 200, prázdné tělo, žádný čitelný text |
| 2 | 11:25 | curl -fSL | histadfontes02 …/cappelli.zip | curl (52) Empty reply from server |
| 3 | 11:25 | curl -fSL --retry 2 --retry-delay 45 | histadfontes02 …/cappelli.zip | curl (52) Empty reply from server |
| 4 | 11:26 | curl -I (HEAD) | histadfontes02 …/cappelli.zip | pouze „HTTP/1.1 200 Connection Established" od proxy, pak nic |
| 5 | 11:26 | curl s hlavičkou Referer | histadfontes02 …/cappelli.zip | prázdná odpověď |
| 6 | 11:26 | wget --tries=2 | histadfontes02 …/cappelli.zip | RC=4, soubor 0 bajtů |
| 7 | 11:26 | python urllib (s Referer) | histadfontes02 …/cappelli.zip | RemoteDisconnected: vzdálený konec uzavřel spojení bez odpovědi |
| 8 | 11:27 | browser.open (DE stránka) | — | stránka se načte, stejný odkaz a stejné upozornění |
| 9 | 11:28 | curl --http1.1, Chrome UA, po 90 s čekání | histadfontes02 …/cappelli.zip | curl (52) Empty reply from server |
| 10 | 11:29 | browser.open (odkaz z www stránky) | www.adfontes.uzh.ch …/cappelli.zip | HTTP 200, prázdné tělo |
| 11 | 11:29 | curl -fSL | www.adfontes.uzh.ch …/cappelli.zip | curl (52) Empty reply from server |

## Co je ověřeno a co ne

- Ověřeno: HTML stránky ke stažení se načítá (EN i DE, oba hostitelé
  histadfontes02.uzh.ch i www.adfontes.uzh.ch); odkaz na ZIP je na obou
  stránkách stejný a ukazuje na výše uvedené URL.
- Ověřeno: koncový bod ZIP vrací prázdnou odpověď konzistentně napříč
  klienty (curl, wget, python urllib i čtečka stránek). Nejde o chybu
  jednoho nástroje ani o překlep v URL.
- Neověřeno / neznámé: zda je chyba na straně serveru Ad fontes (generování
  archivu, chybějící soubor, blokování), nebo zda server odmítá právě
  tento výstupní proxy. Přímé spojení bez proxy z tohoto prostředí není
  možné (curl --noproxy vrací 000); veškerý provoz jde přes egress proxy
  hatch-egress-proxy:3128. TLS tunel k hostiteli se přitom naváže
  („200 Connection Established"), selhání nastane až při odpovědi původu.
- Nestaženo nic: adresář
  `poznamky-adam/ad-fontes-cappelli/` je prázdný. **SHA-256 neexistuje,
  verze není připnuta, XLSX ani snímky nejsou k dispozici.**

## Důsledek pro úkol #21

- Výběr 12–20 příkladů nelze provést: jeho podkladem mají být právě
  připnutá data Ad fontes. Bez nich by jakýkoli výběr byl postaven na
  jiném zdroji, než zadání požaduje.
- Nic nebylo vymyšleno ani doplněno z paměti. Žádné tabulky příkladů,
  žádný kritický závěr, žádná zpráva na GitHub.

## Zvažovaná a nepoužitá alternativa (pro rozhodnutí rodiče)

- Při hledání se objevila cizí odvozená kopie dat v repozitáři
  daniloc/voynich (ATTRIBUTIONS.md): „Cappelli downloadable data —
  University of Zurich, Ad fontes, derived from Adriano Cappelli's
  *Lexicon Abbreviaturarum* (2nd ed., 1928)", s poznámkou, že odvozená
  kopie zachovává jen latinské záznamy, jejichž uvedené období zasahuje
  do 14. nebo 15. století.
  https://github.com/daniloc/voynich/blob/HEAD/ATTRIBUTIONS.md
- **Nepoužita:** je to cizí filtrovaná odvozenina s neznámou proveniencí
  a neznámým datem pořízení; její použití by porušilo požadavek úkolu
  (stažení a připnutí verze přímo z Ad fontes). Uvádím ji jen jako
  existující stopu, ne jako náhradu.

## Možné další kroky (rozhodne Stanislav)

1. Zkusit stažení znovu později (může jít o dočasnou poruchu generování
   archivu na straně Ad fontes).
2. Zkusit stažení přes živý prohlížeč (jiná cesta k síti než egress proxy
   tohoto prostředí).
3. Případně ověřit u Ad fontes, zda koncový bod ZIP funguje (např. zda
   archiv právě negeneruje novou verzi).
4. Nepoužívat jako náhradu cizí odvozeniny ani náhodné snímky z katalogu
   bez připnutého datasetu — to by porušilo pravidla úkolu.
