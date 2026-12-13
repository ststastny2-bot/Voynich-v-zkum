// H0/H1a model core for pre-parsed physical lines. Node.js >=18, no dependencies.
// The holdout generator accepts layout fields only, never real token fields.
"use strict";
const START=Symbol("start");
function mix(c,k){return JSON.stringify([c,k]);}
function pos(j,n){
 if(n===1)return "solo";
 if(j===0)return "first";
 if(j===n-1)return "last";
 if(n===3)return "center3";
 if(j===1)return "second";
 if(j===n-2)return "penult";
 return "interior";
}
function contexts(currier,section,edge,j,n,heterogeneous){
 const c=pos(j,n);
 return heterogeneous?[[currier],[currier,c],[currier,c,section??null],
 [currier,c,section??null,edge??"unknown"]]:[[currier]];
}
function add(dict,w){dict.set(w,(dict.get(w)??0)+1);}
function counter(map,key){if(!map.has(key))map.set(key,new Map());return map.get(key);}
function key(c,p){return mix(c,p===START?[0]:[1,p]);}
function compile(count){
 const words=[],cums=[]; let total=0;
 for(const [w,n] of count??[]){words.push(w);total+=n;cums.push(total);}
 return {words,cums,total,count:count??new Map()};
}
function pick(t,r){
 let lo=0,hi=t.words.length-1, x=r()*t.total;
 while(lo<hi){const mid=(lo+hi)>>1;if(x<t.cums[mid])hi=mid;else lo=mid+1;}
 return t.words[lo];
}
function tables(layout,previous,j,model){
 const cs=contexts(layout.currier,layout.section,layout.edge,j,layout.mask.length,model.heterogeneous);
 const root=model.uni.get(layout.currier);
 if(!root?.total)throw Error("No train support for Currier "+layout.currier);
 return [root,...cs.map(c=>model.transitions.get(key(c,previous))).filter(Boolean)];
}
function processLines(lines,visit){
 for(const l of lines){
  if(!("AB".includes(l.currier)&&l.currier.length===1))continue;
  if(!Array.isArray(l.tokens)||!Array.isArray(l.mask)||l.mask.length!==l.tokens.length)
   throw Error("Line must contain aligned mask and tokens");
  if(l.barriers&&l.barriers.length!==Math.max(0,l.mask.length-1))throw Error("Bad edge mask");
  let prev=START;
  for(let j=0;j<l.tokens.length;j++){
   if(j&&l.barriers?.[j-1])prev=START;
   const w=l.tokens[j];
   if(!l.mask[j]){if(w!==null)throw Error("Blocked token not null");prev=START;continue;}
   if(typeof w!=="string"||!w.length)throw Error("Bad readable token");
   visit(l,prev,j,w);prev=w;
  }
 }
}
function train(lines,heterogeneous,lambda){
 if(!(lambda>0))throw Error("lambda must be positive");
 const uni=new Map(), transitions=new Map();
 processLines(lines,(l,p,j,w)=>{
  add(counter(uni,l.currier),w);
  for(const c of contexts(l.currier,l.section,l.edge,j,l.tokens.length,heterogeneous))
   add(counter(transitions,key(c,p)),w);
 });
 return {heterogeneous,lambda,uni:new Map([...uni].map(([k,v])=>[k,compile(v)])),
 transitions:new Map([...transitions].map(([k,v])=>[k,compile(v)]))};
}
function probability(model,line,previous,j,w){
 const [root,...extra]=tables(line,previous,j,model);
 let p=(root.count.get(w)??0)/root.total;
 for(const c of extra)p=((c.count.get(w)??0)+model.lambda*p)/(c.total+model.lambda);
 return p;
}
function generation(model,layout,r){
 if(Object.hasOwn(layout,"tokens"))throw Error("Holdout must not contain tokens");
 if(!Array.isArray(layout.mask)||layout.barriers&&layout.barriers.length!==Math.max(0,layout.mask.length-1))
  throw Error("Bad layout");
 let prev=START;
 return layout.mask.map((v,j)=>{
  if(j&&layout.barriers?.[j-1])prev=START;
  if(!v){prev=START;return null;}
  const ts=tables(layout,prev,j,model);
  for(let k=ts.length-1;k>=0;k--){
   const t=ts[k];if(k===0||r()*(t.total+model.lambda)<t.total){
    const w=pick(t,r);prev=w;return w;
   }
  }
  throw Error("Unreachable");
 });
}
function score(model,lines){
 let n=0, unseen=0, loss=0;
 processLines(lines,(l,p,j,w)=>{
  if(!model.uni.has(l.currier)){unseen++;return;}
  const pr=probability(model,l,p,j,w);
  if(!pr){unseen++;return;}
  n++;loss-=Math.log(pr);
 });
 return {n,unseen,loss,mean:n?loss/n:null};
}
function tune(a,b,heterogeneous){
 let best=null, metric=Infinity;
 for(const lambda of [20,80,5]){
  const ab=score(train(a,heterogeneous,lambda),b),ba=score(train(b,heterogeneous,lambda),a);
  if(!(ab.n+ba.n))continue;
  const z=(ab.loss+ba.loss)/(ab.n+ba.n);
  if(z<metric-1e-14){metric=z;best=lambda;}
 }
 if(best===null)throw Error("No inner validation support");
 return {lambda:best,mean:metric};
}
const api={START,pos,context:contexts,train,probability,generation,score,tune};
if(typeof module!=="undefined")module.exports=api;
