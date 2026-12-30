// Popisné L/R/LR; 30.12.2026. Pouze dva auditované katalogy v2, žádné surové přepisy.
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto");
function analyze(inputs) {
  const groups=["aa","dd","ee","hh","ii","ll","mm","oo","rr","ss","eee","iii","chch","eeee"];
  const rows=[];
  for(let i=0;i<2;i++){
    const [head,...lines]=inputs[i].trimEnd().split("\n"), cols=head.split("\t");
    if(lines.length!==[5594,1017][i])throw Error("Bad catalog size");
    for(const line of lines){
      const parts=line.split("\t");if(parts.length!==cols.length)throw Error("Bad row");
      const r=Object.fromEntries(cols.map((c,j)=>[c,parts[j]])); 
      if(!groups.includes(r.skupina_EVA))throw Error("Unknown group");
      const f=Number(/^f(\d+)/.exec(r.folio)?.[1]);
      if(![3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108].includes(f)&&!(i===1&&[71,72,73].includes(f)))throw Error("Non permitted folio");
      if(r.L+r.skupina_EVA+r.R!==r.tvar_EVA||r.L+r.R!==r.LR_bez_skupiny)throw Error("Bad decomposition");
      r.kind=i===0?"P":"labels";r.scopes=["all","section:"+r.oddil];
      if(i===1){r.scopes.push("locus:"+r.typ_lokusu);if(r.oddil==="A"){r.scopes.push("panel:"+r.folio,"zodiac:"+r.typ_lokusu);if(["f72r3","f73r"].includes(r.folio))r.scopes.push("water_available:"+r.typ_lokusu);else r.scopes.push("other_zodiac:"+r.typ_lokusu);}}
      rows.push(r);
    }
  }
  const summaries=new Map(),lengths=new Map(),contexts=new Map(),pairs=new Map();
  function add(map,key,seed,fn){const s=map.get(key)||seed;fn(s);map.set(key,s)}
  const metrics=["L","R","LR"],fields=["L","R","LR_bez_skupiny"];
  for(const r of rows)for(const scope of r.scopes) {
    const base=[r.kind,r.prepis,r.vrstva,scope,r.skupina_EVA], key=base.join("\t");
    add(summaries,key,{n:0,types:new Set(),pos:[0,0,0,0],m:[[0,0],[0,0],[0,0]]},s=>{
      s.n++;s.types.add(r.tvar_EVA);s.pos[!r.L&&!r.R?3:!r.L?0:!r.R?2:1]++;
      metrics.forEach((m,j)=>{if(r[fields[j]]){s.m[j][1]++;s.m[j][0]+=+(Number(r[m+"_samostatny_n"])>0)}})
    });
    metrics.forEach((m,j)=>{let fragment=r[fields[j]];if(!fragment)return;let f=Number(r[m+"_samostatny_n"]);if(!Number.isInteger(f)||f<0)throw Error("Bad frequency");
      const len=Math.min(fragment.length,6), freq=f===0?"0":f===1?"1":f<=4?"2-4":"5+";
      for(const band of ["all",freq])add(lengths,[...base,m,len===6?"6+":len,band].join("\t"),{n:0,found:0},s=>{s.n++;s.found+=+(f>0)});
      add(contexts,[...base,m,fragment].join("\t"),{n:0,f,types:new Set()},s=>{if(s.f!==f)throw Error("Inconsistent dictionary");s.n++;s.types.add(r.tvar_EVA)});
    });
    // Exact frame is the pair (L,R), not concatenated LR: prevents boundary shifts.
    add(pairs,[r.kind,r.prepis,r.vrstva,scope,r.L,r.R].join("\t"),new Map(),s=>s.set(r.skupina_EVA,(s.get(r.skupina_EVA)||0)+1));
  }
  const sort=(m)=>[...m].sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
  const tsv=(header,lines)=>header+"\n"+lines.join("\n")+"\n";
  const sum=tsv("text\tprepis\tsegmentace\trozsah\tskupina\tbehy\ttvary\tzacatek\tvnitrni\tkonec\tcely\tL_nalezeno\tL_neprazdne\tR_nalezeno\tR_neprazdne\tLR_nalezeno\tLR_neprazdne",sort(summaries).map(([k,s])=>[k,s.n,s.types.size,...s.pos,...s.m.flat()].join("\t")));
  const len=tsv("text\tprepis\tsegmentace\trozsah\tskupina\tcast\tdelka_EVA\tcetnost_samostatneho_tokenu\tbehy\tnalezeno",sort(lengths).map(([k,s])=>[k,s.n,s.found].join("\t")));
  const con=tsv("text\tprepis\tsegmentace\trozsah\tskupina\tcast\tfragment\tbehy\trozdilne_tvary\tsamostatny_token_n",sort(contexts).map(([k,s])=>[k,s.n,s.types.size,s.f].join("\t")));
  const pair=tsv("text\tprepis\tsegmentace\trozsah\tL\tR\tskupiny_a_pocty",sort(pairs).filter(([k,s])=>s.size>1).map(([k,s])=>[k,sort(s).map(([g,n])=>g+":"+n).join(",")].join("\t")));
  return {sum,len,con,pair,rows:rows.length};
}
const root=process.argv[2]||".", dest=process.argv[3]||".";
const files=["katalog-opakovanych-skupin-v2.tsv","katalog-opakovanych-skupin-v2-stitky.tsv"];
const hashes=["66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc","3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54"];
const inputs=files.map((f,i)=>{const b=fs.readFileSync(path.join(root,"poznamky-dasa",f));if(crypto.createHash("sha256").update(b).digest("hex")!==hashes[i])throw Error("SHA mismatch "+f);return b.toString("utf8")});
const result=analyze(inputs);
for(const [k,s] of Object.entries(result))if(typeof s==="string")fs.writeFileSync(path.join(dest,"okoli-skupin-v2-"+k+".tsv"),s);
console.log("Rows:",result.rows);
