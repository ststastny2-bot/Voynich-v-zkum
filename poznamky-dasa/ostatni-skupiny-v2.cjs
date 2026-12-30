// #12 — ostatní opakované skupiny, 30.12.2026. Node.js.
// node poznamky-dasa/ostatni-skupiny-v2.cjs . poznamky-dasa
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
function rareAudit(sources,frameText,catalogs){
 const rare=["a","d","h","l","m","o","r","s","ch"], allowed=[3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73],sec=f=>f===58?"S58":[82,84].includes(f)?"B":[106,108].includes(f)?"R":[71,72,73].includes(f)?"A":"H";
 const framed=frameText.trimEnd().split("\n").slice(1).map(l=>l.split("\t")).filter(x=>x[3]==="all"&&rare.includes(x[4]));
 const names=["ZL3b","IT2a"],occ=new Map(),add=(k,x)=>{const a=occ.get(k)||[];a.push(x);occ.set(k,a)},expected={"P\tZL3b":[5412,753,552],"P\tIT2a":[6292,752,6],"labels\tZL3b":[611,326,422],"labels\tIT2a":[1119,325,29]},cover={};
 for(let i=0;i<2;i++)for(let line of sources[i].split(/\r?\n/)){
   let f=Number(/^<f(\d+)/.exec(line)?.[1]);if(!allowed.includes(f))continue;
   let m=line.match(/^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/),layer="P",body,locus="";
   if(m)body=m[4];else{m=line.match(/^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?([LCR][a-z])>(.*)$/);if(!m)continue;layer="labels";body=m[5];locus=m[4]}
   let k=[layer,names[i]].join("\t"),c=cover[k]??=[0,0,0];c[1]++;
   let items=body.replace(/<%>|<\$>/g,"").split(/(\.|<->|<~>)/).map(s=>s.trim());
   for(let j=0;j<items.length;j+=2){if(!/^[a-z]+$/.test(items[j])){c[2]++;continue;}c[0]++;add(k+"\t"+items[j],{sec:sec(f),loc:"f"+m[1]+m[2]+"."+m[3],slot:j/2+1,locus})}
 }
 for(const [k,e] of Object.entries(expected))if(JSON.stringify(cover[k])!==JSON.stringify(e))throw Error("Coverage mismatch");
 const allcat=catalogs.flatMap((s,i)=>s.trimEnd().split("\n").slice(1).map(l=>[i===0?"P":"labels",...l.split("\t")]));
 // All non-i/e repeated occurrences present in the two catalogs; verify no hidden triples.
 const inv=allcat.filter(x=>rare.some(u=>x[8]===u.repeat(Number(x[9]))));
 if(inv.some(x=>Number(x[9])!==2))throw Error("Non-i/e triple found");
 const output=[],matched=[];
 for(const a of framed){
   const [layer,pre,mode,sc,u,L,R]=a;let list1=occ.get([layer,pre,a[9]].join("\t"))||[],list2=occ.get([layer,pre,a[10]].join("\t"))||[];
   if(a[14]!=="NA"&&list1.length!==+a[14]||a[15]!=="NA"&&list2.length!==+a[15])throw Error("Frequency mismatch");
   if(a[14]==="NA")list1=[];if(a[15]==="NA")list2=[];
   for(let [n,list] of [[1,list1],[2,list2]])for(let q of list)output.push([layer,pre,mode,u,L,R,n,a[8+n],q.sec,q.loc,q.slot,q.locus].join("\t"));
   if(pre==="ZL3b"&&list1.length&&list2.length){
     let b=framed.find(y=>y[0]===layer&&y[1]==="IT2a"&&y[2]===mode&&y[4]===u&&y[5]===L&&y[6]===R&&+y[14]>0&&+y[15]>0);
     if(!b)continue;let i1=occ.get([layer,"IT2a",a[9]].join("\t"))||[],i2=occ.get([layer,"IT2a",a[10]].join("\t"))||[];
     let same=x=>[...new Set(x[0].filter(q=>x[1].some(t=>t.loc===q.loc)).map(q=>q.loc))];
     let common1=same([list1,i1]),common2=same([list2,i2]);let sameSec=[...new Set(list2.filter(q=>common2.includes(q.loc)&&list1.some(p=>p.sec===q.sec&&common1.includes(p.loc))).map(q=>q.sec))];
     matched.push([layer,mode,u,a[9],a[10],list1.length,list2.length,i1.length,i2.length,common1.join(","),common2.join(","),sameSec.join(",")].join("\t"));
   }
 }
 return {cover,inv:inv.length,locs:"text\tprepis\tsegmentace\tjednotka\tL\tR\tdelka\ttvar\toddil\tlokus\tslot\ttyp_lokusu\n"+output.sort().join("\n")+"\n",matches:"text\tsegmentace\tjednotka\ttvar1\ttvar2\tZ1\tZ2\tI1\tI2\tspolecne_lokusy_1\tspolecne_lokusy_2\tstejny_oddil\n"+matched.sort().join("\n")+"\n"};
}
const root=process.argv[2]||".",dest=process.argv[3]||".";
function read(f,h){const b=fs.readFileSync(path.join(root,f));if(h&&crypto.createHash("sha256").update(b).digest("hex")!==h)throw Error("SHA mismatch "+f);return b.toString("utf8");}
const allowed=[3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73];
const sources=[read("data/ZL3b-n.txt","bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"),read("data/IT2a-n.txt","7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5")].map(s=>s.split(/\r?\n/).filter(l=>allowed.includes(Number(/^<f(\d+)/.exec(l)?.[1]))).join("\n"));
const frames=read("poznamky-dasa/jednoduche-varianty-v2-frames.tsv");if(frames.trimEnd().split("\n").length!==8493)throw Error("Frame count");
const result=rareAudit(sources,frames,[read("poznamky-dasa/katalog-opakovanych-skupin-v2.tsv","66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc"),read("poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv","3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54")]);
for(const k of ["locs","matches"])fs.writeFileSync(path.join(dest,"ostatni-skupiny-v2-"+k+".tsv"),result[k]);
console.log(JSON.stringify({coverage:result.cover,records:result.inv}));
