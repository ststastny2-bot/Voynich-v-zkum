// node test.mjs data/ZL3b-n.txt data/IT2a-n.txt
import {readFileSync} from "node:fs";

function parse(txt,comma=false){
 const L={},rows=[];
 for(const raw of txt.split(/\r?\n/)){
   let m=raw.match(/^<(f\d+[rv]\d*)>\s+<!.*\$L=([AB])/);if(m)L[m[1]]=m[2];
   m=raw.match(/^<(f(\d+)[rv]\d*)[^>]*?,([^A-Za-z]*P[A-Za-z0-9]*)[^>]*>(.*)$/);
   if(!m)continue;
   const s=m[4].replace(/<[-~]>/g,"|").replace(/<[^>]*>/g,"").replace(/@\d+;/g,"\x01")
    .replace(/\{([^{}]*)\}/g,(_,p)=>p.includes("\x01")?"?":p.match(/[a-z]/gi)?.join("")??"?")
    .replace(/\[[^\]]*\]/g,"?").replace(/,/g,comma?".":"|");
   let w=[];
   for(const [i,p] of s.split("|").entries()){
     if(i)w.push(null);
     for(const t of p.split(/[.\s!%$]+/))if(t)w.push(/^[a-z]+$/i.test(t)?t.toLowerCase():null);
   }
   rows.push({f:+m[2],side:m[1],role:m[3]==="@P0"?"start":m[3].endsWith("Pt")?"end":"other",w});
 }
 return rows.filter(x=>L[x.side]).map(x=>({...x,L:L[x.side]}));
}
const inc=(m,k,n=1)=>m.set(k,(m.get(k)||0)+n);
function analyze(rows,L){
 rows=rows.filter(x=>x.L===L);const fs=new Map(),tot=new Map();
 for(const x of rows){if(!fs.has(x.f))fs.set(x.f,new Map());for(const w of x.w)if(w){inc(tot,w);inc(fs.get(x.f),w);}}
 const groups=new Map();
 for(const [f,within] of fs){
   const sum=new Map(),num=new Map();let total=0,N=0;
   for(const [w,n] of tot){const k=n-(within.get(w)||0);if(!k)continue;const b=Math.floor(Math.log2(k+1));inc(sum,b,w.length*k);inc(num,b,k);total+=w.length*k;N+=k;}
   function res(w){const b=Math.floor(Math.log2((tot.get(w)||0)-(within.get(w)||0)+1));
    return w.length-(num.has(b)?sum.get(b)/num.get(b):total/N);}
   for(const x of rows.filter(x=>x.f===f))for(let j=1;j<x.w.length-2;j++){
    const a=x.w[j],b=x.w[j+1];if(!a||!b)continue;
    const k=JSON.stringify([x.side,x.role,x.w.length,j]);let g=groups.get(k);
    if(!g){g={f,n:0,x:0,y:0,xy:0};groups.set(k,g);}
    const u=res(a),v=res(b);g.n++;g.x+=u;g.y+=v;g.xy+=u*v;
   }
 }
 const blocks=new Map();let n=0,s=0,controls=0,gN=0,actual=0,base=0;
 for(const g of groups.values())if(g.n>=2){
   const b=(g.x*g.y-g.xy)/(g.n-1),delta=g.xy-b;
   const block=blocks.get(g.f)||[0,0];block[0]+=g.n;block[1]+=delta;blocks.set(g.f,block);
   n+=g.n;s+=delta;actual+=g.xy;base+=b;controls+=g.n*(g.n-1);gN++;
 }
 const b=[...blocks.values()],boot=[];let state=172026;
 for(let k=0;k<4999&&b.length;k++){
   let x=0,y=0;
   for(let j=0;j<b.length;j++){state=(Math.imul(1664525,state)+1013904223)>>>0;const [p,q]=b[Math.floor(state/4294967296*b.length)];x+=p;y+=q;}
   boot.push(y/x);
 }
 boot.sort((a,b)=>a-b);const q=p=>boot[Math.floor(p*(boot.length-1))];
 return {rows:rows.length,matchedStrata:gN,folios:b.length,pairs:n,crossLinePairs:controls,adjacent:actual/n,baseline:base/n,delta:s/n,ci97_5:[q(.0125),q(.9875)]};
}
function run(z,it){
 const Z=parse(z),I=parse(it),fz=new Set(Z.map(x=>x.f)),fi=new Set(I.map(x=>x.f));
 const variants={ZL3b:Z,ZL3bCommaSpace:parse(z,true),ZL3bCommon:Z.filter(x=>fi.has(x.f)),IT2aCommon:I.filter(x=>fz.has(x.f))};
 return Object.fromEntries(Object.entries(variants).map(([k,v])=>[k,Object.fromEntries(["A","B"].map(L=>[L,analyze(v,L)]))]));
}
const [z,it]=process.argv.slice(2).map(p=>readFileSync(p,"utf8"));
console.log(JSON.stringify(run(z,it),null,2));
