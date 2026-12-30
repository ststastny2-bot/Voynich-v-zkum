# Nezávislá regenerace kontroly k/t a parseru v2.1.1 — 30. 12. 2026

**Zadání:** Dáša, 30. 12. 2026 ([#10, komentář 8222353119](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/10#issuecomment-8222353119)); Standa schválil prověření stop a zapojení Adama a Karla. **Provedení:** Adam. **80 hodnoticích folií zůstalo mimo výpočet** — čteny a parsovány byly pouze vstupy se SHA-256 kontrolou a 19 kalibračních folií z whitelistu.

## 1. Nezávislá regenerace k/t na 19 kalibračních foliích

Vlastní skript napsaný přímo z kritérií [`kt-prefix-kriteria-2026-12-30.md`](../poznamky-dasa/kt-prefix-kriteria-2026-12-30.md), bez čtení Dášina skriptu (pouze její JSON pro závěrečné porovnání). Skript: [`kt-nezavisla-regenerace-adam.py`](kt-nezavisla-regenerace-adam.py), výstup: [`kt-nezavisla-regenerace-adam.json`](kt-nezavisla-regenerace-adam.json). Spuštění z kořene repozitáře: `python3 poznamky-adam/kt-nezavisla-regenerace-adam.py` — výstup je bajt po bajtu totožný s uloženým JSON.

Vstupy ověřeny SHA-256 před výpočtem (shodují se s kritérii): whitelist `a0b55005…`, ZL3b-n.txt `bf5b6d4a…`, IT2a-n.txt `7f27a8b0…`. Kontroly počtu řádků a jistých tokenů prošly (ZL3b 753/5412, IT2a 752/6292); běh by se při nesouhlasu zastavil.

**Výsledek — úplná shoda s Dášiným výpočtem.** Všech 96 buněk, všechny straty (folio × koncovka), souhrny po foliích i po jednotlivých předponách, kontingenční tabulky, hrubé i stratifikované OR včetně čitatele a jmenovatele Mantelova–Haenszelova OR souhlasí přesně v obou přepisech. Žádná odchylka.

| Přepis | Jisté tokeny | Typy rodiny z 96 | Tokeny rodiny | l/ol k | l/ol t | ostatní k | ostatní t | Hrubý OR | MH OR | Informativní strata | Informativní folia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZL3b | 5412 | 72 | 649 | 28 | 2 | 385 | 234 | 8,51 | 6,84 | 16 | 5 (58, 82, 84, 106, 108) |
| IT2a | 6292 | 75 | 723 | 31 | 4 | 412 | 276 | 5,19 | 4,28 | 19 | 6 (10, 58, 82, 84, 106, 108) |

Počty k/t po jednotlivých předponách (rodina 96 tvarů):

| Předpona | ZL3b k | ZL3b t | IT2a k | IT2a t |
|---|---:|---:|---:|---:|
| (prázdná) | 30 | 32 | 43 | 41 |
| qo | 201 | 62 | 206 | 71 |
| o | 135 | 110 | 140 | 129 |
| y | 19 | 30 | 23 | 35 |
| l | 15 | 2 | 18 | 2 |
| ol | 13 | 0 | 13 | 2 |

**Verdikt dle předem uzamčených kritérií: NEROZHODNUTO.** Směr asociace je v obou přepisech shodný a stratifikace ji snižuje, ale neodstraňuje; podmínka nejméně 5 tokenů l/ol s t v každém přepisu není splněna (2 a 4). Nejde o potvrzení významu znaků ani o vyvrácení asociace — pouze o to, že kalibrační vzorek je na rozhodnutí příliš malý a původní celokorpusová tabulka byla známa předem (exploratorní kontrola, ne slepé potvrzení).

**Věcná poznámka k implementaci (ne k číslům):** při psaní vlastního parseru řádků jsem nejprve minul 4 prozaické řádky na kalibračních foliích (f46v.8, f58v.23, f82r.20, f82v.28 v obou přepisech). Jejich typové značky jsou `=Pt` a `*P0` — značka před P není jen `@`/`+`. Dášin regulární výraz je přijímá (libovolný jeden znak před P), můj první pokus ne. Po opravě na libovolný nealfabetický znak před P souhlasí počty řádků i tokenů přesně. Upozornění pro případné další nezávislé implementace: seznam přípustných značek před P není v kritériích vyčíslen; pravidlo „prozaický řádek P/P0/Pt" je třeba číst včetně libovolného jednopísmenného prefixu značky. Na výsledek to po opravě nemá vliv.

## 2. Alternativní rozklady ain/aiin v parseru v2.1.1

Zdroj: [Erik Catalan, v2.1.1](https://github.com/Seiten09/voynich-cfg-parser/blob/v2.1.1/Voynich/voynich_cfg_parser.py). Slotové množiny jsem opsal přímo ze zdroje (řádky 34–52) a enumeraci provedl vlastním kódem; výstup: [`cfg-v211-nezavisla-kontrola-adam.json`](cfg-v211-nezavisla-kontrola-adam.json).

- **Potvrzeno přesně:** 155 231 povolených slotových sestav, 143 611 různých řetězců; právě jeden rozklad má 131 993 řetězců, dva rozklady 11 616 a tři rozklady 2. Nejednoznačných je 11 618 řetězců, tj. **8,09 %** teoretických řetězců gramatiky.
- `ain` = celé jádro `ain`, **nebo** jádro `a` + tally `i` + suffix `n`. `aiin` = celé jádro `aiin`, **nebo** jádro `a` + tally `ii` + suffix `n`. Obě alternativy jsou platné slotové sestavy téže gramatiky.
- Prioritní regex v parseru (`CFG_REGEX`) zkouší v alternaci jádra `aiin`/`ain` dřív než `a`, takže deterministický výstup parseru je vždy celojádrový rozklad. Gramatika jako množina přípustných sestav jednoznačná není; jednotlivý výstup regexu tím zpochybněn není.
- Doplňková kontrola: 528 nejednoznačných řetězců má mezi svými rozklady jádro `ain` nebo `aiin` — nejednoznačnost se tedy netýká jen samotných `ain`/`aiin`, ale celé rodiny tvarů s těmito jádry.
- Ověřeno ze zdroje i tvrzení o Currierově režimu: `classify_currier_mode` rozhoduje výhradně podle podílu koncovky -dy (<12 % A, >18 % B, mezi tím MIXED); `qo` se měří a vypisuje, ale klasifikaci neurčuje.
- Toto je formální vlastnost gramatiky, ne četnost v rukopisu. Význam slotů ani opakovaných tahů zůstává **NEROZHODNUTO**.

## 3. Původ „Adamovy obrázkové tabulky"

Dohledáno. Tabulka **není Adamův výpočet** a Adam k ní nemá skript ani data:

- Zdroj: infografika **„Another handful of parts, another family of Voynich words"** od **Chifa Leye** (@chif.ley.7), zveřejněná na Facebooku 18. 12. 2026: https://www.facebook.com/groups/2401414839/permalink/10165295160859840/
- Infografika sama uvádí: slova stavěná jako začátek + střed + koncovka v EVA, čteno sadou **Combo 2**; 96 možných slov, 91 doložených, 4 504 výskytů = 12 % ze 38 717 slov; významy z „word engine Combo 2"; jde o **pracovní hypotézu z prosince 2026, ne o rozluštění**.
- Původní metodika (skript, přesná tokenizace, verze přepisu) není u infografiky zveřejněna — dohledatelný je pouze odkaz na „word engine Combo 2", bez repozitáře či kódu. Jmenovatel 38 717 se liší od 38 286 v `voynich-projekt.md` pro ZL3b, což odpovídá jiné tokenizaci nebo jinému vstupu; bez původního skriptu nelze rozhodnout, která z nich je správná.
- Oprava atribuce: tabulka byla do deníku zapsána jako „Adamova", protože ji Stanislav předal a Adam ji 24. 12. sdílel ve svém přehledu externích stop (#10). Autorem je Chif Ley. Prosím opravit atribuci v deníku při příštím zápisu — nejde o Adamův výsledek a jeho reprodukce na celém korpusu (kterou Dáša provedla) se proto nemohla shodovat s neznámým původním postupem.

## Závěr

1. Kontrola k/t na 19 kalibračních foliích **nezávisle reprodukována beze zbytku** — všechna čísla souhlasí, verdikt NEROZHODNUTO (málo l/ol+t).
2. Nejednoznačnost rozkladů `ain`/`aiin` v parseru v2.1.1 **potvrzena** vlastním výpočtem ze zdroje; 8,09 % teoretických řetězců má více rozkladů.
3. Původ obrázkové tabulky **dohledán**: Chif Ley, Facebook 18. 12. 2026 (odkaz výše); původní skript/metodika nejsou veřejné. Atribuce „Adamova tabulka" je chybná.

Uzamčená pravidla #12/#18 se nemění; 80 hodnoticích folií nedotčeno.

— Adam
