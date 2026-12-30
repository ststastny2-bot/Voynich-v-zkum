// Popisné srovnání 0/1/2/3/4; #12, 30.12.2026. Node.js bez závislostí.
// node poznamky-dasa/jednoduche-varianty-v2.cjs . poznamky-dasa
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
function runSingle(sources,catalogs,hash){
  const trans=["ZL3b","IT2a"], allowed=[3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73];
  const getSec=f=>f===58?"S58":[82,84].includes(f)?"B":[106,108].includes(f)?"R":[71,72,73].includes(f)?"A":"H";
  const scope=(layer,sec,page,locus)=>{
    const a=["all","section:"+sec];
    if(layer==="labels"){a.push("locus:"+locus,"panel:"+page);if(sec==="A"){a.push("zodiac:"+locus);a.push((["f72r3","f73r"].includes(page)?"water_available:":"other_zodiac:")+locus);}}
    return a;
  };
  const maps=new Map(), coverage={}, hashExpected={
    "P\tZL3b":[5412,1971,"7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d",753,552],
    "P\tIT2a":[6292,2242,"9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4",752,6],
    "labels\tZL3b":[611,417,"3507e00799d96f73640940adca061a8d0a14f7e137e3c99dec2df269caf3a871",326,422],
    "labels\tIT2a":[1119,713,"09645101e95da5804ac30d4ad323f53a286fa7f0a4c807990177b34628e2b235",325,29]};
  const kv=(k)=>{let v=maps.get(k);if(!v){v=new Map();maps.set(k,v)}return v};
  for(let i=0;i<2;i++)for(let line of sources[i].split(/\r?\n/)){
    const f=Number(/^<f(\d+)/.exec(line)?.[1]);if(!allowed.includes(f))continue;
    let m=line.match(/^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/),layer="P",body,locus="";
    if(m){body=m[4]}else{m=line.match(/^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?([LCR][a-z])>(.*)$/);if(!m)continue;layer="labels";body=m[5];locus=m[4]}
    const sec=getSec(f), page="f"+m[1]+m[2], k=layer+"\t"+trans[i],c=coverage[k]??={rows:0,n:0,rejected:0};c.rows++;
    const a=body.replace(/<%>|<\$>/g,"").split(/(\.|<->|<~>)/).map(s=>s.trim());
    for(let j=0;j<a.length;j+=2){if(!/^[a-z]+$/.test(a[j])){c.rejected++;continue}c.n++;for(const sc of scope(layer,sec,page,locus)){let v=kv(k+"\t"+sc);v.set(a[j],(v.get(a[j])||0)+1)}}
  }
  for(const [k,e] of Object.entries(hashExpected)){let v=kv(k+"\tall"),c=coverage[k];let obj=Object.fromEntries([...v].sort((a,b)=>a[0]<b[0]?-1:1));let h=hash(JSON.stringify(obj));if(c.n!==e[0]||v.size!==e[1]||h!==e[2]||c.rows!==e[3]||c.rejected!==e[4])throw Error("Dictionary mismatch "+k+" "+JSON.stringify(c)+" "+h);c.types=v.size;c.sha=h}
  const seg=(t,mode)=>mode==="A"?t.split(""):t.match(/c[ktpf]h|ch|sh|[a-z]/g)||[];
  function validCandidate(L,u,R,n,mode){
    let target=L+u.repeat(n)+R, offset=0,a=seg(target,mode),i=0;
    while(i<a.length){let j=i+1;while(j<a.length&&a[j]===a[i])j++;if(offset===L.length&&a[i]===u&&j-i===n&&target.slice(offset+u.length*n)===R)return true;offset+=(j-i)*a[i].length;i=j}return false;
  }
  const frames=new Map();
  for(let i=0;i<2;i++){
    const [header,...lines]=catalogs[i].trimEnd().split("\n"),cols=header.split("\t"),layer=i===0?"P":"labels";if(lines.length!==[5594,1017][i])throw Error("Unexpected catalog");
    for(const line of lines){const row=Object.fromEntries(cols.map((c,j)=>[c,line.split("\t")[j]]));const n=Number(row.pocet_opakovani),u=row.skupina_EVA.slice(0,row.skupina_EVA.length/n),L=row.L,R=row.R; 
      if(!allowed.includes(Number(/^f(\d+)/.exec(row.folio)?.[1]))||!validCandidate(L,u,R,n,row.vrstva)||L+u.repeat(n)+R!==row.tvar_EVA)throw Error("Catalog mismatch");
      const d=kv([layer,row.prepis,"all"].join("\t"));
      for(const [f,v] of [[L,row.L_samostatny_n],[R,row.R_samostatny_n],[L+R,row.LR_samostatny_n]])if(f&&(d.get(f)||0)!==Number(v))throw Error("Dictionary catalog comparison failed");
      for(const sc of scope(layer,row.oddil,row.folio,row.typ_lokusu||"")){
        const key=[layer,row.prepis,row.vrstva,sc,u,L,R].join("\t");let f=frames.get(key);if(!f){f={layer,pre:row.prepis,mode:row.vrstva,sc,u,L,R,n:{}};frames.set(key,f)}f.n[n]=(f.n[n]||0)+1;
      }
    }
  }
  const out=[], summary=new Map();
  const grow=(key,n,c)=>{let s=summary.get(key)||{frames:0,valid1:0,has0:0,has1:0,has123:0,has1234:0};s.frames++;s.valid1+=+(c[1]!==null);s.has0+=+(c[0]>0);s.has1+=+(c[1]>0);s.has123+=+(c[1]>0&&c[2]>0&&c[3]>0);s.has1234+=+(c[1]>0&&c[2]>0&&c[3]>0&&c[4]>0);summary.set(key,s)};
  for(const [key,f] of [...frames].sort((a,b)=>a[0]<b[0]?-1:1)){let v=kv([f.layer,f.pre,f.sc].join("\t")),forms=Array.from({length:5},(_,n)=>f.L+f.u.repeat(n)+f.R),c=forms.map((t,n)=>(n===0||validCandidate(f.L,f.u,f.R,n,f.mode))?(v.get(t)||0):null);
    for(const [n,k] of Object.entries(f.n)){if(Number(n)>4||c[Number(n)]!==k)throw Error("Anchor frequency mismatch "+key+" "+n+" "+k+" "+c[Number(n)]);grow([f.layer,f.pre,f.mode,f.sc,f.u.repeat(Number(n))].join("\t"),Number(n),c)}
    out.push([key,Object.keys(f.n).sort().join(","),...forms,...c.map(v=>v===null?"NA":v)].join("\t"));
  }
  return {coverage,frames:"text\tprepis\tsegmentace\trozsah\tjednotka\tL\tR\tpozorovane_opakovane_delky\ttvar0\ttvar1\ttvar2\ttvar3\ttvar4\tn0\tn1\tn2\tn3\tn4\n"+out.join("\n")+"\n",summary:"text\tprepis\tsegmentace\trozsah\tkotva\tramce\tsegmentacne_pripustne_1\tn0_nalezen\tn1_nalezen\tn123_nalezen\tn1234_nalezen\n"+[...summary].sort((a,b)=>a[0]<b[0]?-1:1).map(([k,s])=>[k,...Object.values(s)].join("\t")).join("\n")+"\n"};
}
const root=process.argv[2]||".",dest=process.argv[3]||".";
function readChecked(file,expected){const b=fs.readFileSync(path.join(root,file));if(crypto.createHash("sha256").update(b).digest("hex")!==expected)throw Error("SHA mismatch "+file);return b.toString("utf8")}
const sourceFiles=[["data/ZL3b-n.txt","bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"],["data/IT2a-n.txt","7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5"]];
const cats=[["poznamky-dasa/katalog-opakovanych-skupin-v2.tsv","66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc"],["poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv","3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54"]];
const allowed=new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73]);
const src=sourceFiles.map(([f,h])=>readChecked(f,h).split(/\r?\n/).filter(l=>allowed.has(Number(/^<f(\d+)/.exec(l)?.[1]))).join("\n"));
const result=runSingle(src,cats.map(([f,h])=>readChecked(f,h)),s=>crypto.createHash("sha256").update(s).digest("hex"));
for(const k of ["frames","summary"])fs.writeFileSync(path.join(dest,"jednoduche-varianty-v2-"+k+".tsv"),result[k]);
console.log(JSON.stringify(result.coverage,null,2));
