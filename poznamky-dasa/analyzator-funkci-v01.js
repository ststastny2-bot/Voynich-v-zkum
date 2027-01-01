/* Voynich – strukturální profil v0.1. Popisná sonda, nikoli dekodér. */
(function(root){
  "use strict";
  const allowed=new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108]);
  const sec=f=>f===58?"S58":[82,84].includes(f)?"B":[106,108].includes(f)?"R":"H";
  const glyphs=w=>w.match(/c[ktpf]h|ch|sh|[a-z]/g)||[];
  function parse(lines){
    const rows=[];
    for (const l of lines){
      const m=l.match(/^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/);
      if(!m||!allowed.has(+m[1]))continue;
      const body=m[4].replace(/<%>|<\$>/g,"");
      const barrier=/<->|<~>/.test(body);
      const slots=body.split(/\.|<->|<~>/).map(w=>w.trim()).map(w=>/^[a-z]+$/.test(w)?glyphs(w):null);
      rows.push({folio:"f"+m[1]+m[2],id:"f"+m[1]+m[2]+"."+m[3],section:sec(+m[1]),barrier,slots});
    }
    return rows;
  }
  function matches(g,query){
    const out=[]; const repeated=query.every(x=>x===query[0]);
    for(let i=0;i+query.length<=g.length;i++){
      if(!query.every((q,j)=>g[i+j]===q))continue;
      if(repeated&&(g[i-1]===query[0]||g[i+query.length]===query[0]))continue;
      out.push(i);i+=query.length-1;
    }
    return out;
  }
  function add(o,k,n=1){o[k]=(o[k]||0)+n}
  function key(l,r){return JSON.stringify([l,r])}
  function linePosition(row,j){
    if(row.barrier)return "nejistá";
    if(row.slots.length===1)return "jednoslovný";
    return j===0?"začátek":j===row.slots.length-1?"konec":"vnitřek"
  }
  function wordPosition(n,i,len){return len===n?"celé":i===0?"začátek":i+len===n?"konec":"vnitřek"}
  function analyze(rows,query,section="all"){
    if(!/^[a-z]+$/.test(query))throw Error("Zadej malá písmena EVA, např. qo, ee, iii.");
    const q=glyphs(query),pos={},rowPos={},base={},left={},right={},sections={},dict=new Map(),frames=new Map(),examples=[];
    let tokens=0,hitTokens=0,occ=0,positTokens=0,rejected=0;const folios=new Set();
    for(const row of rows){
      if(section!=="all"&&row.section!==section)continue;
      const s=sections[row.section]??={tokens:0,hits:0};folios.add(row.folio.replace(/[rv].*$/,""));
      row.slots.forEach((g,j)=>{
        if(!g){rejected++;return}
        tokens++;s.tokens++;
        const word=g.join("");dict.set(word,(dict.get(word)||0)+1);
        const rp=linePosition(row,j);add(base,rp);
        const hits=matches(g,q);if(!hits.length)return;
        hitTokens++;s.hits++;add(rowPos,rp);if(["začátek","vnitřek","konec"].includes(rp))positTokens++;
        for(const i of hits){
          occ++;add(pos,wordPosition(g.length,i,q.length));add(left,g[i-1]||"#");add(right,g[i+q.length]||"#");
          const l=g.slice(0,i).join(""),r=g.slice(i+q.length).join("");const k=key(l,r);const frame=frames.get(k)||{l,r,occ:0};frame.occ++;frames.set(k,frame);
          if(examples.length<150)examples.push({id:row.id,section:row.section,word,position:wordPosition(g.length,i,q.length),rowPosition:rp});
        }
      });
    }
    let alternates=[];
    if(q.every(x=>x===q[0]))for(const {l,r} of frames.values()){
      const n=[1,2,3].map(k=>{
        const target=l+q[0].repeat(k)+r;
        const g=glyphs(target),offset=glyphs(l).length;
        return matches(g,Array(k).fill(q[0])).includes(offset)?dict.get(target)||0:0;
      });
      if(n.filter(x=>x>0).length>=2)alternates.push({l,r,n});
    }
    alternates.sort((a,b)=>b.n.filter(x=>x>0).length-a.n.filter(x=>x>0).length||b.n.reduce((s,n)=>s+n,0)-a.n.reduce((s,n)=>s+n,0));
    const hints=[];
    if(occ<20)hints.push("Řídký výskyt: funkci zatím nelze odhadnout.");
    else {
      for(const [k,label] of [["začátek","počáteční prvek / kandidát předpony"],["konec","koncový prvek / kandidát zakončení"],["vnitřek","vnitroslovní prvek"],["celé","samostatný token"]])
        if((pos[k]||0)/occ>=.8)hints.push(label+": alespoň 80 % výskytů na této pozici.");
      if(!hints.length)hints.push("Smíšené pozice: jednoduchá poziční role není zřejmá.");
    }
    const baseEligible=["začátek","vnitřek","konec"].reduce((t,k)=>t+(base[k]||0),0);
    for(const k of ["začátek","konec"]){
      const a=positTokens?(rowPos[k]||0)/positTokens:0,b=baseEligible?(base[k]||0)/baseEligible:0;
      if(positTokens>=20&&b>0&&a>=2*b&&a-b>=.10)hints.push("Kandidát řádkové pozice: "+k+" řádku, "+(a/b).toFixed(1)+"× proti základní četnosti.");
    }
    if(alternates.some(x=>x.n.every(v=>v>0)))hints.push("Existují rámce 1/2/3: formální alternace, nikoli prokázané stupňování významu.");
    return {tokens,rejected,folios:folios.size,hitTokens,occ,pos,rowPos,base,left,right,sections,alternates,examples,hints};
  }
  function shuffle(rows,seed=19){
    let state=seed>>>0;
    const random=()=>{state=(1664525*state+1013904223)>>>0;return state/4294967296};
    return rows.map(r=>({...r,slots:r.slots.map(g=>{if(!g)return null;g=g.slice();for(let i=g.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[g[i],g[j]]=[g[j],g[i]]}return g})}));
  }
  root.VoynichEngine={parse,analyze,shuffle,glyphs,matches};
})(typeof globalThis!=="undefined"?globalThis:this);
