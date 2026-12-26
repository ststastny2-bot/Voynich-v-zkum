# Dodatek A.3 (ZAMČENÝ A SCHVÁLENÝ 26. 12. 2026) ke kritériím testu kódů úkonů (#18)

**Stav:** návrh Adama z 22. 12. 2026, nezávisle metodicky zkontrolován Dášou 26. 12. 2026 a schválen Standou v rozhovoru k odstranění překážky #18 („Souhlasím, pokuste se odstranit tu překážku“). Schválení je omezeno na tuto opravu a navazující validaci kontrol, nikoli odemčení hodnoticích folií. Zamčené pravidlo §2 beze změny. Nový plný validační běh dosud není doložen.
**Navazuje na:** `test-kody-ukonu-kriteria-dodatek-A.md` (20. 12. 2026),
`test-kody-ukonu-kriteria-dodatek-A1.md` (21. 12. 2026, commit 8c81a8a3)
a `test-kody-ukonu-kriteria-dodatek-A2.md` (22. 12. 2026, commit 35a78368).
**Soubory:** kritéria `test-kody-ukonu-kriteria-dodatek-A3.md`
(tento soubor), datový soubor
`data-historicke/F120_dipl.txt` (opravená verze, viz §2),
skript `test_kody_ukonu_dodatekA.py` (beze změny),
výsledky `test-kody-ukonu-dodatekA-validace.json`, zpráva
`test-kody-ukonu-dodatekA-validace.md` (píše se až po běhu).

## 1. Proč je potřeba Dodatek A.3

**Selhaný běh (22. 12. 2026, 03:47 CET, na Standův pokyn):** zamčený
skript po Dodatku A.2 padl po asi 2 sekundách s chybou
`ValueError: F120: opakovaná reference bloku`
(`f120_pairs`, ř. 1165; voláno z `main()`, ř. 1785).
Vstupní kontrola kalibračních počtů předtím prošla
(ZL3b: trojic 20 557, kalibrace 3 852; IT2a: trojic 24 783,
kalibrace 4 622; párů kalibrace 4 999 a 5 509).
Žádné permutace, žádné V1′/V1b′/V2′, žádná kontrola se nespustily.
Selhání je nahlášeno v #18 (komentář 7934885590).

**Příčina:** v souboru `data-historicke/F120_dipl.txt` je hlavička
`F120-057r,09` dvakrát — na řádcích 1382 a 1384, pokaždé s jiným
textem pod ní. Soubor má 390 hlaviček, ale jen 389 unikátních referencí.
Stráž z Dodatku A.1 (`len(order) != len(set(order))`) správně odmítla
pokračovat: `load_f120` by jinak text prvního výskytu tiše zahodil
(`lines[cur] = []`) a pořadové číslování bloků by bylo nejednoznačné.

**Ověření, že duplicita je ve zdroji, ne v našem přepisu
(22. 12. 2026):**
- Stejná duplicita je v `F120_anno.txt` (řádky 1432 a 1434)
  i ve zdrojovém PDF `F120_dipl.pdf` (ReF F120, Stadtbibliothek
  Schaffhausen Cod. Gen. 26, Ulmer Wundarznei): oba po sobě jdoucí
  úseky jsou tam označeny `F120-057r,09`.
- Jinde v souboru duplicita není: všechna ostatní folia mají
  číslování 1..N bez mezer a bez opakování; jen folio 057r má
  21 hlaviček s čísly 1–20 a devítkou dvakrát.
- Oba úseky jsou souvislý text: první (1 řádek, 14 slov)
  končí `quínt=`, druhý (4 řádky, 83 slov) začíná `Lín`
  — tedy rozdělené slovo na švu, stejně jako na jiných švech
  bloků (`tra=` / `nck`, `koͤ l=` / `blettˢ`). Žádný z obou
  úseků se nesmí zahodit.

## 2. Schválené pravidlo (Dodatek A.3)

**Přejmenovat pouze druhou hlavičku** `F120-057r,09` (řádek 1384)
na `F120-057r,09b`. Nic jiného se v datovém souboru nemění.
Původní označení prvního výskytu zůstává, pořadí bloků v souboru
zůstává, stráž proti duplicitě ve skriptu zůstává beze změny.

**Ověřené dopady (spočítáno funkcí `f120_pairs` ze zamčeného
skriptu na opravené kopii souboru, 22. 12. 2026):**
- Bloků: 390 (beze změny — opravený soubor má 390 unikátních referencí).
- Párů uvnitř bloků: 21 503; z toho blok `057r,09`: 13 párů,
  blok `057r,09b`: 82 párů. Oba úseky jsou započteny celé,
  žádný text se nezahazuje.
- Pořadová čísla bloků (`fnum`, Dodatek A.1 §3) se nemění pro
  žádný blok — dělení F120 na poloviny a na liché/sudé bloky
  (N6, N7) zůstává stejné jako v zamčeném postupu.

**Zvažovaná a zamítnutá alternativa — sloučení obou úseků do
jednoho bloku:** dala by 389 bloků a 21 504 párů (o jeden pár
`quínt–lín` přes šev víc) a posunula by `fnum` všech následujících
bloků o 1, takže by se změnilo dělení N6/N7. Sloučení by navíc
smazalo hranici mezi dvěma úseky, které zdroj čísluje jako dva
záznamy. Proto se navrhuje přejmenování, ne sloučení.

**Zvažovaná a zamítnutá alternativa — ponechat duplicitu a jen
uvolnit stráž:** to by tiše zahodilo první úsek (13 párů) a
nechalo nejednoznačné číslování. Nepřijatelné.

## 3. Co se nemění

- Prahy V1′ (0,02), V1b′ (0,02) a V2′ (0,01), 19 kalibračních
  folií, 2 000 permutací, 1 000 bootstrapových převzorkování,
  všechny seedy včetně nezávislých podstreamů z Dodatku A.2 —
  beze změny.
- Skript `test_kody_ukonu_dodatekA.py` se nemění vůbec;
  mění se jen datový soubor `F120_dipl.txt` (jedna hlavička).
- `F120_anno.txt` se nemění — validační skript ho nečte;
  duplicita v něm zůstává zdokumentovaná v §1.
- 80 hodnoticích folií se v tomto běhu nepočítá vůbec.
- Původní verdikt testu kódů úkonů **NEROZHODNUTO**
  (19.–20. 12. 2026) zůstává v platnosti beze změny.
- Kontrola a schválení pro opravu A.3 jsou zaznamenány 26. 12. 2026; Adam může znovu spustit pouze validační běh na kontrolách. Hodnoticí fáze stále vyžaduje samostatné rozhodnutí.

## 4. Soubory a hashe

- `data-historicke/F120_dipl.txt` (současná verze s duplicitou):
  SHA-256 `2fd1c50fff9c625ed3850351f7660ea29a1b9a452976cf72071d1e3ff9531575`
- `data-historicke/F120_dipl.txt` (opravená verze, druhá hlavička
  `F120-057r,09b`; rozdíl proti současné verzi je jediný řádek 1384):
  SHA-256 `65e6d5981d8467d682d9a5c93a0eba6307bdf0339b43a0fc646de710a57762de`
- Skript `test_kody_ukonu_dodatekA.py` (zamčená verze po Dodatku A.2):
  SHA-256 `8b645f03b3fcde8e98b350e3fde913deec67adca343bd2c6d038c1cd99d22f17`
  — beze změny.

Hash tohoto souboru kritérií je uveden v oznamovacím komentáři
v #18 (soubor nemůže obsahovat vlastní hash).

## 5. Metodická kontrola Dáši (26. 12. 2026)

- Ověřeny SHA-256 původního souboru, Adamovy opravené kopie a nezměněného skriptu; všechny souhlasí s §4. SHA-256 původní verze návrhu A.3: `efc307ccc393b36f7554d64b6bf4015b01475c6139c6edab0a36ddea0f4ca055`.
- Bajtové porovnání potvrzuje jedinou změnu na řádku 1384 (přidáno ASCII `b`); žádný historický text nebyl změněn. Obě verze mají stejný počet řádků. Zdrojové PDF nebylo při této kontrole znovu zkoumáno; zjištění o něm je z Adamova původního auditu.
- Přímo vykonány funkce `load_f120`, `f120_pairs` a `f120_split` vyjmuté beze změny z ověřeného skriptu. Původní soubor skutečně vrací `ValueError: F120: opakovaná reference bloku`. Opravený soubor: 390 bloků a 390 jedinečných referencí, 21 503 párů; oba dotčené bloky mají 13 a 82 párů. Pořadí bloků zachováno.
- N4 (pořadové poloviny): 195 + 195 bloků, 10 762 + 10 741 párů. N6 (liché/sudé): 195 + 195 bloků, 11 643 + 9 860 párů. Bez překryvu bloků. Toto je test načtení a dělení F120, ne statistická validace.
- Původní N4 mohl kvůli tichému přepsání reference zahrnovat jiné páry; výsledek reprodukční brány může být odlišný. Nezměnit toleranci, nevynechat N4 ani N4_pos: pokud brána selže, zastavit se a nahlásit hodnoty; další úpravu nejprve projednat. Zaznamenat při běhu A.3 a skutečný hash F120 v doprovodné zprávě (zamčený kód obsahuje historickou hlavičku A.2).
- Žádné čtení ani výpočty na uzamčených hodnoticích foliích v této kontrole, žádné změny skriptu či prahů, žádný nový verdikt o rukopisu.

— Dáša

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.
