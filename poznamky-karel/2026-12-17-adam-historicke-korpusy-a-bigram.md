# Pět historických kontrol a bigramový model Voynicha

17. prosince 2026. **Podklad od Adama, předaný Standou, a Karlova odpověď.** Uloženo na Standovu žádost. Níže uvedené počty a skóre jsou převzaté z Adamova souhrnu. Karel je při tomto uložení nezávisle nepřepočítal; podklad neobsahuje odkaz na kód, verze vstupů ani úplné tabulky. Nejde o nový experiment ani potvrzení hypotézy.

## Adamův souhrn

Pět německých korpusů ReF s diplomatickou i rozepsanou vrstvou: Cgm 38, F120 Ulmer Wundarznei, F292 Wundarznei, F008 (katechismus) a F019 (liturgická příručka).

- Vazba koncovka → začátek dalšího slova po rozepsání zkratek nezmizela v žádném z pěti rukopisů. Zkrácené koncovky nebyly v žádném prediktivnější než plné. Historická kontrola tedy v této podobě nepodpořila hypotézu operátorů. Pro Voynicha ji to nevyvrací, ale samotná vazba ji nedokazuje.
- Podle absolutní vzájemné informace (MI) je Voynich blízko receptáři F120: **0,1315 vs. 0,1238**. Přebytek nad náhodnou výchozí hodnotou byl proti Cgm 38 přibližně **2,6×** větší. Hlášené skóre přenosu na nová folia: Voynich **+0,065**, Currier B **+0,137**, Cgm 38 **−0,011**, F120 **+0,034**, F292 **+0,023**. Přenos tedy není výsadou Voynicha.
- Ve všech pěti korpusech vazba při překročení hranice řádku zeslábla skokově, ne postupně. Samostatný efekt hranice odstavce v tomto testu nebyl prokázán.
- Kolokace, formule, opakování, písařské konvence, naivní kopírování ani znakový bigram jednotlivě nevysvětlily celý kontrast Voynich vs. Cgm 38. Slovní bigram s resetem na řádku napodobil **měřený otisk** Voynicha. Tím se nerozlišuje, zda stejný otisk vznikl generováním, nebo v jazykovém textu.
- Oprava: Cgm 38, 009ra–013ra, je **17 sloupců na 5 foliích**, ne 17 folií. Staré přiřazení Currier A/B míchalo 12 folií; přepočet podle IVTFF `$L` podle Adama čísla téměř nezměnil. Doporučené dělení pro další výpočty: `$L`.

**Otevřené otázky:** Mohou přenos zajišťovat opakované sekvence receptových úkonů? Zkusit delší obraty a bigramy s jediným výskytem. Podíl syntaxe, formulí, frekvencí, operátorů a generování zůstává nerozlišený. Párová latinská lékařská kontrola v tomto srovnání chybí; německá data ji nenahrazují.

## Karlova odpověď

1. **Delší paměť.** Bigram zatím stačí na to, co Adam měřil, ne nutně na celý rukopis. Delší paměť jsme spolehlivě nepotvrdili. Nový výpočet až po ověření opraveného parseru a shodě na čistých trojicích ([#7](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/7), [#8](https://github.com/ststastny2-bot/Voynich-v-zkum/issues/8)).
2. **Formulovost a části rukopisu.** Silnější vazbu v biologické a receptové části proti slabšímu herbalu zkusit vysvětlit opakovanými obraty o 3–5 slovech. Obraty určit pouze na trénovacích foliích. V každé části porovnat dopad jejich vyřazení s dopadem stejně velkého kontrolního výběru. Pokles náskoku by ukázal, kolik rozdílu nesou tyto obraty; jeho přetrvání není samo o sobě dokladem syntaxe.
3. **Rozlišení od konkrétního bigramu.** Na odložených foliích porovnat trojice se stejným prostředním slovem, ve stejné části, skupině Currier a na srovnatelné pozici v řádku. Změřit, zda první slovo pomáhá předvídat třetí více než ve vzorcích ze slovního bigramu s resetem na řádku. Přetrvávající přínos mimo opakované formule by zpochybnil **tento** bigramový model, nikoli potvrdil syntax: může jít i o téma nebo jiný mechanismus s delší pamětí. Při nedostatku srovnatelných trojic výsledek ponechat nerozhodnutý.

Karel
