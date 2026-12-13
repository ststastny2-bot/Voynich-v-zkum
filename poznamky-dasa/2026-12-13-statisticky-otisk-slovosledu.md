# Statistický otisk pořadí anonymizovaných slov — pilot
Datum: 13. 12. 2026. Autorka: Dáša. Podnět: Standa (různé jazyky mají různou stavbu vět).

## Cíl a stav
Průzkumně ověřit, zda informace o pořadí přetrvává po anonymizaci slov. Nejde o předregistrovaný test, určení jazyka, identifikaci syntaktických kategorií ani překlad. Na prvním místě je validace metody na známých jazycích.

## Data
Historické texty z https://github.com/chirila/Voynich-public/tree/master/Corpora/Historical_texts (blob SHA):
- Secreta_Secretorum_LAT: 836e7880f494c293bfc7e07359cc332eac8e1ecf
- BrunoDeMagia: 79310c6515f9c28711ca558d7b58e257c2173c5d
- Secreta_Secretorum_ENG: 048bef5971a696bca4a1b2a64355bf4cf5580b54
- Cirurgie: 211ac4a8dd6a28cdb804cbf47ca753bb1fba786b

Voynich: data/ZL3b-n.txt (2a4533ab9bdfa85db9bad602d590978953055df1), data/IT2a-n.txt (4d6d3f2537b1f507a257529b49c94af7d6e03446). Currier A/B podle metadata $L; zahrnuty řádky s lokusem P0 nebo Pt, ne štítky. Odstraněné nejisté tokeny mohou uměle spojit sousedy. Hranice řádků a folií v tomto pilotu nejsou chráněny.

## Postup
Pro každý text nebo Currier A/B samostatně: prvních 3000 tokenů vytvoří pořadí typů podle četnosti (shody lexikograficky), dalších 3000 se mapuje do 8 kategorií: pořadí 1, 2, 3, 4, 5 samostatně; 6–20; 21–100; zbytek včetně neznámých. Spočítá se společná distribuce 64 sousedních dvojic s pseudopočtem 0,5 a vzájemná informace v bitech. Kontrola: 200 Fisher–Yates zamíchání kategorií, seed 42, průměr MI. Historické profily navíc srovnány Jensenovou–Shannonovou divergencí.

## Výsledky
| Text | MI | Průměr po zamíchání |
|---|---:|---:|
| Secreta LAT | 0.06226445 | 0.01075091 |
| Bruno De Magia | 0.03364146 | 0.01052613 |
| Secreta ENG | 0.16506977 | 0.01123247 |
| Cirurgie | 0.17578447 | 0.01133737 |
| ZL3b A | 0.01827561 | 0.01040155 |
| ZL3b B | 0.01589327 | 0.01030303 |
| IT2a A | 0.02056235 | 0.01051803 |
| IT2a B | 0.01637374 | 0.01040419 |

Jensen–Shannon mezi historickými profily (v bitech):
- LAT1/LAT2 0.02980; ENG1/ENG2 0.07269
- LAT1/ENG1 0.18986; LAT1/ENG2 0.12926; LAT2/ENG1 0.14422; LAT2/ENG2 0.10140

## Interpretace a omezení
V těchto čtyřech historických vzorcích mají texty stejného jazyka menší vzdálenost než jakákoli dvojice různých jazyků. Společná distribuce ovšem zahrnuje i rozdílné marginální četnosti kategorií. Nelze proto říci, že rozdíl plyne pouze ze slovosledu. Voynich vykazuje menší MI než oba historické jazyky v tomto vzorku, ale hodnoty přesahují průměr zamíchání; bez intervalů, blokové kontroly, korekce a modelu hranic to není potvrzení syntaktické vazby. Oba EVA přepisy zachycují stejný rukopis; nejde o nezávislá data. Vzorky nejsou náhodné, pouze první část každého korpusu; žánry, věk textu a tokenizace nejsou vyvážené. Anonymizace není POS tagging. Není zjištěn slovosled podmět–sloveso–předmět ani konkrétní jazyk.

Další krok: předregistrovaná klasifikace známých jazyků na celých dosud nepoužitých dílech, kontrola žánru, délek řádků, marginálních distribucí a zkratkových variant; srovnat se zamícháním i heterogenním bigramovým generátorem; až pak hodnotit Voynich. Literatura: Amancio et al. 2013, https://pmc.ncbi.nlm.nih.gov/articles/PMC3699599/ ; Bowern & Lindemann 2021, https://doi.org/10.1146/annurev-linguistics-011619-030613 .

## Reprodukce (JavaScript pro Node.js)
Uložit následující kód jako pilot.js. Argumenty: v tomto pořadí čtyři výše uvedené historické soubory a oba EVA soubory; použít uvedené verze. Kód reprodukuje oba běhy pilotu, mezi nimi obnoví seed.

```js
const fs=require('node:fs');
const files=process.argv.slice(2);
if(files.length!==6) throw Error('Očekáváno šest souborů v pořadí uvedeném ve zprávě.');
const input=files.map(f=>fs.readFileSync(f,'utf8'));
const N=3000;
let seed=42;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function shuffle(t){const z=t.slice();for(let i=z.length-1;i>0;i--){const j=Math.floor(rand()*(i+1));[z[i],z[j]]=[z[j],z[i]]}return z}
function classify(t){
 if(t.length<2*N)throw Error('Málo tokenů');
 const c=new Map();t.slice(0,N).forEach(w=>c.set(w,(c.get(w)||0)+1));
 const ranked=[...c].sort((a,b)=>b[1]-a[1]||(a[0]<b[0]?-1:1));
 const rank=new Map(ranked.map(([w],i)=>[w,i+1]));
 return t.slice(N,2*N).map(w=>{const k=rank.get(w)||Infinity;return k<=5?k-1:k<=20?5:k<=100?6:7});
}
function profile(t){const c=Array(64).fill(.5);for(let i=1;i<t.length;i++)c[8*t[i-1]+t[i]]++;return c.map(x=>x/(t.length-1+32))}
function mi(p){const a=Array(8).fill(0),b=Array(8).fill(0);p.forEach((v,i)=>{a[i>>3]+=v;b[i%8]+=v});return p.reduce((s,v,i)=>s+v*Math.log2(v/(a[i>>3]*b[i%8])),0)}
function js(p,q){return p.reduce((s,x,i)=>{const y=q[i],m=(x+y)/2;return s+0.5*(x*Math.log2(x/m)+y*Math.log2(y/m))},0)}
function stats(seq){return {mi:mi(profile(seq)),shuffledMean:Array.from({length:200},()=>mi(profile(shuffle(seq)))).reduce((a,b)=>a+b)/200}}
const seqs=input.slice(0,4).map(s=>classify(s.normalize('NFC').toLowerCase().match(/\p{L}[\p{L}\p{M}]*/gu)));
const ps=seqs.map(profile);
console.log('Historical',seqs.map(stats),'JS',ps.map(p=>ps.map(q=>js(p,q))));
seed=42;
for(const raw of input.slice(4)){
 let lang=null;const tokens={A:[],B:[]};
 for(const l of raw.split(/\r?\n/)){
   if(/^<f[^.>]+>/.test(l)){lang=l.match(/\$L=([AB])\b/)?.[1]||null;continue}
   if(!lang||!/^<f[^>]+,[^>]*P[0t][^>]*>/.test(l))continue;
   const s=l.slice(l.indexOf('>')+1).replace(/<[^>]*>|\{[^}]*\}|\[[^\]]*\]|@\d+;/g,' ').replace(/[!%$]/g,'');
   tokens[lang].push(...s.split(/[.,\s]+/).filter(w=>/^[a-z]+$/.test(w)));
 }
 for(const lang of ['A','B'])console.log(lang,tokens[lang].length,stats(classify(tokens[lang])));
}
```

Dáša
