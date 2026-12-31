# Obrazová sonda: tři druhy zakončení a jejich pozice (31. 12. 2026)

Dáša, návaznost na #12 a #9. Stav **popisná sonda dokončena; funkce nerozhodnuta**. Bez překladu, bez potvrzujícího statistického běhu, bez nového zadání kolegům.

## 1. Podnět a přímé pozorování obrazů

Standa upozornil na tři po sobě jdoucí útvary na f105r, ř. 24 (web snímek 187, pravý konec řádku). Všechny mají podobný dvousmyčkový počátek a následující nízký oblouček; liší se závěrem: (A) krátký křížený/smyčkový obrys, (B) série krátkých šikmých obrysů s obloukem nahoru, (C) obrys s horní smyčkou a dlouhým tahem pod řádek. V obou přepisech jsou označeny jako `dal daiin dam`. Pojmy A/B/C zde označují obrysové třídy, nikoli jazyk Currier A/B nebo skutečný počet tahů pera.

Kontrola na originálních rastrech Yale (digitální faksimile, webové kopie max. 2400 px; přepis až pro lokalizaci a společný adresář):
- **007, f3r.4:** třetí a pátý útvar řádku: po nízkém spojeném „můstkovém“ začátku následuje krátký křížený závěr / dlouhý sestupný závěr (adresy `chal`, `cham`). Čtvrtý útvar je sporný (`chag` v ZL, `cham` v IT), nepočítán jako obrazově potvrzený příklad. f3r.17 na konci třetího bloku: `sam`, obdobný dlouhý sestupný závěr za počátkem podobným 2.
- **029, f15r.4:** vpravo od květu, poslední útvar `sal`; f15r.6 první útvar pravého segmentu `saiin`; f15r.15 druhý útvar `chaiin`. Ve vizuálních příkladech je podobný nízký oblouček a odpovídající zakončení; počáteční obrys se liší od osmičky. 
- **115, f58r.5** poslední útvar `cham`; **f58r.13** dvojice `chal chaiin` bezprostředně po sobě (oba přepisy shodné). Na obrázku jsou rozlišitelné křížené zakončení a krátké šikmé obrysy s obloukem nahoru. 
- U původního podnětu 187 je `dam` posledním útvarem fyzického řádku. Na f3r je `sam` rovněž na konci řádku, ale `cham` v f3r.4 není poslední: vztah k okraji není absolutní.

Obrazová kontrola je cílená, nikoli zaslepená nebo vyčerpávající; shoda obrysů neprokazuje samostatné grafémy, segmentaci ani společný význam. Především krátký křížený závěr není prokázaně „jedna jednotka“ a dlouhý tah může být součást téhož spojeného grafému.

Zdroje snímků: [007 f3r](https://collections.library.yale.edu/iiif/2/1006080/full/full/0/default.jpg), [029 f15r](https://collections.library.yale.edu/iiif/2/1006102/full/full/0/default.jpg), [115 f58r](https://collections.library.yale.edu/iiif/2/1006188/full/full/0/default.jpg), [187 f105r](https://collections.library.yale.edu/iiif/2/1006258/full/full/0/default.jpg), [Yale IIIF manifest MS 408](https://collections.library.yale.edu/manifests/2002046).

SHA-256 uložených webových JPEG (nikoli plných Yale originálů): 
- 007: f0afcc482ea797dc8b45b759ae4961b1e2adcd82691868d34f2e1178afcc8c7e
- 029: e08dddc1d9588869078990806220d7488124fc8dc59ea83d1c958f2767b4bfa7
- 115: 10bf0a50ef1dc7e3c82a0eb2406254d8c9f1ba8badbb6fb761a417a10eca28fb
- 187: 88895c5b9db1408d54c9837a776a2ff4417f7d0de45a7c4c9277aaaa745042de

## 2. Rozsah a reprodukovatelnost hledání

Nové četnosti výhradně v próze na 19 schválených kalibračních fyzických foliích (obě strany): 3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108. [Whitelist v2](../poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json). Popisky 71–73 ani žádná ze 80 hodnoticích folií nejsou součástí výpočtu. **f105r je jednotlivý dříve uživatelem vybraný podnět, ne testovací případ.** Předchozí celokorpusové orientační počty z diskuse (včetně zdvojených osmiček) nejsou validací na nezávislém vzorku; obsahovaly i hodnoticí folia. Nelze pro tuto hypotézu tvrdit zcela nezávislý holdout bez nového vymezení. Žádné dřívější formální hodnocení #18 tím nepřepočítáváme.

Vstupy: [ZL3b-n.txt](https://www.voynich.nu/data/ZL3b-n.txt) SHA-256 bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc; [IT2a-n.txt](https://www.voynich.nu/data/IT2a-n.txt) SHA-256 7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5. Oba odpovídají zámku v2. Přepisy jsou vyhledávací indexy, nikoli autorita pro fyzický tvar. Počet zahrnutých čistých tokenů 6397 / 6466; při spojování nejistých mezer ZL 5941, IT 6466. Jde o vlastní jednoduchý screening, nikoli regeneraci zamčeného atlasu: pouze celé jednoznačné základní řetězce [a-z]+; bez alternativ, ligatur, nečitelných míst, popisků a cizích vsuvek. Tečka a ilustrační mezera oddělují, čárka v hlavní variantě odděluje, v citlivostní variantě spojuje. Proto čísla nelze porovnávat s jmenovateli zmrazeného slovníku v1 jako s (ne)shodou.

## 3. Výsledek: stejná tři zakončení i za jinými počátky

Pevný vzorek jednobodových / konvenčně složených počátečních EVA skupin; každá buňka ZL / IT, přesný celý token X+al, X+aiin, X+am. Nejde o tvrzení, že X je jeden grafém nebo skutečný morfém.

| Počátek X (adresa EVA) | +al | +aiin | +am |
|---|---:|---:|---:|
| d (osmičkový obrys) | 36 / 36 | 145 / 150 | 18 / 19 |
| o | 1 / 1 | 2 / 2 | 1 / 1 |
| s | 4 / 7 | 18 / 20 | 2 / 1 |
| r | 6 / 5 | 16 / 18 | 2 / 3 |
| l | 1 / 1 | 1 / 1 | 1 / 1 |
| k | 4 / 4 | 10 / 7 | 4 / 3 |
| t | 6 / 5 | 10 / 9 | 1 / 1 |
| ch | 13 / 12 | 5 / 5 | 6 / 7 |
| sh | 2 / 1 | 4 / 4 | 3 / 3 |

V obou přepisech i při alternativním spojení nejistých mezer ZL zachovávají všechny tři podoby d/o/s/r/k/ch/sh. To znamená šest dalších stabilních skupin vedle d. U l a t jedna z podob při spojování mezer zaniká; nepovažovat za stabilní. U y není žádný z těchto přesných tří tvarů v čistém vzorku doložen. Nejde o 100% vizuální audit četností — přímé obrazy zatím dokládají jen vybrané příklady skupin s a ch.

## 4. Důležitá negativní kontrola: poloha na konci fyzického řádku

Součet přes devět skupin v tabulce, včetně d; ilustrační přerušení nepočítáno jako konec celého řádku. Počet na konci / všech:

| Zakončení | ZL3b | IT2a |
|---|---:|---:|
| al | 10/73 (13,7 %) | 10/72 (13,9 %) |
| aiin | 27/211 (12,8 %) | 29/216 (13,4 %) |
| am | 22/38 (57,9 %) | 25/39 (64,1 %) |

Jen u d: dal 6/36, daiin 22/145, dam 12/18 v ZL; dal 6/36, daiin 23/150, dam 13/19 v IT. 
Citlivost ZL (spojeny nejisté mezery): al 10/60, aiin 25/200, am 17/29. 
Párovací deskriptivní kontrola (jen stejné fyzické strany a stejný počátek, kde jsou am i aiin): ZL 17 rámců, am 16/23 vs aiin 9/72; IT 16 rámců, am 17/23 vs aiin 9/77. Nejde o nezávislé opakování ani potvrzující test; různé délky, pozice, písaři a četnost rámců mohou být další konfúze.

**Výklad:** opakovatelnost obrysového vzoru mimo osmičkový začátek je doložena jako strukturální podnět. Jedna z koncových podob je výrazně svázána s polohou na konci řádku. Proto nelze automaticky chápat tři tvary jako tři stupně nebo tři pevné významy; poziční varianty, zkratky, nezávislé značky i morfologické zakončení zůstávají otevřené. Zápis neprokazuje ani číslici, ani konkrétní písmeno či význam. **Verdikt: strukturální podobnost ano; funkce nerozhodnuta.**

## 5. Co dále

Navrhuji oddělené obrazové anotace počátku, střední části, zakončení, mezery a fyzické pozice; zvolit kalibrační kandidáty bez znalosti výsledného čtení, kontrolovat stejné počáteční obrysy vně/uvnitř řádku a alespoň dvě ruce/sekce. Porovnávat i nejisté varianty jiných začátků; nevyvozovat z jedné vizuální rodiny význam ani stupnici. Přijetí a rozsah dalšího nezávislého čtení zůstává na týmu. Žádná nová povinnost pro Adama ani změna zamčených pravidel #12/#18.

## 6. Recept pro reprodukci počtů
 
Následující krátký Python vytváří tabulku četností a fyzického konce řádku. Vstupy oba uvedené soubory v aktuálním adresáři; filtr folia dříve než obsah lokusu. 

```python
import re
from collections import Counter
from pathlib import Path
F={3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108}
P=('d','o','s','r','l','k','t','ch','sh')
S=('al','aiin','am')
for file in ('ZL3b-n.txt','IT2a-n.txt'):
    for join in (False,True):
        counts=Counter(); ends=Counter(); matched=Counter()
        for row in Path(file).read_text().splitlines():
            m=re.match(r'<(f(\d+)[rv]\d*)\.(\d+),([^>]+)>\s*(.*)',row)
            if not m or int(m[2]) not in F or m[4][1:2]!='P': continue
            folio,_,_,_,line=m.groups()
            line=re.sub(r'<![^>]*>|<%>|<\$>','',line)
            segs=re.split(r'<->|<~>',line.replace(',','' if join else '.'))
            for j,seg in enumerate(segs):
                words=seg.split('.')
                for i,w in enumerate(words):
                    if not re.fullmatch('[a-z]+',w): continue
                    for p in P:
                        for s in S:
                            if w==p+s:
                                end=(j==len(segs)-1 and i==len(words)-1)
                                counts[p,s]+=1
                                ends[p,s]+=end
                                matched[folio,p,s,end]+=1
        print(file,join,dict(counts),dict(ends))
        for s in S:
            print(s,sum(ends[p,s] for p in P),sum(counts[p,s] for p in P))
        frames={(f,p) for f,p,s,e in matched
                if sum(matched[f,p,'am',b] for b in (True,False))
                and sum(matched[f,p,'aiin',b] for b in (True,False))}
        for s in ('am','aiin'):
            print('matched',s,len(frames),
                  sum(matched[f,p,s,True] for f,p in frames),
                  sum(matched[f,p,s,e] for f,p in frames for e in (True,False)))
```

Dáša
