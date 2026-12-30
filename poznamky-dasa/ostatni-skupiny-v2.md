# Ostatní zdvojené a ztrojené skupiny — 30. 12. 2026

**#12, popisný doplněk na Standův pokyn.** Pouze již auditované katalogy v2 a schválené slovníky/vrstvy 19 kalibračních folií + 71–73. Žádné otevření obsahu 80 folií, žádné opakování #18 či inferenční test. Získané zdrojové soubory odpovídají známým git blob ID z pin 66313819; před čtením obsahu řádků použita povolená folia. V JS znovu ověřeny počty 5412/6292 jistých tokenů prózy a 611/1119 popisků a počty řádků/vyřazení, shoda četností všech jednoduchých/zdvojených variant proti publikovanému souboru `jednoduche-varianty-v2-frames.tsv`. Výpočty samostatně pro ZL3b/IT2a a segmentace A (doslovný EVA řetězec) a B (složené znaky, pracovní členění). A/B nejsou nezávislé jednotky ani Currierův jazyk.

## Úplný přehled skupin mimo i/e

Počty jednotlivých maximálních běhů ZL3b/IT2a, nikoli unikátní slova:

| skupina | próza A | próza B | popisky A | popisky B | jednoduchá i dvojitá varianta ve shodném rámci v obou přepisech |
|---|---:|---:|---:|---:|---|
| aa | 1/0 | 1/0 | 0/0 | 0/0 | ne; chodal/chodaal jen ZL3b |
| dd | 0/1 | 0/1 | 0/0 | 0/0 | ne; tchdy/tchddy jen IT2a |
| hh | 1/13 | 0/0 | 0/3 | 0/1 | ne; šest rámců s jednoduchou variantou v próze IT2a v A, žádný v B |
| ll | 4/5 | 4/5 | 0/0 | 0/0 | 2 v próze |
| mm | 0/1 | 0/1 | 0/0 | 0/0 | ne; daimm IT2a, jednoduchá varianta nenalezena |
| oo | 11/11 | 11/11 | 0/6 | 0/6 | 6 v próze; popisek oteos/oteoos jen IT2a |
| rr | 0/0 | 0/0 | 0/1 | 0/1 | ne; okeserr IT2a, jednoduchá varianta nenalezena |
| ss | 7/5 | 1/1 | 0/0 | 0/0 | 1 v A (shey/sshey), nikoli v B |
| chch | 0/0 | 2/2 | 0/0 | 0/1 | 2 v próze (B); popisek chs/chchs jen IT2a |

Všech 119 katalogových řádků těchto rodin (včetně překryvu A/B a obou přepisů) má přesně dva prvky. **Žádný maximální běh délky ≥3 mimo i/e se v povoleném vzorku nevyskytuje.** To není důkaz jeho absence v celém rukopisu. Ani nulový počet u konkrétního přepisu neznamená absenci z rukopisu; příčinou může být přepis či výběr tokenů.

## 10 robustnějších dvojic v režimu B

Všechny mají jednoduchou a dvojitou variantu zapsanou v obou přepisech a obě varianty mají alespoň jeden společný lokus (zejména dvojité tvary jsou doloženy stejnými řádky níže). Četnosti jednoduchý/dvojitý běh v příslušném prozaickém slovníku; poslední sloupec znamená alespoň jeden shodný lokus jednoduchého a alespoň jeden shodný lokus dvojitého tvaru v témže oddílu, ne že jsou oba tvary v témže řádku.

| jednotka | jednoduchá / dvojitá | ZL3b | IT2a | společný lokus dvojitého tvaru | společný oddíl |
|---|---|---:|---:|---|---|
| ch | choty / chchoty | 6/1 | 6/1 | f29r.2 | H |
| ch | dchy / dchchy | 3/1 | 3/1 | f17r.8 | H |
| l | lchey / llchey | 10/1 | 8/1 | f108v.52 | R |
| l | ol / oll | 49/2 | 73/2 | f34r.6, f82v.23 | H, B |
| o | cholkeey / choolkeey | 1/1 | 1/1 | f48v.2 | — |
| o | cthor / cthoor | 14/1 | 13/1 | f10r.2 | H |
| o | qor / qoor | 5/1 | 5/1 | f46r.2 | H |
| o | qos / qoos | 1/1 | 1/1 | f29r.4 | H |
| o | shor / shoor | 17/1 | 21/1 | f106v.27 | R |
| o | ycheol / ycheool | 5/1 | 4/1 | f106r.39 | R |

Existuje tedy 10 společných rámců v B, z nich 9 má obě varianty v témže oddílu i na společných lokusech přepisů. K tomu jeden případ ss v doslovném režimu A: shey/sshey (30/1 a 32/1, f24r.17). Ten však v režimu B rozpadá na s + sh; předchozí obrazová kontrola Karla nepotvrdila dva totožné samostatné háčky. Nelze jej počítat za další jistý dvojitý grafém.

## Obrazová návaznost

Karel již doložil např. oo v qoos f29r.4 a ll v oll f34r.6; u chch f17r.8 / f29r.2 jsou dvě podobné kontury pravděpodobné, ale hranice nejisté. U aa, dd, mm a rr je přepis a obrazová identita nejistá (viz #12 komentář 8201507330); u hh část zápisů souvisí s hranicí složených tvarů. V tomto doplňku jsme neposuzovali nové snímky. Skript `ostatni-skupiny-v2.cjs` a TSV `-locs` (851 řádků, vč. sdílených A/B), `-matches` (19 řádků, vč. sdílených A/B) obsahují přesné lokusy jednoduchých a dvojitých variant. Skript reprodukuje vyhledávání a četnosti: `node poznamky-dasa/ostatni-skupiny-v2.cjs . poznamky-dasa`; skutečný výpočet v JS nad konektorem, Node CLI zatím nezávisle neověřen.

## Standova hypotéza (nikoli výklad)

Standa navrhl, že u i/e by 1/2/3 mohly představovat **stupně téhož pojmu**, ilustrativně hustý/hustější/nejhustější; výslovně nejde o překlad. Pozorované řady jsou slučitelné s tímto modelem, stejně jako s různými samostatnými pojmy, grafémovým/minimovým členěním, zkratkami, morfologií a mechanickým pravidlem. #18 neprokázal silný sekvenční predikční signál; dřívější pilot neprokázal pravidelný vzestup pořadí tahů. To samo nevyvrací stupňování (stupně nemusí následovat po sobě), ale nelze je prohlásit za doložené. Doporučení: nejdřív obrazové ověření a oddělená explorační mapa, potom teprve předem vymezený test ordinality oproti neordinálnímu modelu a zkratkovým/pozičním kontrolám; nepřizpůsobovat hypotézu výsledku #18. Ostatní rodiny analyzujeme rovnocenně, ale vzhledem k nízkým počtům bez předstírané statistické síly. Významy zůstávají otevřené; žádný verdikt o padělku.

— Dáša
