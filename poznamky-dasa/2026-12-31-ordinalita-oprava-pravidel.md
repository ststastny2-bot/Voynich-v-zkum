# Oprava pravidel syntetické kontroly i/e – revize 2

Datum: 31. 12. 2026. Účel: funkčně opravit pravidla a sjednotit kontrolní nastavení. Nejde o uzamčenou předregistraci ani o výsledek na rukopisu.

## Co se mění

Tato revize nahrazuje pro další syntetické ověřování pravidla směru a nedostatečné podpory z návrhu 30. 12. Původní návrh, pilot a jeho výsledky zůstávají dochovány jako historický stav. Čísla 44 % a 66 % z něj nejsou silou zde opraveného postupu.

| Oblast | Opravené pravidlo |
|---|---|
| Směr | Jediný společný směr ve všech třech pozicích, zvolený jednou pro celý kontrast. |
| Pozice | První fyzický slot řádku, vnitřní sloty, poslední fyzický slot. Jednoslovný řádek se eviduje zvlášť a nezahrnuje do tohoto kontrastu. Nejisté sloty se před určováním pozice neodstraňují. |
| Podpora | Ve všech třech předem určených pozicích musí existovat alespoň jeden použitelný výskyt každé délky 1/2/3. To je pouze podmínka vypočitatelnosti, nikoli dostatečné statistické síly. |
| Chybějící podpora | NEROZHODNUTO s důvodem MISSING_SUPPORT; statistika i p jsou chybějící, nikoli nula. Neúplná pozice se nesmí tiše přeskočit. |
| Permutace | 999; délky se přeskupují pouze uvnitř buňky rámec × pozice × umělé fyzické folio. |
| Degenerace | Žádná informativní buňka nebo konstantní simulovaná permutační nula vede k NEROZHODNUTO a konkrétnímu důvodu. |
| Práh | p ≤ 0,01; korekce (1 + počet překročení)/(1 + 999), včetně shodných hodnot. |
| Přepisy | Samostatné výsledky; společná podpora jen při splnění podmínek obou přepisů a shodném směru. Žádné násobení ani průměrování p a žádný předpoklad nezávislosti přepisů. |
| Interpretace | Vysoké p nebo chybějící společný trend neprokazují nepřítomnost stupňování. Revize používá NEROZHODNUTO s uvedením důvodu. |

## Přesná statistika

Pro každou pozici s a délku k je p(s,k) podíl syntetického binárního rysu X = 1. Sestaví se šest přírůstků:

- p(s,2) − p(s,1),
- p(s,3) − p(s,2),

pro s = začátek, vnitřek a konec. Označme jejich seznam D. Potom:

`T_common = max(min(D), min(-D))`.

Kladná hodnota znamená, že všech šest přírůstků je kladných nebo všech šest záporných. Opačné směry mezi pozicemi kladné skóre nedostanou. Nulový přírůstek nesplňuje požadavek přísného společného trendu. Tato konzervativní definice mění primární statistiku a musí mít vlastní kalibraci; vážený průměr původního T_mono se nepřebírá.

Stejná statistika včetně globální volby směru se používá ve všech permutacích. Volba směru je tak zahrnuta do permutační kalibrace. Počty délek v pozicích jsou při přeskupování zachovány, takže se podmínka vypočitatelnosti mezi permutacemi nemění.

## Výstup a společný verdikt

Každý samostatný výstup uvádí tabulku počtů a podílů, chybějící pozice, počet vyřazených jednoslovných řádků, směr, statistiku, počet informativních permutačních buněk, rozsah permutačních hodnot, p a důvod verdiktu.

PODPORA_SPOLECNEHO_TRENDU vyžaduje úplnou podporu, nedegradovanou permutační nulu, společný nenulový směr a p ≤ 0,01. Pro spojení přepisů musí takto projít oba a mít shodný směr. Výstup znamená podporu syntetického kontrastu; samotný nepředstavuje důkaz významové ordinality.

Jinak se vrací NEROZHODNUTO s důvodem: nedostatek podpory, nemožnost informativního přeskupení, degenerovaná nula, chybějící společný přísný trend, nezískaná podpora při daném prahu nebo nesplněná shoda přepisů. Hodnota p, je-li vypočitatelná, se přesto uchová jako diagnostika.

## Implementace a ověření

- `ordinalita-pravidla-v2.py`: samostatný modul a demonstrace na vyvážených umělých datech, nikoli čtečka rukopisu.
- `test-ordinalita-pravidla-v2.py`: regresní kontroly směru, kategorií, chybějící podpory, permutací, přepisové shody a poloh.
- `ordinalita-pravidla-v2-demonstrace.json`: skutečný výstup lokální demonstrace s 999 permutacemi. Neobsahuje odhad síly ani falešné pozitivity.

Příkazy z kořene repozitáře:

```bash
python poznamky-dasa/test-ordinalita-pravidla-v2.py
python poznamky-dasa/ordinalita-pravidla-v2.py
```

## Co tato oprava zatím neopravňuje tvrdit

Funkční kontroly a několik ukázkových permutačních běhů nejsou statistická validace. Demonstrace je záměrně vyvážený umělý příklad a nepoužívá ani nenavyšuje skutečné kalibrační počty rukopisu. Závislost pozorování uvnitř reálných folií a oprávněnost jejich přeskupování tím nejsou doloženy.

Před novým potvrzujícím testem stále chybí:

1. předem zvolený konkrétní rys X a pravidla nejistého či chybějícího kontextu;
2. Monte Carlo validace přesného postupu na oddělených designech obou přepisů, s předem stanoveným počtem opakování, seedy a intervaly nejistoty;
3. pozitivní, nulové, neordinální, poziční a foliově shlukované kontroly, včetně opačných směrů a nízké podpory;
4. síla alespoň 80 % pro předem zvolený efekt a předem sjednocená brána falešné pozitivity; žádná z těchto bran se zde neoznačuje za splněnou;
5. jednoznačné rozlišení podpory v každém přepisu zvlášť od podpory týchž společných rámců, obrazové a historické kontroly;
6. samostatné posouzení nového hodnoticího protokolu a nezávislosti jeho dat; 80 folií už využil test #18 a nelze je automaticky prohlásit za nezávislá data pro nový test.

Původní #12, #18, dělení folií ani jejich zámky se touto opravou nemění. Žádný nový výpočet nad textem hodnoticích folií ani změna významu znaků se neprovádí.

## Podklady

- [Původní návrh kritéria a pilot, commit 537bb089](https://github.com/ststastny2-bot/Voynich-v-zkum/commit/537bb0898a6bd5c77e766393f0906ce8ea008b06)
- [Audit proveditelnosti, commit 6fbdd69f](https://github.com/ststastny2-bot/Voynich-v-zkum/commit/6fbdd69ffa7c703a05bafa62289f88fb13499deb)
- [Oprava odkazu na v2, commit 06d84d98](https://github.com/ststastny2-bot/Voynich-v-zkum/commit/06d84d983c78fa79bae602aa93e6f92a098aaff0)
