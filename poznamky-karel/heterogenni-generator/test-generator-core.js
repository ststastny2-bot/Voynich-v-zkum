// node test-generator-core.js, in the same directory as generator-core.js
"use strict";
const A=require("./generator-core");
const assert=require("node:assert/strict");
const line=(tokens, more={})=>({currier:"B",section:"s",edge:"normal",mask:tokens.map(t=>t!==null),tokens,...more});
const train=[line(["ey","a","a"]),line(["hy",null,"b"]),line(["dy","a"],{barriers:[true]}),
 line(["a","a","b"],{section:"t"}),line(["out"],{currier:"A"})];
const H0=A.train(train,false,20), H=A.train(train,true,20);
assert.equal(A.pos(1,3),"center3");
const l=line(["ey","a","b"]);
const vocab=["ey","hy","dy","a","b"];
for(const M of [H0,H]) for(const prev of [A.START,"a","unseen"]) {
 const sum=vocab.reduce((s,w)=>s+A.probability(M,l,prev,2,w),0);
 assert.ok(Math.abs(sum-1)<1e-12);
 assert.equal(A.probability(M,l,prev,2,"out"),0);
}
assert.equal(H0.transitions.get('[["B"],[0]]').total,6);
assert.equal(H0.transitions.get('[["B"],[1,"dy"]]'),undefined);
assert.throws(()=>A.generation(H,l,()=>.5),/Holdout/);
assert.throws(()=>A.generation(H,{currier:"Z",mask:[true]},()=>.5),/No train support/);
assert.equal(A.score(H,[line(["unseen","a"])]).unseen,1);
let seed=123;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
const shape={currier:"B",section:"s",edge:"normal",mask:[true,false,true,true],barriers:[false,false,true]};
const N=40000;
let first=0,afterBarrier=0;
for(let k=0;k<N;k++){
 const data=A.generation(H,shape,rand);
 assert.equal(data[1],null);
 assert.ok([data[0],data[2],data[3]].every(w=>vocab.includes(w)));
 if(data[0]==="a")first++;
 if(data[3]==="a")afterBarrier++;
}
assert.ok(Math.abs(first/N-A.probability(H,shape,A.START,0,"a"))<.012);
assert.ok(Math.abs(afterBarrier/N-A.probability(H,shape,A.START,3,"a"))<.012);
assert.ok([5,20,80].includes(A.tune(train,train,true).lambda));
console.log(JSON.stringify({passed:true, drawCount:N,first_a:first, afterBarrier_a:afterBarrier}));
