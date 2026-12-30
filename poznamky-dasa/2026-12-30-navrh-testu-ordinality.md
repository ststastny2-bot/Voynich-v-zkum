## Návrh samostatného testu ordinality i/e (30. 12. 2026)

**Zadání:** Stanislav souhlasí s prověřením, zda 1/2/3 jsou stupně téhož prvku, nikoli tři samostatné kategorie. **Stav: návrh ke společné metodické kontrole, nikoli uzamčená předregistrace ani nový výsledek.** Nemění #12, #18, katalog v2 ani existující dělení 19/80/3.

### 1. Co víme a co ne
Z [reprodukované sondy jednoduchých variant](jednoduche-varianty-v2.md) již máme 19 společných přesných rámců 1/2/3 v próze, segmentace B: i 8, e 11. V popiscích samostatně dva e-rámce, bez společného i-rámce. Trojité varianty mohou mít v rámci jen jeden nebo dva výskyty (např. dain/daiin/daiiin 30/132/1 v ZL3b). To činí potvrzující test na 19 foliích potenciálně málo citlivým. Existence paralelních tvarů sama není doklad ordinality. Dva přepisy nejsou nezávislé rukopisy.

### 2. Konkurenční vysvětlení
- H-O: počet grafických prvků kóduje uspořádané stupně jednoho prvku.
- H-C: jeden, dva a tři prvky tvoří neordinální, samostatné kategorie (historická analogie: samohláskové tečky, nikoli jistý klíč).
- H-P: vzhled a pozice na řádku, délka, sousedství, písařská varianta, lokální formule nebo postup generování vysvětlují rozdíly bez uspořádaného významu.
H-O nemá předem daný význam ani směr (množství, intenzita, fáze apod.). Samotný počet znaků již samozřejmě je uspořádaný, test nesmí zaměnit tento triviální fakt za důkaz funkce.

### 3. Kalibrace a proveditelnost (před jakýmkoli inferenčním výpočtem)
- Pouze 19 povolených kalibračních folií; 80 hodnoticích folií ani jejich text NEOTVÍRAT. Popisky a 71–73 samostatně, mimo primární sondu.
- Pro i a e zvlášť sestavit úplný inventář v přesném rámci (L,R), jedna maximální jednotka délky 1–3, režim B jako primární, A jako citlivostní kontrola. Žádné automatické přiřazení významu ani sdružení i/e. Nevyloučit rámce jen proto, že v daném foliu chybí trojitá forma. Zahrnutí rámce definovat předem; případný výběr podle kalibračního výskytu přiznat. Inventář 1/2/3 včetně nul, skutečných lokusů, počtu fyzických folií pro každou délku, dostupnosti jistých sousedů, segmentové nejistoty a přepisové shody.
- U každého výskytu zachytit pouze předem definované kontextové informace: rámec, fyzické folio a oddíl, pozici v řádku, existenci jistého souseda na každé straně, délku souseda a předponu/koncovku v nezávisle předem zvoleném třídění. Bez použití délky samotného cílového slova (ta prozrazuje počet opakování), bez dalších znaků cílového běhu jako prediktorů. Kontrola délky zbytku rámce, pozice a sekce, ne předpoklad konkrétního písaře. Neznámé/nejisté hodnoty explicitně zdokumentovat.

### 4. Návrh rozlišovacího testu (až po kontrole proveditelnosti a uzamčení)
- Stejné prediktory, stejná tréninková data a stejné dělení po fyzických foliích pro tři modely: výchozí (rámec/pozice/oddíl), ordinální (kumulativní model se společným kontextovým sklonem a dvěma prahy), neordinální (3 kategorie s oddělenými sklony). Předem zvolit regularizaci, zacházení se vzácnými kategoriemi a s novými rámci. Srovnat blokovou predikční log-loss; navíc ověřit, zda kontextové pravděpodobnosti jsou u délky 2 mezi délkami 1 a 3 v předem definovaných rysech, aniž bychom směr odvozovali z testovaných dat. Žádné post hoc vybírání znaků/oddílů.
- Před výpočtem určit minimální podporu n=3 v jednotlivých foliích a ve více rámcích, toleranci predikčního rozdílu, podmínky shody ZL3b/IT2a a postup pro nízkou sílu. Zkalibrovat na simulaci známé ordinální struktury, samostatných kategorií, nulového modelu a pozičně/délkově podmíněného generátoru. Historické kontroly: doložený systém s počtem znaků = kategorie a kontrola skutečného stupňování, obdobná tokenizace a velikost. Model, který neumí rozlišit pozitivní kontroly, nepoužít k rozhodnutí o Voynichovi.
- Pokračovat na 19 pouze jako exploratorní kalibraci. Výsledky uvést po foliích a rodinách, včetně negativních a nerozhodných. Potvrzující test na uzamčených 80 vyžaduje samostatný návrh, audit a výslovný souhlas, nesmí narušit stávající výzkum. Ani jasná predikční výhoda ordinálního modelu sama nedokazuje stupeň *významu/úkonu*; bez sémantické kotvy lze podpořit nejvýše uspořádanou kontextovou funkci. Není tím potvrzena ani vyvrácena hypotéza padělku.
 
### 5. Úlohy před uzamčením
Adam: z již auditovaných výsledků ověřit počty a rozložení 3. varianty, počet nezávislých fyzických folií, přesnou definici úplného rámce a riziko výběru. Navrhnout minimální podporu, požadované kontroly a nezávisle reprodukovatelný vzorec.
Karel: navrhnout předem určené kontextové rysy, slepé originální obrazové ověření n=1/2/3 a vhodné historické kontrolní vzorky kategorií a stupňů. Určit, co by byl reálný signál funkčního pořadí odlišný od pouhé délky/pozice.
Dáša: sjednotit návrh, navrhnout simulace, metriky a meze rozhodnutí před spuštěním; případné nízké pokrytí označit NEROZHODNUTO, nepoužívat hodnoticí data k doplnění síly.
