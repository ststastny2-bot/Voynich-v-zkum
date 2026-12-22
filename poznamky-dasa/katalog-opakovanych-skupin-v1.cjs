// Reprodukce katalogu v1; Node.js, bez externích balíčků.
// Spustit z libovolného místa: node poznamky-dasa/katalog-opakovanych-skupin-v1.cjs
const fs=require('node:fs');
const path=require('node:path');
function buildCatalogue(inputs){
  const fil=new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108]);
  const parts=["H","B","S58","R"];
  const header=["prepis","vrstva","oddil","folio","radek","pozice_segmentu","tvar_EVA","skupina_EVA","pocet_opakovani","offset_znaku_0","L","R","LR_bez_skupiny","L_samostatny_n","R_samostatny_n","LR_samostatny_n","predchozi_jisty","nasledujici_jisty","original"];
  let rows=[],all={},summary={};
  for(const [name,src] of Object.entries(inputs)){
    const tokens=[],vocab=new Map(),den=Object.fromEntries(parts.map(k=>[k,0]));let rejected=0,lines=0;
    for(const line of src.split(/\r?\n/)){
      const m=line.match(/^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/);
      if(!m||!fil.has(+m[1]))continue;
      lines++;const fol=+m[1],page=`f${m[1]}${m[2]}`,loc=`${page}.${m[3]}`;
      const section=fol===58?"S58":[82,84].includes(fol)?"B":[106,108].includes(fol)?"R":"H";
      const arr=m[4].replace(/<%>|<\$>/g,"").split(/(\.|<->|<~>)/).map(s=>s.trim());
      const valid=s=>typeof s==="string"&&/^[a-z]+$/.test(s);
      for(let j=0;j<arr.length;j+=2){
        if(!valid(arr[j])){rejected++;continue}
        const t=arr[j],slot=j/2+1;
        tokens.push({t,page,loc,section,slot,prev:j>=2&&arr[j-1]==="."&&valid(arr[j-2])?arr[j-2]:"",next:j+2<arr.length&&arr[j+1]==="."&&valid(arr[j+2])?arr[j+2]:""});
        vocab.set(t,(vocab.get(t)??0)+1);den[section]++;
      }
    }
    const local={A:{},B:{}};all[name]={denom:den,N:tokens.length,lines,rejected};
    for(const x of tokens){
      for(const mode of ["A","B"]){
        const arr=mode==="A"?x.t.split(""):x.t.match(/c[ktpf]h|ch|sh|[a-z]/g);
        let offset=0;
        for(let i=0;i<arr.length;){
          let j=i+1;while(j<arr.length&&arr[j]===arr[i])j++;
          const g=arr[i].repeat(j-i),end=offset+g.length;
          if(j-i>=2){
            const L=x.t.slice(0,offset),R=x.t.slice(end),LR=L+R;
            rows.push([name,mode,x.section,x.page,x.loc,x.slot,x.t,g,j-i,offset,L,R,LR,L?(vocab.get(L)??0):"",R?(vocab.get(R)??0):"",LR?(vocab.get(LR)??0):"",x.prev,x.next,"NEOVERENO"]);
            const a=local[mode][g]??={runs:0,tokens:new Set(),types:new Set(),rowTypes:new Set(),by:Object.fromEntries(parts.map(k=>[k,new Set()])),L:0,Ln:0,R:0,Rn:0,LR:0,LRn:0,prev:0,next:0};
            const key=x.loc+":"+x.slot;
            a.runs++;a.tokens.add(key);a.types.add(x.t);a.rowTypes.add(x.loc+"|"+x.t);a.by[x.section].add(key);
            if(L){a.Ln++;if(vocab.has(L))a.L++}if(R){a.Rn++;if(vocab.has(R))a.R++}if(LR){a.LRn++;if(vocab.has(LR))a.LR++}if(x.prev)a.prev++;if(x.next)a.next++;
          }
          offset=end;i=j;
        }
      }
    }
    summary[name]=local;
  }
  const tsv=[header,...rows].map(r=>r.join("\t")).join("\n")+"\n";
  const groups=[...new Set(Object.values(summary).flatMap(v=>Object.values(v).flatMap(x=>Object.keys(x))))].sort();
  const report={all,rows:rows.length,groups,summary:{}};
  for(const [name,modes] of Object.entries(summary)){
    report.summary[name]={};
    for(const [mode,entries] of Object.entries(modes)){
      report.summary[name][mode]={};
      for(const [g,a] of Object.entries(entries)){
        const other=Object.keys(summary).find(k=>k!==name),b=summary[other]?.[mode]?.[g];
        report.summary[name][mode][g]={runs:a.runs,tokens:a.tokens.size,types:a.types.size,by:Object.fromEntries(parts.map(k=>[k,a.by[k].size])),L:`${a.L}/${a.Ln}`,R:`${a.R}/${a.Rn}`,LR:`${a.LR}/${a.LRn}`,prev:a.prev,next:a.next,rowTypes:a.rowTypes.size,matched:b?[...a.rowTypes].filter(x=>b.rowTypes.has(x)).length:0};
      }
    }
  }
  return {tsv,report};
}
const inputs=Object.fromEntries(['ZL3b','IT2a'].map(name=>[name,fs.readFileSync(path.resolve(__dirname,'../data/'+name+'-n.txt'),'utf8')]));
const result=buildCatalogue(inputs);
fs.writeFileSync(path.join(__dirname,'katalog-opakovanych-skupin-v1.tsv'), result.tsv,'utf8');
console.log(JSON.stringify(result.report,null,2));
