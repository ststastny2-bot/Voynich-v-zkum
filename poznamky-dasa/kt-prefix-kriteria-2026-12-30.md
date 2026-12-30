# Předem stanovená kritéria – asociace l/ol s k/t ve vybrané kombinatorické rodině

**Datum:** 30. 12. 2026. **Zadavatel:** Stanislav. **Provede:** Dáša. **Návaznost:** #12, #18 a první záznam `VYZKUMNY-DENIK.md`; nejde o změnu uzamčeného testu #12/#18.

## Otázka a rozsah
Přetrvá na výlučně povolených kalibračních foliích a ve dvou přepisech z tabulky od Stanislava známá asociace začátků l/ol se středovým k, oproti t? Celou tabulku někdo dříve sestavil nad celým korpusem, tudíž jde o exploratorní kontrolu robustnosti, nikoli slepé potvrzení. Nikdy nečíst ani nezpracovávat obsah 80 hodnoticích folií. Rozšiřující folia 71–73 ani popisky se tohoto testu netýkají.

## Vstupy a metrika
- Whitelist: `poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json`, blob 64cf84c6f4ee2d250ee88f9d6b5535c72a519924; kalibrační folia = 19. Použít ZL3b-n.txt (blob 2a4533ab9bdfa85db9bad602d590978953055df1) a IT2a-n.txt (blob 4d6d3f2537b1f507a257529b49c94af7d6e03446). Kontrolovat SHA-256 vstupů a whitelistu. Bez ladění parseru použít přesná pravidla v katalogu opakovaných skupin v2: prozaické řádky P/P0/Pt, odstranění < % > a < $ > bez mezer (doslovně <%>, <$>), dělení po . nebo <-> nebo <~>, přijmout jen segment [a-z]+. Kontrola celkového počtu jistých tokenů 5412/6292 a 753/752 řádků; pokud nesouhlasí, běh zastavit.
- Přesné celé tokeny: začátky [prázdný, qo, o, y, l, ol] × středy [k,t] × koncovky [ar,or,al,ol,ain,aiin,am,y]. Vyžadovat jednoznačné přiřazení každého tvaru.
- Pro každý přepis zapsat všech 96 buněk, počet pokrytých typů a tokenů, kontingenční tabulku (l/ol proti zbývajícím začátkům × k/t) a poměr šancí OR=(a*d)/(b*c). Dále pro každý fyzický folio × koncovku táž 2×2 tabulka a Mantelův–Haenszelův popisný OR = součet(a*d/n)/součet(b*c/n), jen informativní strata s nenulovým součtem obou řádků a sloupců; počty informativních strat i odlišných folií. Nulový jmenovatel se nezakrývá korekcí, metrika je nedefinovaná. Souhrny jednotlivých předpon a folií. Sekundární robustnost: zvlášť k a t s jednotlivými prefixy, podrobně informativní strata, rozdíly mezi přepisy.
- Popisný práh podpory: v obou přepisech celkový i stratifikovaný OR >= 2, alespoň 5 informativních folií na přepis, a nejméně 5 tokenů l/ol s t v každém přepisu. Opačný robustní výsledek: celkové i stratifikované OR <=1 v obou přepisech při stejných minimálních počtech. Ostatní případy nerozhodnuto. Ani při splnění podpory nejde o potvrzenou hypotézu; neprovádí se p-hodnota ani odhad nezávislosti tokenů.
- Negativní kontrola: ostatní čtyři prefixy v rámci přesně stejné matice; straty kontrolují folio i koncovku, ne další neznámé faktory.
- Bez predikcí významu, bez nového řešení #12/#18 a bez práce s hodnoticími folii. Samostatně uložit skript, JSON a zprávu. Práh se po výpočtu nemění.
