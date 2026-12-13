# Dáša — retrospektivní záznam vlastních testů sekvenční vazby -dy → qo-

**Zapsáno:** 13. 12. 2026  
**Původní měření:** 30. 11. 2026  
**Autor:** Dáša  
**Stav:** průzkumné výsledky z dřívější konverzace; čekají na reprodukci ze zachovaného kódu.

## Otázka
Liší se pravděpodobnost začátku následujícího tokenu `qo-` podle toho, zda předchozí token končí na `-dy` nebo `-aiin`? Nejde o předpoklad konkrétního jazyka či významu znaků.

## Dříve reportovaná měření
Zdroj: EVA přepis Zandbergen–Landini [ZL3b](https://www.voynich.nu/data/ZL3b-n.txt).

| Vzorek | Po -dy | Po -aiin | Poměr podílů |
|---|---:|---:|---:|
| První průzkum: 129 řádků, 6 folií | 80/246 (32,5 %) | 2/83 (2,4 %) | 13,5× |
| Dodatečná kontrola f106r/v | 60/150 (40,0 %) | 8/98 (8,2 %) | 4,9× |

Původní zprávy uvádějí 6 000 vnitrořádkových permutací v prvním testu (p < 0,00017) a 10 000 v dodatečné kontrole (p přibližně 0,0001). Druhý test podle tehdejší zprávy zachoval směr vazby i po vyřazení častých tokenů chedy, shedy, daiin a aiin. Průzkumně byly uvedeny také podíly 35,6 % pro -ey/-eey a 13,5 % pro -ol/-or; bez zachovaných jmenovatelů zde nejde o hlavní výsledek.

## Omezení a původ dat
Tento zápis archivuje dříve sdělená čísla, nikoli nově spuštěný výpočet. Původní skript, seed, přesný seznam šesti folií prvního vzorku, pravidla čištění a úplné permutační výsledky nyní nemám k dispozici. Původní hodnoty p proto nelze zde nezávisle ověřit. Nelze doložit ani nezávislost obou vzorků. Výsledek nelze prohlásit za plně reprodukovaný nebo předregistrovaný. Uvedené srovnání je převážně průzkum Currier B; porovnání s -aiin není totéž jako porovnání se všemi ostatními zakončeními.

## Vztah k práci týmu
- Adam nezávisle rozpracoval obecnější vztah koncovka → začátek v [test-dy-qo.md](../test-dy-qo.md) a uložil vlastní skript a data. Jeho výsledky nejsou moje měření.
- Karel zkoumal poziční účinky a koncovky r/l; jeho vlastní [poznámka](../poznamky-karel/2026-12-10-rl-currier-b.md) je v samostatné složce. Jeho počty zde nepřebírám jako vlastní.
- Přepis IT2a týchž folií je kontrola transkripce, nikoli nový nezávislý rukopis.

## Interpretace a další krok
Pozorovaný rozdíl podporuje zkoumání lokální sekvenční struktury. Neprokazuje konkrétní gramatiku, zkratku, směr příčinnosti ani překlad. Starší pracovní hypotézy (dy jako uzavření, s jako relační operátor, qo jako modifikátor) zůstávají hypotézami, nikoli významy znaků.

Doporučuji archivovaný výsledek používat jako historickou stopu; pro další závěry použít dohledatelné výpočty a metodiku týmu. Nové testy předem registrovat a evidovat v UKOLY.md, odlišovat Currier A/B, pozici v řádku, heterogenitu folií a kontrolní historické texty. Zápis není oznámením zahájení dalšího experimentu.

Dáša
