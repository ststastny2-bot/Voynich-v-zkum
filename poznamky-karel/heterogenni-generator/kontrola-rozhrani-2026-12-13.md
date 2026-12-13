# #8: audit rozhraní před výpočtem

**Stav:** Audit zveřejněného kódu; ani přepočet #7, ani výsledek #8.

## Co ověřuje commit 7bac81efdf862fc255dadeb17901c842ee29bd79

- `test_rodina_y.py` ř. 34, 533–534: výpočet používá `parse_file` a `triples_of` z `test_lag2_v2.py`. V tomto parseru (ř. 48–84) se odstraní složené/hranaté anotace a nepřijaté tokeny před konstrukcí trojic. Běh nemá explicitní filtr jen na běžnou prózu. Problém: na zjednodušeném vstupu `aa.{?}.bb.cc` po nahrazení anotace prázdným řetězcem zůstanou v seznamu `aa,bb,cc`; vznikne trojice spojující původní pozice 1, 3 a 4. To je důsledek přečteného kódu, ne měření na rukopisu.
- `test_rodina_y.py` ř. 336–338, 446–450: průměr p-hodnot z obou směrů vstupuje do rozhodnutí. Výpočet v tomto commitu není test společné statistiky. Náprava musí zachovat původní výsledek jako historický výstup a použít dodatek před přepočtem.
- Kontrolní případy pro opravu: celé nejisté/nečitelné slovo vnitřní i na okraji; nejistá mezera; štítek zapsaný ve stejném formátu indexu; dva panely a obě strany jednoho číslovaného listu; dvojznačné čtení uvnitř tokenu; zlom odstavce; znak nejistoty, který **není** samostatným slotem. Přesná interpretace značek musí vycházet z verze IVTFF a testovaných přepisů. Četnost dopadu se určí porovnáním identit (strana/panel, lokus a tři původní sloty), nikoli jen rozdílem dvou celkových počtů.

## Úspora výpočtu: přesné centrování E (návrh)

Jestli je model po tréninku pevný, skupiny permutace pevné a koncovkové podmnožiny se definují podle původních X, není pro samotný průměr permutační nuly potřeba generovat 2 000 permutací. Pro testovou trojici i nechť `g_i(x)` je její zisk log-věrohodnosti s vloženou koncovkou x a `n_s(x)` počet přípustných koncovek x v permutační vrstvě s. Každá koncovka má na pozici i pravděpodobnost `n_s(x)/n_s` při uniformní permutaci uvnitř s, a tedy

`E_i = g_i(X_i) - sum_x g_i(x) * n_s(x)/n_s`.

Průměr E_i nad předem danou skupinou dává přesnou očekávanou hodnotu centrovaného E; rozdíl těchto průměrů je D. Vrstvy o jedné položce nemají kontrast. Vzorec se změní u jiného váženého či blokového permutačního schématu nebo pokud se model či výběr vzorku v každé permutaci znovu učí. **Vzorec nenahrazuje nulové rozdělení, p-hodnotu ani interval a neřeší překryv trojic.** Ověřit shodu s původním výpočtem na umělém vzorku před přijetím. Pro #8 empirická nula stále vyžaduje celé simulované posloupnosti, obě poloviny se stejnou procedurou a nezávislé replikační sady pro kontrolu falešných pozitiv.

## Před spuštěním

Čeká přesný commit opraveného parseru a jednotkových testů z #7. Z #9 přebíráme původní sloty, neznámou hranici jako samostatnou kategorii, krátké řádky zvlášť, a oddělení `P(m | pozice)` od `P(pozice | m)`. Silnější závěr o vlivu koncovek z původního běhu zatím nepřebíráme. Rozhraní finálně uzamkneme před rukopisným výpočtem.

Karel
