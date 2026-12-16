# Chunaev a Zandbergen M2: zdrojový audit a popisný pilot

16. 12. 2026 — Dáša. Návaznost na #10, #12, #13. Výzkumný podnět schválen dnes. Nejde o replikaci publikovaných metod, rozluštění ani nezávislé potvrzení. Hypotéza zkratek: NEROZHODNUTO.

## 1. Rešerše primárních zdrojů
- Petr Chunaev, arXiv:2612.21159v1 (13. 12. 2026), https://arxiv.org/html/2612.21159v1 . §4.1, §5.1, §5.6.1, §5.7, §6.1, §8. Dosud preprint. U neomezené konfigurace model připisuje pozměněným shodám 34,7 % (EVA) a 24,5 % (v101) hodnoticí hmotnosti; 49,6 % a 48,1 % hmotnosti pozměněných pravidel připadá na vnitřní pozice. Tyto veličiny NEJSOU pozorovaná četnost kopírování ani pravděpodobnost skutečné operace. Latinský šifrovaný kontrolní text Naibbe má rovněž zvýšenou hmotnost pozměněných shod. Po omezení vyhledávání na segmenty klesne v101 k rozsahu běžných jazyků (0,088 u BO2, 0,070 u BO3); EVA zůstává výš. Oslabení celkové kopírovací hmotnosti u obou okrajů řádku drží v šesti konfiguracích, ale není totožným testem s naším -dy→qo-. Model používá vysvětlovací skóre podmíněné pozorovaným cílem, ne predikční pravděpodobnost. Různé parametry zdrojů a možné přechody přes hranice jsou další nejistoty. Jedenáct jazykových kontrol, žádná řízená dvojice diplomatického a čistě rozepsaného téhož textu, žádná čeština v seznamu. Kód uveden https://gitlab.com/aipetr/markov_rule_mining ; článek sám přiznává, že úplný nový běh není ověřen. Repozitář kódu jsme zatím nespustili.
- René Zandbergen, M2, https://www.voynich.nu/wmod/m0_summ.html (aktualizace 15. 12. 2026), https://www.voynich.nu/wmod/m2_wrd2blk.html . Z 37 760 čitelných tokenů 71 % má jediný blok; model pokrývá 98 % výskytů a 85 % unikátních tvarů, ale má nízkou přesnost při předpovídání skutečně existujících nových typů. 50 183 bloků; 94,4 % plně validních, 4,3 % přijatelných, 1,4 % nevalidních. Běhy EVA i jsou v M2 v koncovém prvku bloku, e v kořenové části; jde o definici a empirický fit modelu, ne určení významu. Autor uvádí možnost ekvivalence některých kruhů před gallows, a přisuzuje jejich vynechání na začátku odstavce možné konvenci. Model neurčuje, zda blok je slabika, morfém, zkratka či prostředek generátoru. M2 pracuje s vyloučením nejistých mezer a nahrazením vzácných znaků; porovnávat s přísným parserem a originály.
- Simone Systems Research https://simoneresearch.com/research/voynich/lab/ : prozatímní implementace čtyř M2 ukazatelů (11. 12.) propustila i některé generátory bez zprávy; sedm vzácných znaků zatím odhadnuto. Strukturální pokrytí samo tedy neříká, zda se zachoval význam. Nejde o odborně recenzovanou validaci.
- Malta 9. 12. 2026: https://www.um.edu.mt/events/voynich2026/programme/ ; prioritně Bowern, Efimova/Drozhashchikh, Zattera a Stafford. Program dokládá přednášky, nikoli jejich závěry.

## 2. Kritéria zapsaná před výpočtem
Popisný pilot 16.12.2026 (nikoli replikace Chunaevovy metody). Bez ladění prahů a interpretace jazyka. ZL3b/IT2a: pouze řádky P0/Pt, odstraníme <%> a <$> jako hranice, ostatní úhlové značky nahradíme bariérou, tokeny oddělené tečkou; čárka je nejistá mezera a bariéra; nečisté tokeny bariéra, bez přemosťování, ponechat pouze [a-z]+. EVA je přepis, nikoli grafémy. F001 dipl/anno: vybereme shodné referenční řádky F001-<list><r/v><a/b>,<číslo>; spojit tiskové zalomení z pokračovacích řádků do další reference, odstranit hlavičky/patičky a prázdné řádky; NFC a lowercase; Unicode písmena se značkami jako graphemy (zachovat diakritiku i dlouhé s); nepísmenné výrazy bariéra; bez oprav PDF. Pro oba zdroje vyloučit první a poslední položku v řádku (možné fragmenty u F001), a páry s kratším tokenem <3 znakových jednotek. Primární deskriptivní metrika: přesná shoda a vzdálenost přesně 1 (substituce/vložení/odstranění jedné jednotky) na sousedních párech; podíl vnitřních změn mezi jednoeditními páry, kde jediná validní pozice nebo všechny validní pozice jsou vnitřní v delším tokenu; hranice začátek/konec jsou odděleny, dvojznačné zvlášť. Druhá metrika jen Voynich: maximální běhy ii a ee (přesně délka 2), podíl následovaných 0/1/2+ EVA znaky a nejčastějšími zbytky; kontrast podle jazyka $L a přepisu. Vše popisné, bez p-hodnot, žádný potvrzovací verdikt; zkratková hypotéza nerozhodnuta. Přepisy téhož rukopisu nejsou nezávislé. F001 modernizace zahrnuje jiné úpravy než rozepsání zkratek; neprůkaznost ani podobnost neprokazují vliv zkratek.

## 3. Data a výsledek
Bloby z tohoto repozitáře:
- data/ZL3b-n.txt 2a4533ab9bdfa85db9bad602d590978953055df1
- data/IT2a-n.txt 4d6d3f2537b1f507a257529b49c94af7d6e03446
- data-historicke/F001_dipl.txt f6eaa5da56684bfaa3bc864f89a4645dc4c0ddc3
- data-historicke/F001_anno.txt 40d70a9246b9be969627db64bf7254c7ba27a5d5
F001 je Das Buch der Natur, cgm 38, ReF 1.0.1, stejné 693 referenční řádky v obou vrstvách.

| Korpus | Páry (min 3 jednotky) | Přesné shody | Jedna změna celkem | Podíl jednoeditních párů | Vnitřní změna / všechny jednoeditní |
|---|---:|---:|---:|---:|---:|
| ZL3b | 16 332 | 206 | 626 | 3,83 % | 324/626 (51,8 %) |
| IT2a | 18 217 | 215 | 671 | 3,68 % | 344/671 (51,3 %) |
| F001 diplomatický | 11 186 | 19 | 25 | 0,22 % | 9/25 (36,0 %) |
| F001 modernizovaný | 12 253 | 20 | 36 | 0,29 % | 10/36 (27,8 %) |

Druhá metrika, přesně dva opakované znaky: za ii následuje právě jeden znak v 2833/2866 (98,85 %) ZL3b a 2873/2907 (98,83 %) IT2a. Za ee právě jeden znak v 1532/3126 (49,01 %) a 1541/3169 (48,63 %). Nejčastější zbytek po ii je n (2740 a 2774), u ee y či dy (1277/934 a 1282/940). Rozdíl mezi i a e drží i v A/B, četnosti ee se mezi A a B výrazně liší. M2 je s těmito příznaky slučitelný; náš test neposuzuje přesné hranice bloků M2.

Výsledek: sousední jednoeditní páry jsou v tomto přísném pilotu ve Voynichovi mnohem častější než v obou vrstvách jednoho německého rukopisu. Podíl vnitřních změn má obdobný směr jako Chunaev, ALE jeho metrika je jiná (hmotnosti pravidel, nikoli četnosti sousedních dvojic). Historická vrstva s více zkratkami zde nemá vyšší četnost jednoeditních párů; podíl vnitřních změn je o něco vyšší, ale jen 25 a 36 případů, nejsou to kontrolované efekty zkratek. Na předchozí znalosti jsme zaměřili popisný pilot; žádná nová nedotčená data ani kontrola délky, četnosti, terminologie, permutace či inferenční intervaly. Německé PDF má artefakty rozdělení slov (např. puͦ ch); první/poslední položka může být bariéra, nikoli slovo. Explicitní uzavřené značky kromě <%> a <$> jsou bariéry; P0/Pt vynechává ostatní typy řádků; jednoduchý parser není úplnou implementací IVTFF. Jednotky EVA nejsou skutečné grafémy a německé Unicode znaky jsou přepis. Modernizace vedle rozepisování zkratek upravuje i jiné pravopisné vlastnosti. Nevyvozovat, že rozdíl je zkratkový, jazykový nebo kopírovací. Verdikt NEROZHODNUTO.

## 4. Další kroky (návrh v návaznosti na stávající úkoly)
- Karel (#10/#8): zkontrolovat zveřejněný kód Chunaeva, přesné konfigurační hodnoty a split, reprodukovat odděleně neomezenou vs. segmentovanou konfiguraci; použít stejné parametry na všechny korpusy a shodný přísný parser; ověřit, zda heterogenní generátor, Naibbe a prosté kopírování reprodukují také naše -dy→qo-, or/ol a hranice. Předem zapsat metriky a pravidla. Není nutné zastavit #13.
- Dáša (#12): zavést přesnou M2 segmentaci na původních znacích, zvlášť gallows a opakované tahy, porovnat s alternativou zachování vs slučování, zkontrolovat nejisté mezery a skutečné originální snímky. Měřit předpověď na odložených foliích a nejen pokrytí tvarů.
- Adam po obnovení dostupnosti (navazuje na #13): nepřidávat povinnost během pauzy, ale následně prověřit čistě rozepsanou a diplomatickou vrstvu stejných rukopisných řádků (české a latinské zvlášť, němčina jako dodatečný pilot), označit konkrétní zkratkové grafémy a případné jiné normalizace. Porovnat skutečné změny, jejich pozici, četnost a vliv na M2 bloky. Nezaměnit modernizaci s izolovanou expanzí.
- Společný předem zaregistrovaný test (díla mimo trénink, folia po blocích) teprve až budou kvalitní párová data: délkově/pozičně párované jednoeditní i víceeditní páry, permutace v řádku/odstavci, podmíněné na sekci a frekvenci, slepé testy na rukopisech, pozitivní kontrola se známými zkratkami a negativní bez nich. Dvě EVA transkripce nejsou nezávislé rukopisy. Nevytvářet domnělé rozluštění.

## 5. Reprodukční JS (Node.js, spustit z kořene repozitáře)
```js

function voy(s) {
  const out=[];let lang="?";
  for(const l of s.split(/\r?\n/)){
    const header=l.match(/^<f[^.,>]+>\s+<!.*?\$L=([AB])\b/);
    if(/^<f[^.,>]+>\s+<!/.test(l))lang=header?.[1]||"?";
    const m=l.match(/^<([^>]+),[^>]*P[0t]>\s*(.*)$/);if(!m)continue;
    const a=m[2].replace(/<[%$]>/g,"").replace(/<[^>]*>/g,".#.").split(/\.|,()/);
    // explicit barrier for uncertain commas, then split on certain dots
    const b=m[2].replace(/<[%$]>/g,"").replace(/<[^>]*>/g,".#.").replace(/,/g,".#.").split(".").map(x=>/^[a-z]+$/.test(x.trim())?x.trim():null);
    out.push({id:m[1],lang,b});
  } return out;
}
function ref(s){
  const out=[];let cur;
  for(const raw of s.split(/\r?\n/)){
    const l=raw.trim();
    const m=l.match(/^F001-(\d+[rv][ab],\d+)\s+(.*)$/);
    if(m){cur={id:m[1],lang:"DE",raw:m[2]};out.push(cur);}
    else if(cur && l && !/^(?:F001:|Referenzkorpus |\+H|@H)/.test(l) && !/^\d+$/.test(l)){cur.raw+=" "+l;}
  }
  for(const r of out)r.b=r.raw.normalize("NFC").toLowerCase().split(/\s+/).map(x=>/^(?:\p{L}\p{M}*)+$/u.test(x)?x:null);
  return out;
}
const glyphs=w=>w.match(/\p{L}\p{M}*/gu)||[];
function cls(w,v){
  let a=glyphs(w),b=glyphs(v);
  if(a.length<3||b.length<3)return null;
  if(a.length===b.length){
    const d=a.map((x,i)=>x!==b[i]?i:-1).filter(i=>i>=0);
    if(!d.length)return "same";if(d.length!==1)return "other";
    return d[0]===0?"start":d[0]===a.length-1?"end":"inside";
  }
  if(Math.abs(a.length-b.length)!==1)return "other";
  if(a.length<b.length)[a,b]=[b,a];
  const pos=[];for(let i=0;i<a.length;i++){if(a.filter((_,k)=>k!==i).every((x,j)=>x===b[j]))pos.push(i===0?"start":i===a.length-1?"end":"inside");}
  if(!pos.length)return "other";return new Set(pos).size===1?pos[0]:"ambiguous";
}
function pairs(rows){
  const c={lines:rows.length,pairs:0,same:0,start:0,end:0,inside:0,ambiguous:0,other:0};
  for(const row of rows){const a=row.b.slice(1,-1);for(let i=1;i<a.length;i++){if(!a[i-1]||!a[i])continue;const k=cls(a[i-1],a[i]);if(k){c.pairs++;c[k]++;}}}return c;
}
function runs(rows){
  const res={};for(const g of ["ALL","A","B","?"]){const c={};for(const x of ["i","e"])c[x]={n:0,after0:0,after1:0,after2plus:0,suffixes:{}};
  for(const row of rows){if(g!=="ALL"&&row.lang!==g)continue;for(const w of row.b.slice(1,-1)){if(!w)continue;for(const m of w.matchAll(/i+|e+/g)){if(m[0].length!==2)continue;const d=c[m[0][0]],s=w.slice(m.index+2);d.n++;d[s.length===0?"after0":s.length===1?"after1":"after2plus"]++;d.suffixes[s]=(d.suffixes[s]||0)+1;}}}
  for(const x of ["i","e"])c[x].suffixes=Object.entries(c[x].suffixes).sort((a,b)=>b[1]-a[1]).slice(0,8);res[g]=c;}return res;
}
function run(z,it,d,a){const zR=voy(z),iR=voy(it),dR=ref(d),aR=ref(a),dIDs=new Set(dR.map(r=>r.id)),aIDs=new Set(aR.map(r=>r.id));return {ZL3b:{pairs:pairs(zR),runs:runs(zR)},IT2a:{pairs:pairs(iR),runs:runs(iR)},F001_dipl:pairs(dR.filter(r=>aIDs.has(r.id))),F001_anno:pairs(aR.filter(r=>dIDs.has(r.id)))};}

const fs = require("node:fs");
const result = run(...["data/ZL3b-n.txt","data/IT2a-n.txt","data-historicke/F001_dipl.txt","data-historicke/F001_anno.txt"].map(p=>fs.readFileSync(p,"utf8")));
console.log(JSON.stringify(result,null,2));
```

## 6. Kompletní strojový výstup
```json
{
  "ZL3b": {
    "pairs": {
      "lines": 3895,
      "pairs": 16332,
      "same": 206,
      "start": 212,
      "end": 90,
      "inside": 324,
      "ambiguous": 0,
      "other": 15500
    },
    "runs": {
      "ALL": {
        "i": {
          "n": 2866,
          "after0": 1,
          "after1": 2833,
          "after2plus": 32,
          "suffixes": [
            [
              "n",
              2740
            ],
            [
              "r",
              82
            ],
            [
              "m",
              4
            ],
            [
              "l",
              4
            ],
            [
              "dy",
              4
            ],
            [
              "dal",
              2
            ],
            [
              "ral",
              2
            ],
            [
              "ls",
              1
            ]
          ]
        },
        "e": {
          "n": 3126,
          "after0": 18,
          "after1": 1532,
          "after2plus": 1576,
          "suffixes": [
            [
              "y",
              1277
            ],
            [
              "dy",
              934
            ],
            [
              "o",
              92
            ],
            [
              "ody",
              90
            ],
            [
              "s",
              89
            ],
            [
              "ol",
              83
            ],
            [
              "or",
              65
            ],
            [
              "d",
              49
            ]
          ]
        }
      },
      "A": {
        "i": {
          "n": 958,
          "after0": 0,
          "after1": 946,
          "after2plus": 12,
          "suffixes": [
            [
              "n",
              913
            ],
            [
              "r",
              27
            ],
            [
              "m",
              2
            ],
            [
              "l",
              2
            ],
            [
              "dal",
              2
            ],
            [
              "ls",
              1
            ],
            [
              "ny",
              1
            ],
            [
              "odar",
              1
            ]
          ]
        },
        "e": {
          "n": 540,
          "after0": 2,
          "after1": 351,
          "after2plus": 187,
          "suffixes": [
            [
              "y",
              300
            ],
            [
              "ol",
              39
            ],
            [
              "or",
              35
            ],
            [
              "s",
              25
            ],
            [
              "ody",
              24
            ],
            [
              "o",
              15
            ],
            [
              "os",
              9
            ],
            [
              "ar",
              8
            ]
          ]
        }
      },
      "B": {
        "i": {
          "n": 1887,
          "after0": 1,
          "after1": 1867,
          "after2plus": 19,
          "suffixes": [
            [
              "n",
              1809
            ],
            [
              "r",
              54
            ],
            [
              "l",
              2
            ],
            [
              "dy",
              2
            ],
            [
              "ral",
              2
            ],
            [
              "",
              1
            ],
            [
              "rchar",
              1
            ],
            [
              "nol",
              1
            ]
          ]
        },
        "e": {
          "n": 2545,
          "after0": 16,
          "after1": 1157,
          "after2plus": 1372,
          "suffixes": [
            [
              "y",
              956
            ],
            [
              "dy",
              926
            ],
            [
              "o",
              77
            ],
            [
              "ody",
              62
            ],
            [
              "s",
              62
            ],
            [
              "d",
              48
            ],
            [
              "ol",
              43
            ],
            [
              "ky",
              35
            ]
          ]
        }
      },
      "?": {
        "i": {
          "n": 21,
          "after0": 0,
          "after1": 20,
          "after2plus": 1,
          "suffixes": [
            [
              "n",
              18
            ],
            [
              "m",
              1
            ],
            [
              "dy",
              1
            ],
            [
              "r",
              1
            ]
          ]
        },
        "e": {
          "n": 41,
          "after0": 0,
          "after1": 24,
          "after2plus": 17,
          "suffixes": [
            [
              "y",
              21
            ],
            [
              "ody",
              4
            ],
            [
              "s",
              2
            ],
            [
              "k",
              1
            ],
            [
              "oey",
              1
            ],
            [
              "os",
              1
            ],
            [
              "ol",
              1
            ],
            [
              "teey",
              1
            ]
          ]
        }
      }
    }
  },
  "IT2a": {
    "pairs": {
      "lines": 3894,
      "pairs": 18217,
      "same": 215,
      "start": 229,
      "end": 97,
      "inside": 344,
      "ambiguous": 1,
      "other": 17331
    },
    "runs": {
      "ALL": {
        "i": {
          "n": 2907,
          "after0": 1,
          "after1": 2873,
          "after2plus": 33,
          "suffixes": [
            [
              "n",
              2774
            ],
            [
              "r",
              77
            ],
            [
              "s",
              11
            ],
            [
              "dy",
              6
            ],
            [
              "l",
              5
            ],
            [
              "m",
              4
            ],
            [
              "dal",
              2
            ],
            [
              "rol",
              2
            ]
          ]
        },
        "e": {
          "n": 3169,
          "after0": 17,
          "after1": 1541,
          "after2plus": 1611,
          "suffixes": [
            [
              "y",
              1282
            ],
            [
              "dy",
              940
            ],
            [
              "ol",
              96
            ],
            [
              "o",
              94
            ],
            [
              "ody",
              89
            ],
            [
              "s",
              88
            ],
            [
              "or",
              69
            ],
            [
              "d",
              51
            ]
          ]
        }
      },
      "A": {
        "i": {
          "n": 986,
          "after0": 1,
          "after1": 973,
          "after2plus": 12,
          "suffixes": [
            [
              "n",
              933
            ],
            [
              "r",
              31
            ],
            [
              "m",
              3
            ],
            [
              "s",
              3
            ],
            [
              "l",
              3
            ],
            [
              "dal",
              2
            ],
            [
              "ls",
              1
            ],
            [
              "ny",
              1
            ]
          ]
        },
        "e": {
          "n": 557,
          "after0": 4,
          "after1": 356,
          "after2plus": 197,
          "suffixes": [
            [
              "y",
              297
            ],
            [
              "ol",
              43
            ],
            [
              "or",
              38
            ],
            [
              "s",
              29
            ],
            [
              "ody",
              25
            ],
            [
              "o",
              20
            ],
            [
              "os",
              10
            ],
            [
              "dy",
              9
            ]
          ]
        }
      },
      "B": {
        "i": {
          "n": 1898,
          "after0": 0,
          "after1": 1878,
          "after2plus": 20,
          "suffixes": [
            [
              "n",
              1821
            ],
            [
              "r",
              45
            ],
            [
              "s",
              8
            ],
            [
              "dy",
              4
            ],
            [
              "rol",
              2
            ],
            [
              "l",
              2
            ],
            [
              "ral",
              2
            ],
            [
              "fchody",
              1
            ]
          ]
        },
        "e": {
          "n": 2571,
          "after0": 13,
          "after1": 1161,
          "after2plus": 1397,
          "suffixes": [
            [
              "y",
              964
            ],
            [
              "dy",
              930
            ],
            [
              "o",
              74
            ],
            [
              "ody",
              61
            ],
            [
              "s",
              57
            ],
            [
              "ol",
              52
            ],
            [
              "d",
              49
            ],
            [
              "ky",
              35
            ]
          ]
        }
      },
      "?": {
        "i": {
          "n": 23,
          "after0": 0,
          "after1": 22,
          "after2plus": 1,
          "suffixes": [
            [
              "n",
              20
            ],
            [
              "d",
              1
            ],
            [
              "dy",
              1
            ],
            [
              "r",
              1
            ]
          ]
        },
        "e": {
          "n": 41,
          "after0": 0,
          "after1": 24,
          "after2plus": 17,
          "suffixes": [
            [
              "y",
              21
            ],
            [
              "ody",
              3
            ],
            [
              "s",
              2
            ],
            [
              "k",
              1
            ],
            [
              "oey",
              1
            ],
            [
              "os",
              1
            ],
            [
              "ol",
              1
            ],
            [
              "teey",
              1
            ]
          ]
        }
      }
    }
  },
  "F001_dipl": {
    "lines": 693,
    "pairs": 11186,
    "same": 19,
    "start": 8,
    "end": 7,
    "inside": 9,
    "ambiguous": 1,
    "other": 11142
  },
  "F001_anno": {
    "lines": 693,
    "pairs": 12253,
    "same": 20,
    "start": 13,
    "end": 12,
    "inside": 10,
    "ambiguous": 1,
    "other": 12197
  }
}
```
