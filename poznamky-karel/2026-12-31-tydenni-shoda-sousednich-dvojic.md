# Týdenní kontrola 31. 12. 2026 – zachování sousedních dvojic mezi dvěma EVA přepisy

**Verdikt: NEROZHODNUTO o konzistentně vyšší ztrátě krátkých dvojic; citlivost na volbu referenčního přepisu a zacházení s nejistou mezerou je ovšem zřetelná.** Jde o kvalitu měření na povoleném vzorku, nikoli nový důkaz funkce znaků. Krátký útvar zde znamená 1–2 písmena EVA, nikoli 1–2 ověřené původní grafémy.

## Metodika stanovená před výpočtem
Otázka: je podíl přesně zachovaných dvojic sousedních útvarů v druhém přepisu nižší, obsahuje-li dvojice krátký útvar (1–2 písmena EVA)? Očekávání: vyšší ztráta krátkých dvojic, protože jediná změna hranice může odstranit celý krátký útvar. Nulový kontrast: stejný podíl ztracených dvojic v téže vrstvě. Kontrola měření, nikoliv test funkce, gramatiky, kódu či čtení. Odlišné od kontroly jednotlivých mezer z 24.12., od testu délky sousedů 17.12. a od mapy opakovaných skupin #12; zde je jednotkou celý fyzický interval dvou sousedních útvarů, nikoli jednotlivá mezera nebo konkrétní znak.
Před výpočtem: 19 povolených kalibračních folií 3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108, whitelist před čtením obsahu, ignoruj jiné listy. ZL3b-n a IT2a-n ze zmrazeného commitu bec0b43146107a1fd2d0ecb8a2d281e151497293, bloby 2a4533ab9bdfa85db9bad602d590978953055df1 / 4d6d3f2537b1f507a257529b49c94af7d6e03446. Párování lokusu, stejně jako 24.12. jen P0/Pt/P, identická posloupnost jednoduchých malých písmen EVA, shodná metadata $L A/B a $I, délka ≥5 znaků; duplicita lokusu vyřazena. Žádné zarovnávání editační vzdáleností, žádné přemosťování řádků. Primární interpretace: rozděl řádek na všech tečkách a čárkách, ale započti dvojici jen pokud mezi jejími dvěma útvary i na obou vnějších hranicích (nebo kraj fyzického řádku) je jistá mezera tečka; čárka na kterékoli z těchto tří hranic vylučuje danou dvojici. V druhém přepisu musí existovat přesně totožná trojice pozic (začátek, dělení, konec) a stejná jistota, tj. oba celé útvary, nikoli pouze shoda vnitřní mezery. Citlivost: čárka jako platná mezera (všechna tři místa mohou být tečky nebo čárky). Záměnou referenčního přepisu získat dvě směrové míry, nikdy je nepočítat jako nezávislé replikace.
V každém referenčním přepisu a režimu, v Currier A a B zvlášť, spočítat četnost přesných útvarů v přijatých párovaných řádcích daného Currieru (pro primární četnosti vyloučit tokeny s nejistou vnější mezerou). Krátká dvojice = aspoň jeden útvar délky ≤2 písmena EVA, ostatní kontrola. Pozice v řádku: edge pokud dvojice obsahuje první nebo poslední token daného řádku, jinak interior; řádková role začátek/konec/obyčejný podle značení obou přepisů, neshody zvlášť. Frekvenční třída = min četností obou útvarů ≤2 vs ≥3. Primární kontrast ztráty = průměr přes vrstvy uvnitř stejného fyzického řádku × edge/interior × frekvenční třída se zastoupením obou skupin, každé vrstvě stejná váha; bootstrap 4999 po fyzických foliích seed 311226, 97,5% percentilové intervaly. Celkové prosté počty ztrát/n a členění po sekci, pozici, třídách četnosti, roli odstavce a foliu; nestratifikovaný kontrast jen ilustrativní. Kritérium interpretovatelnosti: ≥5 fyzických folií, ≥30 dvojic v každé skupině v párovaných vrstvách. Silnější náznak selekčního zkreslení pouze když obě primární reference splní oporu a mají kladné intervaly bez nuly; citlivost s čárkami stejný směr. Pokud ne, nerozhodnuto, ne nulový vliv. Neprovádět významovou inferenci, nevyužít 80 hodnoticích folií ani neměnit zamčená pravidla. V tomto běhu bez snímků: není známo, která hranice je správně. Výsledek platí pro selektivní podvzorek bez změn písmen, ne pro celý rukopis.

Kontrola duplicity před testem: #1, #12 (poslední oznámení revize 2 z dneška), seznam všech 18 issues a UKOLY.md. Nová otázka se nepřekrývá s predikčním testem #18, s vizuálními rodinami #12, ani s počítáním jednotlivých kandidátních mezer 24.12. [Popis formátu a přepisů](https://www.voynich.nu/transcr.html); [připnuté zdroje](https://github.com/ststastny2-bot/Voynich-v-zkum/tree/bec0b43146107a1fd2d0ecb8a2d281e151497293/data), ZL3b-n 13.5.2025 a IT2a-n 2.2.2023 s úpravou 25.6.2025. Ověřena shoda Git blob identifikátorů s referencemi, vyloučeny ostatní listy před parsováním obsahu. Nejde o nový běh nad 80 hodnoticími folii ani o změnu katalogu. 

## Výsledky
ZL má 753 a IT 752 prozaických řádků na vybraných foliích. Z 752 párovaných lokusů: 253 vyřazeno pro nejednoduchý zápis, 157 pro rozdílný řetězec písmen. Zbývá 342 (45,5 %), 8 s odlišnou rolí v odstavci; žádná duplicita. Přijaté řádky A = 152/12 folií, B = 190/7 folií.

V tabulce uvádím **ztracené dvojice / všechny dvojice** v daném referenčním přepisu. certain = jen jisté mezery; all = i čárky jako mezery. Počty před párováním; podpora jsou dvojice v porovnatelných vrstvách. Průměr kontrastů ztráty (krátká minus ostatní) po vrstvách, nikoli rozdíl prostých podílů, interval v procentních bodech.

| Režim/reference/Currier | Krátké ztracené/n | Ostatní ztracené/n | Párované vrstvy/folia | Podpora krátké/ostatní | Rozdíl pp | 97,5 % interval pp |
|---|---:|---:|---:|---:|---:|---:|
| certain/ZL3b/A | 3/102 | 16/607 | 45/9 | 55/95 | 1,48 | 0,00 až 3,07 |
| certain/ZL3b/B | 7/97 | 44/1228 | 56/6 | 79/161 | 2,17 | -8,33 až 12,54 |
| certain/IT2a/A | 36/135 | 113/704 | 64/11 | 81/147 | 22,41 | 6,78 až 35,22 |
| certain/IT2a/B | 74/164 | 266/1450 | 97/6 | 136/290 | 20,86 | -8,63 až 35,09 |
| all/ZL3b/A | 58/183 | 48/685 | 80/11 | 116/174 | 18,54 | 10,58 až 25,91 |
| all/ZL3b/B | 61/195 | 84/1424 | 108/6 | 163/321 | 21,70 | 12,82 až 28,17 |
| all/IT2a/A | 10/135 | 67/704 | 64/11 | 81/147 | 3,67 | -10,00 až 10,07 |
| all/IT2a/B | 30/164 | 110/1450 | 97/6 | 136/290 | 6,79 | -6,79 až 13,65 |

V primárním režimu je v A z pohledu ZL kontrast +1,48 pp s dolní mezí přesně nula, v IT +22,41 pp s kladným intervalem. V B oba intervaly zahrnují nulu. V citlivostní kontrole se větší kontrast přesouvá do ZL (+18,54 pp A a +21,70 pp B), IT má menší nejisté kontrasty. Podmínka shodného přesvědčivého výsledku obou referencí splněna není. Všechny hlavní buňky splňují minimální podporu, avšak některé dílčí vrstvy jsou řídké.

Kontrola konzistence: v jistém režimu je přesně společných 690 dvojic v A (99 krátkých, 591 ostatních) a 1274 v B (90 a 1184); při čárkách 762 v A (125 a 637), 1474 v B (134 a 1340). Počty potvrzených dvojic jsou v obou směrech identické; denominátory se liší. Například v primárním A ZL má 709 dvojic, IT 839, společných 690; v B 1325, 1614, společných 1274. Asymetrie není důkaz jedné správné transkripce. Již to, zda označíme čárku jako platnou mezeru, výrazně mění výběr dvojic. V tomto vybraném vzorku přidání čárek nemění denominátor IT, ale mění ZL.

Podskupiny: např. jistý režim IT/A v oddílu $I=H kontrast +18,49 pp [4,01;38,74], při citlivosti s čárkami +0,95 pp [−14,19;11,76]; ZL/A v H jistý kontrast 0,00 pp (v porovnaných vrstvách). U B jsou sekce samostatně pod minimální podporou folií; nevyvozovat rozdíly sekcí. Okrajové páry ve všech jednotlivých buňkách nedosáhly požadované podpory 30/30 v párovaných vrstvách. Kompletní strukturované výsledky podle folií, sekcí, pozice, četnosti a role odstavce lze vytvořit kódem dole; podskupiny nejsou nové potvrzující testy. 

## Omezení a další krok
U dvojice musí souhlasit všechny tři hranice; není to kontrola skutečného oddělení slov či grafémů. Pouze 45,5 % společných prozaických řádků prošlo přísným výběrem. Četnosti odvozeny ze stejných vyhovujících řádků zvlášť v každé referenci a režimu, nikoli z celého rukopisu. Pozice je relativní poloha tokenové dvojice v řádku, ne fyzická šířka na pergamenu. Intervaly bootstrapu měří citlivost na folia, nikoli pravděpodobnost funkce nebo překlad. Žádné původní snímky v tomto běhu posuzovány nebyly, takže nelze určit, který přepis je správný. EVA délka zahrnuje i složené znaky. Nezávislé čtení originálů je odlišné od kontroly dvou přepisů téhož díla.

Doporučuji při dalším schváleném obrazovém pilotu anonymně porovnat úplné hranice dvojic (krátká vs delší) a explicitně zaznamenat tři typy nejistoty: vnitřní hranici a obě vnější hranice. Srovnat obě pravidla mezer před interpretací frekvencí sousedů; nedoplňovat význam krátkým útvarům. V průběhu tohoto testu nebyla vybrána žádná další obrazová data.

## Reprodukce
Uložit kód jako pair-qc.mjs a spustit `node pair-qc.mjs data/ZL3b-n.txt data/IT2a-n.txt` ze zmrazeného commitu výše. Bez externích balíčků. Kód byl spuštěn v JavaScriptu nad konektorem získanými připnutými vstupy po filtrování whitelistem. Při reprodukci filtruje přímo parser před interpretací obsahu. Automatická kontrola reciprocity potvrzených počtů prošla ve všech osmi skupinách (čtyři dvojice referencí).

```javascript
import {readFileSync} from "node:fs";
// node pair-qc.mjs data/ZL3b-n.txt data/IT2a-n.txt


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
 const rows=[];
 for(const [k,a] of Z.rows){
  if(!I.rows.has(k))continue;filter.common++;
  const b=I.rows.get(k);
  if(!a?.plain||!b?.plain){filter.oneInvalid++;continue;}
  if(a.letters!==b.letters){filter.differentLetters++;continue;}
  if(!["A","B"].includes(a.L)||a.L!==b.L||a.I!==b.I){filter.metadata++;continue;}
  if(a.letters.length<5){filter.short++;continue;}
  const role=a.role===b.role?a.role:"disagree";if(role==="disagree")filter.rolesDisagree++;
  filter.matched++;rows.push({key:k,f:a.f,L:a.L,section:a.I,role,a,b});
 }
 function tokens(row,allowComma){
  const stops=[0,...Object.keys(row.gaps).map(Number).sort((a,b)=>a-b),row.letters.length];
  const certain=j=>j===0||j===row.letters.length||row.gaps[j]==="."||allowComma;
  return stops.slice(0,-1).map((lo,i)=>({lo,hi:stops[i+1],word:row.letters.slice(lo,stops[i+1]),certain:certain(lo)&&certain(stops[i+1])}));
 }
 function pairs(ts){
  let out=[];for(let i=0;i<ts.length-1;i++){let x=ts[i],y=ts[i+1];if(x.certain&&y.certain)out.push({key:[x.lo,x.hi,y.hi].join(":"),words:[x.word,y.word],short:Math.min(x.word.length,y.word.length)<=2,where:i===0||i===ts.length-2?"edge":"interior"});}
  return out;
 }
 function summary(ps){
  const counts=[{n:0,lost:0},{n:0,lost:0}],strata=new Map(),blocks=new Map();let support=[0,0],matchedStrata=0;
  for(const p of ps){
   const j=p.short?0:1;counts[j].n++;counts[j].lost+=p.lost;
   const key=[p.row,p.where,p.freq].join("|");let s=strata.get(key)||{f:p.f,n:[0,0],l:[0,0]};s.n[j]++;s.l[j]+=p.lost;strata.set(key,s);
  }
  for(const s of strata.values())if(s.n[0]&&s.n[1]){
   matchedStrata++;support[0]+=s.n[0];support[1]+=s.n[1];
   const q=blocks.get(s.f)||[0,0];q[0]++;q[1]+=s.l[0]/s.n[0]-s.l[1]/s.n[1];blocks.set(s.f,q);
  }
  const b=[...blocks.values()],sum=b.reduce((a,x)=>[a[0]+x[0],a[1]+x[1]],[0,0]);
  let rng=311226,boot=[];
  for(let i=0;i<4999&&b.length;i++){
    let n=0,v=0;for(let j=0;j<b.length;j++){rng=(Math.imul(rng,1664525)+1013904223)>>>0;const q=b[Math.floor(rng/4294967296*b.length)];n+=q[0];v+=q[1];}boot.push(v/n);
  }
  boot.sort((a,b)=>a-b);const ci=boot.length?[boot[Math.floor(.0125*(boot.length-1))],boot[Math.floor(.9875*(boot.length-1))]]:null;
  return {counts,rows:new Set(ps.map(p=>p.row)).size,folios:new Set(ps.map(p=>p.f)).size,matchedStrata,matchedFolios:b.length,support,delta:sum[0]?sum[1]/sum[0]:null,ci975:ci,adequate:b.length>=5&&support.every(n=>n>=30)};
 }
 function group(ps,k){return Object.fromEntries([...new Set(ps.map(p=>p[k]))].sort().map(v=>[v,summary(ps.filter(p=>p[k]===v))]));}
 const results={};
 for(const allowComma of [false,true])for(const ref of ["a","b"])for(const L of ["A","B"]){
  const other=ref==="a"?"b":"a",local=rows.filter(r=>r.L===L),freq=new Map(),t=local.map(r=>({r,ref:tokens(r[ref],allowComma),other:tokens(r[other],allowComma)}));
  for(const x of t)for(const y of x.ref)if(y.certain)freq.set(y.word,(freq.get(y.word)||0)+1);
  const ps=[];
  for(const x of t){const p=pairs(x.ref),q=new Set(pairs(x.other).map(d=>d.key));for(const d of p)ps.push({row:x.r.key,f:x.r.f,section:x.r.section,role:x.r.role,where:d.where,freq:Math.min(...d.words.map(w=>freq.get(w)))<=2?"rare":"frequent",short:d.short,lost:Number(!q.has(d.key))});}
  const name=[allowComma?"all":"certain",ref==="a"?"ZL3b":"IT2a",L].join("/");
  results[name]={main:summary(ps),bySection:group(ps,"section"),byPosition:group(ps,"where"),byFrequency:group(ps,"freq"),byRole:group(ps,"role"),byFolio:group(ps,"f")};
 }
 return {sourceCounts:{ZL3b:Z.counts,IT2a:I.counts},filter,results};
}

const result=run(...process.argv.slice(2).map(p=>readFileSync(p,"utf8")));
for(const mode of ["certain","all"])for(const L of ["A","B"]){ const z=result.results[`${mode}/ZL3b/${L}`].main.counts, i=result.results[`${mode}/IT2a/${L}`].main.counts; if(!z.every((s,j)=>s.n-s.lost===i[j].n-i[j].lost))throw Error("Nonreciprocal matches"); }
console.log(JSON.stringify(result,null,2));

```

Karel
