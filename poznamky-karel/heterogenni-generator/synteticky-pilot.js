// node synteticky-pilot.js > synteticky-pilot.json   (Node 18+, no packages)
"use strict";
const SEED=8122026, B=399, P=299, grid=[0,.25,.5,.75,1,1.5,2];
const doses=[0,.10,.20,.35,.55,.80], names=["gamma_vnitrni","gamma_pevne_025"];
function rng(s){return ()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);
 t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function seed(tag,i){let h=(SEED^i)>>>0;
 for(const c of tag)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;return h;}
const zero=()=>new Float64Array(36);
function add(a,b){return a.map((v,i)=>v+b[i]);}
function sample(r,w){let x=r()*w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length-1;i++){x-=w[i];if(x<0)return i;}return w.length-1;}
function data(tag,i,hetero,beta) {
 const r=rng(seed(tag,i)), c=Array.from({length:8},zero);
 for(let f=0;f<32;f++) for(let p=0;p<2;p++){
  const latent=Number(r()>=.5), sec=f%3;
  for(let l=0;l<4;l++){
   let left=-1,mid=-1;
   for(let j=0;j<12;j++){
    const flip=(j===1||j===11)?1:0, prefer=latent^flip;
    const w=Array.from({length:6},(_,v)=>{
      let z=(v===mid)?3:(mid>=0&&v===(mid+1)%6)?2:1;
      if(hetero){if((v%2)===prefer)z*=2.5;
        if(Math.floor(v/2)===sec)z*=1.6;}
      if(left>=0&&left%3===0&&v%2===1)z*=Math.exp(beta);
      return z;});
    const v=sample(r,w);if(left>=0)c[f%8][mid*6+(left%3)*2+v%2]++;
    left=mid;mid=v;
   }
  }
 }
 return [add(c[0],c[1]),add(c[2],c[3]),add(c[4],c[5]),add(c[6],c[7])];
}
function model(train){
 const valid=[], p=[], obs=new Float64Array(6), exp=new Float64Array(6);
 for(let m=0;m<6;m++){
  const a=train.slice(m*6,m*6+6);
  const hy=[a[0]+a[2]+a[4],a[1]+a[3]+a[5]], n=hy[0]+hy[1];
  valid[m]=n>=20;p[m]=hy.map(h=>(h+.1)/(n+.2));
  if(!valid[m])continue;
  for(let x=0;x<3;x++)for(let y=0;y<2;y++){
   const k=x*2+y;obs[k]+=a[k];exp[k]+=(a[x*2]+a[x*2+1])*p[m][y];
  }
 }
 return {valid,p,t:obs.map((v,k)=>(v+1)/(exp[k]+1))};
}
function score(mod,test,g){
 const n=[0,0,0],D=[0,0,0],E=[0,0,0];
 for(let m=0;m<6;m++){
  if(!mod.valid[m])continue;
  const a=test.slice(m*6,m*6+6), nx=[a[0]+a[1],a[2]+a[3],a[4]+a[5]];
  const total=nx[0]+nx[1]+nx[2];if(!total)continue;
  const gain=Array(6);
  for(let x=0;x<3;x++){
   const w0=mod.t[x*2]**g,w1=mod.t[x*2+1]**g,z=mod.p[m][0]*w0+mod.p[m][1]*w1;
   gain[x*2]=Math.log(w0/z);gain[x*2+1]=Math.log(w1/z);
  }
  for(let y=0;y<2;y++){
   const mu=(gain[y]*nx[0]+gain[2+y]*nx[1]+gain[4+y]*nx[2])/total;
   for(let x=0;x<3;x++){
    const k=x*2+y;n[x]+=a[k];D[x]+=a[k]*gain[k];E[x]+=a[k]*(gain[k]-mu);
   }
  }
 }
 return {n,D,E};
}
const sum=a=>a.reduce((s,v)=>s+v,0);
function choose(a,b){
 const ma=model(a),mb=model(b);let best=0,bs=-Infinity;
 for(const g of grid){const ab=score(ma,b,g),ba=score(mb,a,g);
  const v=(sum(ab.D)+sum(ba.D))/(sum(ab.n)+sum(ba.n));
  if(v>bs+1e-14){bs=v;best=g;}
 }return best;
}
function metrics(c){
 const tr0=add(c[0],c[2]),tr1=add(c[1],c[3]),m0=model(tr0),m1=model(tr1);
 const g0=choose(c[0],c[2]),g1=choose(c[1],c[3]);
 return [[g0,g1],[.25,.25]].map(([a,b])=>{
  const u=score(m0,tr1,a),v=score(m1,tr0,b);
  const n=u.n.map((k,x)=>k+v.n[x]), E=u.E.map((k,x)=>(k+v.E[x])/n[x]);
  return {ey:E[0]-E[2],hy:E[1]-E[2],E:E.reduce((s,z,x)=>s+z*n[x],0)/sum(n),
    dll:(sum(u.D)+sum(v.D))/sum(n),zero:Number(a===0)+Number(b===0),n:sum(n)};
 });
}
function reps(tag,N,h,b){return Array.from({length:N},(_,i)=>metrics(data(tag,i,h,b)));}
const sort=a=>a.slice().sort((x,y)=>x-y);
const q=(a,p)=>sort(a)[Math.floor((a.length-1)*p)];
const spread=a=>[q(a,.05),q(a,.5),q(a,.95)];
function wilson(k,n){const z=1.959963984540054,v=k/n,d=1+z*z/n,
 c=(v+z*z/(2*n))/d, r=z*Math.sqrt(v*(1-v)/n+z*z/(4*n*n))/d;
 return [Math.max(0,c-r),Math.min(1,c+r)];}
function describe(rs,j,cut){const a=rs.map(x=>x[j]),
 ey=a.filter(x=>x.ey>cut).length,hy=a.filter(x=>x.hy>cut).length,
 any=a.filter(x=>Math.max(x.ey,x.hy)>cut).length;
 return {replicates:a.length,ey:{count:ey,rate:ey/a.length,wilson95:wilson(ey,a.length)},
  hy:{count:hy,rate:hy/a.length,wilson95:wilson(hy,a.length)},
  any:{count:any,rate:any/a.length,wilson95:wilson(any,a.length)},
  DeyCentral90:spread(a.map(x=>x.ey)),DhyCentral90:spread(a.map(x=>x.hy)),
  ECentral90:spread(a.map(x=>x.E)),DeltaLLCentral90:spread(a.map(x=>x.dll)),
  zeroGamma:sum(a.map(x=>x.zero)),directions:2*a.length,medianTriples:q(a.map(x=>x.n),.5)};
}
let result={seed:SEED,trainingThresholdReplicates:B,powerReplicates:P,results:{}};
const h0train=reps("null_h0_train",B,false,0),h1train=reps("null_h1_train",B,true,0);
const null0=reps("null_h0_test",B,false,0),null1=reps("null_h1_test",B,true,0);
const pp=doses.slice(1).map(b=>reps("power_"+b,P,true,b));
for(let j=0;j<2;j++){
 const quant=rs=>sort(rs.map(x=>Math.max(x[j].ey,x[j].hy)))[Math.ceil(.95*(B+1))-1];
 const q0=quant(h0train),q1=quant(h1train);
 const power=pp.map((rs,i)=>({beta:doses[i+1],...describe(rs,j,q1)}));
 result.results[names[j]]={q0,q1,nullH0atH0:describe(null0,j,q0),nullH1atH1:describe(null1,j,q1),
  nullH1atH0:describe(null1,j,q0),power, MDEbeta:power.find(x=>x.ey.wilson95[0]>=.8)?.beta??null};
}
console.log(JSON.stringify(result,null,2));
