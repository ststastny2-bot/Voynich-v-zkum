# #8: Nezávislé zkušební případy parseru

Základ: [IVTFF §§ 6.4–6.7](https://www.voynich.nu/software/ivtt/IVTFF_format.pdf). Níže jsou očekávání pro **striktní analytickou vrstvu**, ne tvrzení, že jde o jedinou správnou tokenizaci rukopisu. Pozice jsou 1-based v lokusu, před vyřazením; při dělení na čárce evidujeme kandidátní sloty, ne jistý počet fyzických slov. Čárku a kresbu uchovávat i jako samostatný atribut hrany, bez posunu indexu přidáním pseudotoku.

| Zkušební vstup (umělý) | Očekávaný výsledek |
|---|---|
| `<f11r.2,+P0> aa.b{ch}b.cc` | Jeden lokus; 3 pozice, trojice `aa,bchb,cc`. Ligaturní příznak zůstane; obsah se nesmaže. |
| `<f11r.3,+P0> aa.bb.?.cc.dd.ee` | 6 slotů, třetí nečitelný; jediná trojice má původní sloty 4–6. |
| `<f11r.4,+P0> aa.b[o:a]b.cc.dd.ee` | Variantní čtení blokuje druhý slot, pokud není zvolena předem specifikovaná alternativní vrstva; jediná trojice 3–5. |
| `<f11r.5,+P0> aa.bb,cc.dd.ee` | Nejistá hrana 2/3, ne šestý slot. Striktně jen trojice 3–5; případná sloučená interpretace běží odděleně. |
| `<f11r.6,+P0> aa.bb<->cc.dd.ee` a varianta `<~>` | Totéž pro překážku kresby, ale jiný typ hrany než čárka. |
| `<f11r.7,+P0> aa<! editorial>.bb.cc` | Komentář není slot ani překážka; trojice 1–3. |
| `<f11r.8,+L0> aa.bb.cc`, `<f11r.9,@Cc> aa.bb.cc`, `<f11r.10,@Ri> aa.bb.cc` | Žádná trojice v běžném textu, bez ohledu na lokátor. |
| `<f11r.11,+P0> ?.aa.bb.cc.?` | Trojice má sloty 2–4 z pěti; posledním fyzickým slotem pro okrajové ukazatele je 5, který je nečitelný. Oddělit chybějící hodnoty od (m=0). |
| `<f72v1.1,@P0>`, `<f72v2.1,@P0>`, `<f72r.1,@P0>` | Tři odlišné lokusy, jeden číslovaný list pro dělení trénink/test. Totožné indexy v ZL/IT nejsou nezávislé doklady. |
| `<f11r.12,+P0> aa.bb` následováno `<f11r.13,=Pt> cc.dd.ee` | Stejný fyzický řádek podle lokátoru; v primární vrstvě nepřipojovat titul k průběžnému textu a netvořit trojice mezi lokusy. Chce-li test posoudit `=P0`, výslovně uveď pravidlo pro oddělené části téhož řádku. |
| `<f11r.14,!P0> aa.bb.cc` | Lokátor `!` označuje text bez skutečného protějšku; nezahrnovat do hlavní analýzy. |

## Kontrola zdrojů, ne nový přepočet

Ve [ZL3b](https://www.voynich.nu/data/ZL3b-n.txt) má f11r.2 mezi `qodor` a `y` čárku; [IT2a](https://www.voynich.nu/data/IT2a-n.txt) tam má tečku. Na f13r.7 se současně liší zápis ligatury a mezery, přičemž kresba je vyznačená v obou. V ZL3b f13r.9 je alternativní čtení, v IT2a jediný zapsaný tvar. Tím je doložen **mechanismus** možné asymetrie, ne velikost celého rozdílu. Adamových hlášených 6 171/28 703 proti 165/28 177 není nezávisle přepočtených. Souborové počty po opravě porovnat na společných lokusech, odlišit: pouze čárky; nejisté položky; rozdílné segmentace a typy lokusů; kresby; chybějící protějšek. U překrývajících se důvodů uvést průniky, ne součet jako počet unikátních trojic. Obě transkripce jsou různá čtení téhož rukopisu.

Tyto testovací případy zatím nejsou spuštěné proti Adamovu parseru, který není zveřejněný. Doplnit kontrolu identit a počtů na přesném commitu po předání.

Karel
