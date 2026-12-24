# Týdenní kontrola 24. 12. 2026 — nejistota mezer mezi přepisy

**Výsledek:** na otevřeném kalibračním vzorku v Currier A mají okraje fyzických řádků více neshod v označení jisté mezery než střed stejných řádků. V B je bodový odhad kladný, ale interval zahrnuje nulu. Jde o kontrolu kvality měření, nikoliv funkční pravidlo zápisu. Žádné výsledky z 80 uzamčených hodnoticích folií.

## Metodika
# Týdenní metodická kontrola 24. 12. 2026: spolehlivost hranic skupin
Záměr: popisná kontrola měření, nikoliv nový funkční, jazykový nebo šifrovací test. ZL3b-n a IT2a-n ze zmrazených vstupů #12, výhradně 19 kalibračních fyzických folií 3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108. Žádné otevření nebo analýza hodnoticích folií. Whitelist před parsováním textu, zbytek ignorovat. Bez změny #18 či v2. 
Otázka: je shoda označení mezer v obou přepisech stejně dobrá na počátku a konci fyzického řádku jako v jeho středu? Alternativa: na okrajích je vyšší neshoda; případný rozdíl znamená jen nejistotu měření, ne funkci znaků. Jednotka: kandidátní mezera ve sjednocení obou přepisů v párovaném řádku téže strany a lokusu; pouze čisté řádky P0/Pt/P, které po odebrání mezer mají identický řetězec jednoduchých malých písmen EVA. Neprovádět edit-distance alignment, neodvozovat žádný význam, nepřemosťovat řádky. Vyřadit nejisté/nepárovatelné grafické řetězce, složité zápisy s výjimkou explicitních značek začátku/konce odstavce; pravidla konzervativní.
Místa mezer jako pozice mezi znaky v řetězci. Jistá mezera tečka; nejistá čárka. Primární neshoda: dva přepisy se neshodují v binárním označení jisté mezery (. vs čárka nebo nic) v unii všech kandidátů; zvlášť uvést čárky a úplnou neshodu v přítomnosti mezery. Citlivost: čárku brát jako mezeru. Zóny fixní předem podle relativní pozice v délce stejného řetězce: levá <=20 %, pravá >=80 %, střed ostatní. Srovnat oba okraje dohromady se středem v tomtéž řádku, výsledek po fyzickém foliu; výpis samostatně levý/pravý, Currier A/B, sekce podle $I, značky P0/Pt/ostatní; základní kontrola je střed stejného řádku, ne promíchaná slova. Zaznamenat počty řádků, vyřazení, kandidátní pozice, rozdíly v pp, interval 97,5 % po foliích (4999 bootstrapů, seed 241226). Uvést i prosté součty; pro párovaný efekt použít rovnou váhu každého řádku s oběma zónami, bootstrap po foliích. Předem označit pod 5 fyzických folií a 100 kandidátních mezer v každé zóně jako nedostatečnou oporu; intervaly pouze popisné, žádný důkaz ani žádné zobecnění. Při nulovém vzorku reportovat jen datovou překážku. Shoda přepisů téhož rukopisu není nezávislé ověření. Bez kontroly snímků nelze rozhodnout, která mezera je správná.
Karel

Zdroje: [EVA přepisy](https://www.voynich.nu/transcr.html), [vstupy týmu](https://github.com/ststastny2-bot/Voynich-v-zkum/tree/bec0b43146107a1fd2d0ecb8a2d281e151497293/data), ZL3b-n 13. 5. 2025, IT2a-n 2. 2. 2023 s úpravou 25. 6. 2025. Ověřené Git blob SHA-1: ZL3b-n 2a4533ab9bdfa85db9bad602d590978953055df1, IT2a-n 4d6d3f2537b1f507a257529b49c94af7d6e03446. Role začátek podle @ nebo <%>, konec podle Pt nebo <$>; rozdíl v rolích je samostatná kategorie. Skóre kandidáta hodnotí pouze oddělovače v identické posloupnosti malých písmen EVA; počet písmen není počet originálních grafémů. Použity hlavičky $L a $I, nikoliv předpoklad více písařů. Kontrola pracovny a UKOLY.md: katalog opakování #12 v2 je oddělený, #18 čeká, toto není nový predikční či funkční test. 

## Výsledky
753 a 752 řádků vybraných typů na 19 povolených foliích; 752 společných lokusů. 253 vyřazeno kvůli nejednoduchému zápisu v aspoň jednom přepisu, 157 kvůli rozdílnému řetězci písmen, 342 přijatých (45,5 % společných lokusů; 8 s rozdílným značením pozice v odstavci). Žádná duplicita.

| Currier | Řádky / folia v párovaném kontrastu | Kandidátní mezery okraje / střed | Jistá mezera: rozdíl okraje−střed (pp) | 97,5% interval (pp) | Čárka považována za mezeru: rozdíl (pp), interval |
|---|---:|---:|---:|---:|---:|
| A | 132 / 12 | 285 / 538 | +9,48 | +6,76 až +13,42 | +5,63 [+0,37;+11,67] |
| B | 179 / 7 | 573 / 1043 | +3,18 | −0,15 až +6,93 | +2,23 [−0,61;+4,51] |

Prosté počty neshod (jistá mezera) levá/střed/pravá: A 10/126, 17/593, 23/159; B 18/271, 70/1078, 37/302. Prosté počty neshod přítomnosti mezery (čárka či tečka) A 14/126, 22/593, 13/159; B 15/271, 35/1078, 19/302. Celkem vyhovělo i 106 běžných řádků A, v párovaném kontrastu 96/12 folií: +9,85 pp, interval +4,96 až +16,67; B 102/7: +0,94 pp, −2,16 až +3,26. Samostatná porovnání začátku či konce odstavce nesplnila prahovou oporu. Plně popisný výstup v JSON; intervaly malých podskupin neinterpretovat (adequate=false). $I H v A 98 párovaných řádků na 11 foliích: +10,36 pp [+6,63;+14,68]; ostatní sekční podskupiny příliš málo folií.

**Omezení:** obě transkripce zobrazují tytéž listy a nejsou nezávislým potvrzením. Nevíme, zda chyba vznikla v přepisu, skutečně nejasné mezeře, nebo volbě přepisové konvence. Nevztahovat výsledek na vyřazených 54,5 % řádků. Jednoduché řádky se mohou lišit délkou, četností útvarů a tématem; párování uvnitř řádku omezuje některé rozdíly, ale četnost útvarů není v tomto měřicím testu zvlášť modelována. Okraje měřeny podle relativní pozice EVA, ne fyzické šířky obrazu. Ani odlišný odhad A a B není test rozdílu mezi nimi. Intervaly bootstrapu popisují variabilitu v malém souboru folií; nejde o nezávislé potvrzení. Nebyly zkoušeny významy, šifrování ani funkce znaků.

**Další směr:** pro zpřesnění měření mezer předem vybrat zaslepený vzorek obrazových výřezů z povolených kalibračních folií, stejný počet zón, dvě nezávislá čtení; nevstupovat do zamčeného hodnocení. V tomto běhu snímky nebyly zkoumány.

## Reprodukce
Uložte následující kód jako test.mjs. Node.js, bez externích knihoven; spusťte `node test.mjs data/ZL3b-n.txt data/IT2a-n.txt`. Skript text mimo whitelist ignoruje před zpracováním obsahu. Seed 241226.

```javascript
// node test.mjs data/ZL3b-n.txt data/IT2a-n.txt
import {readFileSync} from "node:fs";

const whitelist=new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108]);
function parse(input){
 const meta=new Map(),rows=new Map(),counts={prose:0,plain:0,duplicate:0};
 for(const raw of input.split(/\r?\n/)){
   const f=raw.match(/^<f(\d+)[rv]/);if(!f||!whitelist.has(+f[1]))continue;
   const h=raw.match(/^<(f\d+[rv]\d*)>\s+<!([^>]*)>/);
   if(h){meta.set(h[1],{L:h[2].match(/\$L=([AB])\b/)?.[1]??"?",I:h[2].match(/\$I=([^ ]+)/)?.[1]??"?"});continue;}
   const m=raw.match(/^<(f\d+[rv]\d*)\.(\d+),([^A-Za-z]*)(P0|Pt|P)>\s*(.*)$/);
   if(!m)continue;
   counts.prose++;
   const s=m[5].trim(),role=(m[3].includes("@")||s.startsWith("<%>")?"start":"")+(m[4]==="Pt"||s.endsWith("<$>")?"end":"")||"interior";
   const plain=s.replace(/^<%>/,"").replace(/<\$>$/,"");
   const key=m[1]+"."+m[2];
   if(rows.has(key)){rows.set(key,null);counts.duplicate++;continue;}
   const row={f:+f[1],side:m[1],role,plain:false,...meta.get(m[1])};
   rows.set(key,row);
   if(!/^[a-z]+(?:[.,][a-z]+)*$/.test(plain))continue;
   counts.plain++;
   let letters="",gaps={};for(const c of plain){if(c==="."||c===",")gaps[letters.length]=c;else letters+=c;}
   Object.assign(row,{plain:true,letters,gaps});
 }
 return {rows,counts};
}
function run(z,it){
 const Z=parse(z),I=parse(it);const filter={common:0,oneInvalid:0,differentLetters:0,metadata:0,short:0,matched:0,rolesDisagree:0};
 const groups={A:[],B:[]};
 for(const [k,a] of Z.rows){
   if(!I.rows.has(k))continue;filter.common++;
   const b=I.rows.get(k);
   if(!a?.plain||!b?.plain){filter.oneInvalid++;continue;}
   if(a.letters!==b.letters){filter.differentLetters++;continue;}
   if(!["A","B"].includes(a.L)||a.L!==b.L||a.I!==b.I){filter.metadata++;continue;}
   if(a.letters.length<5){filter.short++;continue;}
   const rs=a.role===b.role?a.role:"disagree";if(rs==="disagree")filter.rolesDisagree++;
   const stats={left:[0,0,0,0,0],center:[0,0,0,0,0],right:[0,0,0,0,0]};
   for(const j of new Set([...Object.keys(a.gaps),...Object.keys(b.gaps)].map(Number))){
     const x=a.gaps[j]??"",y=b.gaps[j]??"";
     const zone=j/a.letters.length<=.2?"left":j/a.letters.length>=.8?"right":"center";
     const g=stats[zone];g[0]++;g[1]+=Number((x===".")!==(y==="."));g[2]+=Number(Boolean(x)!==Boolean(y));g[3]+=Number(x===","||y===",");g[4]+=Number(x!==y);
   }
   filter.matched++;groups[a.L].push({f:a.f,section:a.I,role:rs,stats});
 }
 const add=(a,b)=>a.map((v,i)=>v+b[i]),zero=()=>[0,0,0,0,0];
 function summarize(rows){
   const sum={left:zero(),center:zero(),right:zero()};let paired=[];
   for(const r of rows){
     for(const z of Object.keys(sum))sum[z]=add(sum[z],r.stats[z]);
     const edge=add(r.stats.left,r.stats.right),c=r.stats.center;
     if(edge[0]&&c[0])paired.push({f:r.f,e:edge[0],c:c[0],d1:edge[1]/edge[0]-c[1]/c[0],d2:edge[2]/edge[0]-c[2]/c[0]});
   }
   const blocks=new Map();for(const r of paired){let a=blocks.get(r.f)??[0,0,0];a[0]++;a[1]+=r.d1;a[2]+=r.d2;blocks.set(r.f,a);}
   let d=[0,0,0];for(const b of blocks.values())for(let j=0;j<3;j++)d[j]+=b[j];
   let state=241226,boot=[[],[]],b=[...blocks.values()];
   for(let i=0;i<4999&&b.length;i++){
     let a=[0,0,0];for(let j=0;j<b.length;j++){state=(Math.imul(1664525,state)+1013904223)>>>0;const q=b[Math.floor(state/4294967296*b.length)];for(let k=0;k<3;k++)a[k]+=q[k];}
     boot[0].push(a[1]/a[0]);boot[1].push(a[2]/a[0]);
   }
   const ci=boot.map(v=>{v.sort((a,b)=>a-b);return v.length?[v[Math.floor(.0125*(v.length-1))],v[Math.floor(.9875*(v.length-1))]]:null;});
   const e=paired.reduce((s,r)=>s+r.e,0),c=paired.reduce((s,r)=>s+r.c,0);
   return {rows:rows.length,folios:[...new Set(rows.map(r=>r.f))].length,counts:sum,pairedRows:paired.length,pairedFolios:b.length,pairedCandidates:{edge:e,center:c},adequate:b.length>=5&&e>=100&&c>=100,delta:d[0]?[d[1]/d[0],d[2]/d[0]]:null,ci975:ci};
 }
 return {sourceCounts:{ZL3b:Z.counts,IT2a:I.counts},filters:filter,groups:Object.fromEntries(Object.entries(groups).map(([l,rs])=>[l,{main:summarize(rs),bySection:Object.fromEntries([...new Set(rs.map(r=>r.section))].map(s=>[s,summarize(rs.filter(r=>r.section===s))])),byRole:Object.fromEntries([...new Set(rs.map(r=>r.role))].map(s=>[s,summarize(rs.filter(r=>r.role===s))]))}]))};
}

console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>readFileSync(p,"utf8"))),null,2));
```

## Úplná data výsledků
Pole counts = [union kandidátů, neshoda tečky, neshoda tečky nebo čárky, kandidáti s čárkou, jakákoliv neshoda zápisu]. Delta a CI jsou podíly, nikoli procenta.

```json
{
  "sourceCounts": {
    "ZL3b": {
      "prose": 753,
      "plain": 502,
      "duplicate": 0
    },
    "IT2a": {
      "prose": 752,
      "plain": 635,
      "duplicate": 0
    }
  },
  "filters": {
    "common": 752,
    "oneInvalid": 253,
    "differentLetters": 157,
    "metadata": 0,
    "short": 0,
    "matched": 342,
    "rolesDisagree": 8
  },
  "groups": {
    "A": {
      "main": {
        "rows": 152,
        "folios": 12,
        "counts": {
          "left": [
            126,
            10,
            14,
            14,
            19
          ],
          "center": [
            593,
            17,
            22,
            29,
            34
          ],
          "right": [
            159,
            23,
            13,
            26,
            31
          ]
        },
        "pairedRows": 132,
        "pairedFolios": 12,
        "pairedCandidates": {
          "edge": 285,
          "center": 538
        },
        "adequate": true,
        "delta": [
          0.09484126984126984,
          0.05631914381914382
        ],
        "ci975": [
          [
            0.06760912698412698,
            0.13421985815602838
          ],
          [
            0.003738317757009346,
            0.1166741539383049
          ]
        ]
      },
      "bySection": {
        "H": {
          "rows": 118,
          "folios": 11,
          "counts": {
            "left": [
              79,
              6,
              9,
              9,
              12
            ],
            "center": [
              403,
              10,
              14,
              16,
              20
            ],
            "right": [
              109,
              17,
              10,
              17,
              22
            ]
          },
          "pairedRows": 98,
          "pairedFolios": 11,
          "pairedCandidates": {
            "edge": 188,
            "center": 348
          },
          "adequate": true,
          "delta": [
            0.10357142857142858,
            0.05986394557823128
          ],
          "ci975": [
            [
              0.06633986928104575,
              0.1468390804597701
            ],
            [
              -0.006918238993710692,
              0.12990654205607477
            ]
          ]
        },
        "S": {
          "rows": 34,
          "folios": 1,
          "counts": {
            "left": [
              47,
              4,
              5,
              5,
              7
            ],
            "center": [
              190,
              7,
              8,
              13,
              14
            ],
            "right": [
              50,
              6,
              3,
              9,
              9
            ]
          },
          "pairedRows": 34,
          "pairedFolios": 1,
          "pairedCandidates": {
            "edge": 97,
            "center": 190
          },
          "adequate": false,
          "delta": [
            0.06967787114845939,
            0.046101774042950516
          ],
          "ci975": [
            [
              0.06967787114845939,
              0.06967787114845939
            ],
            [
              0.046101774042950516,
              0.046101774042950516
            ]
          ]
        }
      },
      "byRole": {
        "interior": {
          "rows": 106,
          "folios": 12,
          "counts": {
            "left": [
              91,
              8,
              9,
              9,
              13
            ],
            "center": [
              437,
              9,
              12,
              19,
              20
            ],
            "right": [
              120,
              16,
              9,
              19,
              22
            ]
          },
          "pairedRows": 96,
          "pairedFolios": 12,
          "pairedCandidates": {
            "edge": 211,
            "center": 405
          },
          "adequate": true,
          "delta": [
            0.09846230158730158,
            0.05973048941798941
          ],
          "ci975": [
            [
              0.049579831932773114,
              0.16666666666666666
            ],
            [
              0.02202188318693173,
              0.12066666666666667
            ]
          ]
        },
        "start": {
          "rows": 16,
          "folios": 9,
          "counts": {
            "left": [
              19,
              1,
              4,
              5,
              5
            ],
            "center": [
              67,
              3,
              2,
              1,
              3
            ],
            "right": [
              19,
              4,
              1,
              3,
              4
            ]
          },
          "pairedRows": 15,
          "pairedFolios": 9,
          "pairedCandidates": {
            "edge": 38,
            "center": 64
          },
          "adequate": false,
          "delta": [
            0.09555555555555555,
            0.07333333333333333
          ],
          "ci975": [
            [
              -0.043750000000000004,
              0.26562499999999994
            ],
            [
              -0.04666666666666667,
              0.2727272727272727
            ]
          ]
        },
        "end": {
          "rows": 28,
          "folios": 12,
          "counts": {
            "left": [
              14,
              1,
              1,
              0,
              1
            ],
            "center": [
              84,
              5,
              8,
              9,
              11
            ],
            "right": [
              18,
              3,
              3,
              4,
              5
            ]
          },
          "pairedRows": 19,
          "pairedFolios": 10,
          "pairedCandidates": {
            "edge": 32,
            "center": 64
          },
          "adequate": false,
          "delta": [
            0.08596491228070176,
            0.03157894736842106
          ],
          "ci975": [
            [
              -0.03859649122807018,
              0.2592592592592593
            ],
            [
              -0.12857142857142856,
              0.2409090909090909
            ]
          ]
        },
        "disagree": {
          "rows": 2,
          "folios": 2,
          "counts": {
            "left": [
              2,
              0,
              0,
              0,
              0
            ],
            "center": [
              5,
              0,
              0,
              0,
              0
            ],
            "right": [
              2,
              0,
              0,
              0,
              0
            ]
          },
          "pairedRows": 2,
          "pairedFolios": 2,
          "pairedCandidates": {
            "edge": 4,
            "center": 5
          },
          "adequate": false,
          "delta": [
            0,
            0
          ],
          "ci975": [
            [
              0,
              0
            ],
            [
              0,
              0
            ]
          ]
        }
      }
    },
    "B": {
      "main": {
        "rows": 190,
        "folios": 7,
        "counts": {
          "left": [
            271,
            18,
            15,
            15,
            24
          ],
          "center": [
            1078,
            70,
            35,
            69,
            87
          ],
          "right": [
            302,
            37,
            19,
            36,
            46
          ]
        },
        "pairedRows": 179,
        "pairedFolios": 7,
        "pairedCandidates": {
          "edge": 573,
          "center": 1043
        },
        "adequate": true,
        "delta": [
          0.03183027400904496,
          0.022313115190210165
        ],
        "ci975": [
          [
            -0.0015069318866787224,
            0.06929563492063491
          ],
          [
            -0.006093401547947001,
            0.04510050251256282
          ]
        ]
      },
      "bySection": {
        "H": {
          "rows": 10,
          "folios": 3,
          "counts": {
            "left": [
              17,
              1,
              1,
              2,
              2
            ],
            "center": [
              64,
              4,
              2,
              4,
              5
            ],
            "right": [
              18,
              1,
              0,
              1,
              1
            ]
          },
          "pairedRows": 10,
          "pairedFolios": 3,
          "pairedCandidates": {
            "edge": 35,
            "center": 64
          },
          "adequate": false,
          "delta": [
            -0.026785714285714284,
            -0.002777777777777779
          ],
          "ci975": [
            [
              -0.1,
              0.08333333333333333
            ],
            [
              -0.005555555555555558,
              0
            ]
          ]
        },
        "B": {
          "rows": 66,
          "folios": 2,
          "counts": {
            "left": [
              100,
              8,
              7,
              7,
              11
            ],
            "center": [
              356,
              19,
              9,
              20,
              24
            ],
            "right": [
              106,
              9,
              7,
              14,
              15
            ]
          },
          "pairedRows": 64,
          "pairedFolios": 2,
          "pairedCandidates": {
            "edge": 206,
            "center": 349
          },
          "adequate": false,
          "delta": [
            0.020814732142857142,
            0.035962301587301584
          ],
          "ci975": [
            [
              0.01834733893557423,
              0.023611111111111107
            ],
            [
              0.02038982259570495,
              0.0536111111111111
            ]
          ]
        },
        "S": {
          "rows": 114,
          "folios": 2,
          "counts": {
            "left": [
              154,
              9,
              7,
              6,
              11
            ],
            "center": [
              658,
              47,
              24,
              45,
              58
            ],
            "right": [
              178,
              27,
              12,
              21,
              30
            ]
          },
          "pairedRows": 105,
          "pairedFolios": 2,
          "pairedCandidates": {
            "edge": 332,
            "center": 630
          },
          "adequate": false,
          "delta": [
            0.044126984126984126,
            0.01638321995464853
          ],
          "ci975": [
            [
              0.009200470311581424,
              0.08110799875505757
            ],
            [
              -0.006826866549088769,
              0.04095860566448803
            ]
          ]
        }
      },
      "byRole": {
        "interior": {
          "rows": 102,
          "folios": 7,
          "counts": {
            "left": [
              169,
              9,
              7,
              10,
              13
            ],
            "center": [
              614,
              32,
              20,
              32,
              42
            ],
            "right": [
              174,
              16,
              7,
              17,
              20
            ]
          },
          "pairedRows": 102,
          "pairedFolios": 7,
          "pairedCandidates": {
            "edge": 343,
            "center": 614
          },
          "adequate": true,
          "delta": [
            0.00937597261126673,
            0.003964363523187053
          ],
          "ci975": [
            [
              -0.021633384536610338,
              0.03263180272108844
            ],
            [
              -0.031162464985994398,
              0.025866240805265197
            ]
          ]
        },
        "end": {
          "rows": 43,
          "folios": 5,
          "counts": {
            "left": [
              35,
              5,
              3,
              2,
              5
            ],
            "center": [
              176,
              13,
              5,
              12,
              15
            ],
            "right": [
              39,
              7,
              5,
              8,
              10
            ]
          },
          "pairedRows": 33,
          "pairedFolios": 5,
          "pairedCandidates": {
            "edge": 74,
            "center": 145
          },
          "adequate": false,
          "delta": [
            0.10656565656565657,
            0.05858585858585859
          ],
          "ci975": [
            [
              -0.011666666666666669,
              0.16839080459770117
            ],
            [
              -0.03666666666666667,
              0.20454545454545456
            ]
          ]
        },
        "disagree": {
          "rows": 6,
          "folios": 3,
          "counts": {
            "left": [
              9,
              0,
              1,
              1,
              1
            ],
            "center": [
              37,
              2,
              2,
              4,
              4
            ],
            "right": [
              12,
              2,
              1,
              3,
              3
            ]
          },
          "pairedRows": 5,
          "pairedFolios": 3,
          "pairedCandidates": {
            "edge": 21,
            "center": 33
          },
          "adequate": false,
          "delta": [
            0.04,
            0.056666666666666664
          ],
          "ci975": [
            [
              0,
              0.10000000000000002
            ],
            [
              -0.024999999999999994,
              0.3333333333333333
            ]
          ]
        },
        "start": {
          "rows": 39,
          "folios": 4,
          "counts": {
            "left": [
              58,
              4,
              4,
              2,
              5
            ],
            "center": [
              251,
              23,
              8,
              21,
              26
            ],
            "right": [
              77,
              12,
              6,
              8,
              13
            ]
          },
          "pairedRows": 39,
          "pairedFolios": 4,
          "pairedCandidates": {
            "edge": 135,
            "center": 251
          },
          "adequate": false,
          "delta": [
            0.02627187627187627,
            0.0352055352055352
          ],
          "ci975": [
            [
              -0.02594893029675638,
              0.0761111111111111
            ],
            [
              0.005925925925925927,
              0.05707323865218602
            ]
          ]
        }
      }
    }
  }
}
```

Karel
