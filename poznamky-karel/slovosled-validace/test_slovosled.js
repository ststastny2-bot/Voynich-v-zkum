'use strict';
const fs=require('node:fs'), assert=require('node:assert/strict');
const {works}=JSON.parse(fs.readFileSync('manifest.json','utf8'));
const N=3000,K=8, LN2=Math.LN2, L2=Math.log2;
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const arr=(n,fill=0)=>Array(n).fill(fill);
function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);}
function shuffle(x,r){const a=x.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function rank(file){
 const raw=fs.readFileSync('clean/'+file+'.txt','utf8'), t=raw.normalize('NFC').toLowerCase().match(/\p{L}[\p{L}\p{M}]*/gu);
 if(t.length<2*N)throw Error('Insufficient tokens: '+file);
 const c=new Map();for(const w of t.slice(0,N))c.set(w,(c.get(w)||0)+1);
 const d=new Map([...c].sort((a,b)=>b[1]-a[1]||(a[0]<b[0]?-1:1)).map(([w],i)=>[w,i+1]));
 return {total:t.length,x:t.slice(N,2*N).map(w=>{const k=d.get(w)||Infinity;return k<=5?k-1:k<=20?5:k<=100?6:7;})};
}
const chunks=(a,n)=>Array.from({length:Math.ceil(a.length/n)},(_,i)=>a.slice(i*n,(i+1)*n));
function margins(bs){const c=arr(K),all=bs.flat();for(const x of all)c[x]++;return c.map(v=>v/all.length);}
function pairs(bs,s=.5){const x=arr(64,s);for(const b of bs)for(let i=1;i<b.length;i++)x[8*b[i-1]+b[i]]++;return x;}
function scale(x){
 for(let f=0;f<100;f++){
  for(let i=0;i<8;i++){let s=0;for(let j=0;j<8;j++)s+=x[8*i+j];for(let j=0;j<8;j++)x[8*i+j]/=8*s;}
  for(let j=0;j<8;j++){let s=0;for(let i=0;i<8;i++)s+=x[8*i+j];for(let i=0;i<8;i++)x[8*i+j]/=8*s;}
 }
 return x;
}
function js(p,q){return p.reduce((s,x,i)=>{const y=q[i],m=(x+y)/2;return s+((x?x*L2(x/m):0)+(y?y*L2(y/m):0))/2;},0);}
function profile(bs){return {m:margins(bs),o:scale(pairs(bs))};}
function mi(p){const a=arr(8),b=arr(8);p.forEach((v,i)=>{a[i>>3]+=v;b[i%8]+=v;});return p.reduce((s,v,i)=>s+v*L2(v/(a[i>>3]*b[i%8])),0);}
function pilot(){
 const r=rng(42),ids=['L1','P2','P3','E1'], p=x=>pairs([x]).map(v=>v/(x.length-1+32)), seqs=ids.map(id=>rank(id).x), ps=seqs.map(p);
 return {ids,mi:ps.map(mi),shuffle:seqs.map(x=>mean(Array.from({length:200},()=>mi(p(shuffle(x,r)))))),js:ps.map(x=>ps.map(y=>js(x,y)))};
}
function classify(rows,templates,tx=b=>b){
 return rows.map(({w,b})=>{
  const p=profile(tx(b)); const l=w.language_code;
  const z=templates.map(({lang,m,o})=>({lang,m:-20*js(p.m,m),o:-20*js(p.o,o)}));
  const truth=z.find(x=>x.lang===l); if(!truth)throw Error('Missing class '+l);
  const pred=(fn)=>z.slice().sort((x,y)=>fn(y)-fn(x)||(x.lang<y.lang?-1:1))[0].lang;
  const m=x=>x.m, o=x=>x.m+x.o;
  const ll=(fn)=>(Math.log(z.reduce((s,x)=>s+Math.exp(fn(x)),0))-fn(truth))/LN2;
  const marginalBits=ll(m), bothBits=ll(o);
  return {id:w.id,lang:l,base:pred(m),order:pred(o),marginalBits,bothBits,delta:marginalBits-bothBits};
 });
}
const summarize=rows=>{
 const lang=[...new Set(rows.map(w=>w.lang))].sort();
 const perLang=lang.map(l=>mean(rows.filter(x=>x.lang===l).map(x=>x.delta)));
 return {rows,perLang:Object.fromEntries(lang.map((l,i)=>[l,perLang[i]])),delta:mean(perLang),
 marginalBits:mean(lang.map(l=>mean(rows.filter(x=>x.lang===l).map(x=>x.marginalBits)))),
 bothBits:mean(lang.map(l=>mean(rows.filter(x=>x.lang===l).map(x=>x.bothBits)))),
 hitsMarginal:rows.filter(x=>x.lang===x.base).length,hitsOrder:rows.filter(x=>x.lang===x.order).length};
};
function make(data,n,keep=x=>true){
 const pool=data.filter(z=>keep(z.w)).map(({w,x})=>({w,b:chunks(x,n)}));
 const test=pool.filter(x=>x.w.split==='test');
 const train=pool.filter(x=>x.w.split==='train').map(({w,b})=>({lang:w.language_code,...profile(b)}));
 const langs=[...new Set(train.map(x=>x.lang))].sort();
 const t=langs.map(lang=>{const src=train.filter(x=>x.lang===lang);const avg=k=>src[0][k].map((_,i)=>mean(src.map(x=>x[k][i])));return {lang,m:avg('m'),o:avg('o')};});
 return {test,t};
}
function prepareMarkov(bs){
 const options=[];
 for(const bunch of chunks(bs,10)){
  const m=margins(bunch),q=pairs(bunch,0);
  const p=arr(8).map((_,i)=>{const a=m.map((v,j)=>2*v+q[8*i+j]);const sum=a.reduce((s,x)=>s+x,0);let z=0;return a.map(v=>z+=v/sum);});
  for(const b of bunch)options.push({b,p});
 }return options;
}
function markov(opts,r){
 return opts.map(({b,p})=>{const x=[b[0]];for(let i=1;i<b.length;i++){const u=r();const j=p[x[i-1]].findIndex(v=>u<v);x.push(j<0?7:j);}return x;});
}
function interval(z,a,b){const s=z.slice().sort((x,y)=>x-y);return [s[Math.floor(a*(s.length-1))],s[Math.ceil(b*(s.length-1))]];}
function run(){
 const r=rng(131226);
 const usable=works.filter(w=>fs.existsSync('clean/'+w.id+(w.id.startsWith('G')?'_dipl':'')+'.txt'));
 const data=usable.map(w=>({w,...rank(w.id+(w.id.startsWith('G')?'_dipl':''))}));
 const score=(n,keep,d=data)=>{const {test,t}=make(d,n,keep);return summarize(classify(test,t));};
 const {test,t}=make(data,30), primary=summarize(classify(test,t));
 const deltas=Object.values(primary.perLang);
 const ci=interval(Array.from({length:4999},()=>mean(deltas.map(()=>deltas[Math.floor(r()*deltas.length)]))),.025,.975);
 const sh=Array.from({length:999},()=>summarize(classify(test,t,b=>b.map(x=>shuffle(x,r)))).delta);
 const map=new Map(test.map(({w,b})=>[w.id,prepareMarkov(b)]));
 const mk=Array.from({length:499},()=>summarize(classify(test.map(({w})=>({w,b:markov(map.get(w.id),r)})),t)).delta);
 function nullstats(x){const exceed=x.filter(v=>v>=primary.delta).length;return {n:x.length,mean:mean(x),interval:interval(x,.025,.975),exceed,p:(exceed+1)/(x.length+1),values:x};}
 const prose=score(30,w=>!['it-old','es-old'].includes(w.language_code));
 const anno=data.map(z=>z.w.id.startsWith('G')?{w:z.w,...rank(z.w.id+'_anno')}:z);
 const qualified=deltas.length===5&&primary.delta>=.05&&ci[0]>0&&nullstats(sh).p<=.05&&prose.delta>0;
 const notSupported=deltas.length===5&&primary.delta<=0&&prose.delta<=0;
 return {node:process.version,nPerWork:N,pilot:pilot(),inputTotals:Object.fromEntries(data.map(z=>[z.w.id,z.total])),
 train:data.filter(z=>z.w.split==='train').map(z=>z.w.id), test:test.map(({w})=>w.id),primary,ci,
 blockShuffle:nullstats(sh),markov:nullstats(mk),prose,b15:score(15),b60:score(60),
 reverse:summarize(classify(test,t,b=>b.map(x=>x.slice().reverse()))),anno:score(30,undefined,anno),
 verdict:qualified?'provisional support':notSupported?'not supported in this setup':'inconclusive'};
}
const a=profile([[0,1,0,1,0,1,0,1]]),b=profile([[0,0,0,0,1,1,1,1]]);
assert.equal(js(a.m,b.m),0);assert(js(a.o,b.o)>0);
console.log(JSON.stringify(run(),null,2));
