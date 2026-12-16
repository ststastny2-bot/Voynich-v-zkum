/* Issue #12. Node 18+: node repeats.js ZL3b-n.txt IT2a-n.txt [historical.tsv ...]
   Historical TSV columns: witness<TAB>physical-line<TAB>tokens separated by spaces.
   Use ? inside uncertain tokens; never supply a normalised edition as original.
   One witness & text stratum per TSV; repeated lines/versions are not independent.
   Case-fold and NFC for historical letters; retain long s, no forced letter mapping.
   EVA ASCII mode counts transliteration units, not manuscript glyph identities. */
function eva(text) {
  let page='', group='', out=new Map();
  for(const row of text.split(/\r?\n/)){
    const header=row.match(/^<([^,>]+)>\s+<!/);
    if(header){page=header[1];group=row.match(/\$L=([AB])\b/)?.[1]||'';continue;}
    const r=row.match(/^<([^,>]+),.[P](?:0|t)>\s*(.*)$/);
    if(!r||!group||!r[1].startsWith(page+'.'))continue;
    let s=r[2].replace(/<(?:%|\$)>/g,'').replace(/<![^>]*>/g,'?')
      .replace(/<[^>]*>/g,'|').replace(/\[[^\]]*\]|\{[^}]*\}/g,'?');
    // Dot/illustration breaks are boundaries; a comma is uncertain, not split.
    const all=s.split(/[.|\s]+/).filter(Boolean);
    out.set(r[1],{block:page,group,all,valid:w=>/^[a-z]+$/.test(w)});
  }
  return out;
}
function historical(text){
  return text.trim().split(/\r?\n/).filter(l=>l&&!l.startsWith('#')).map(l=>{
    const [block,line,s]=l.split('\t'); if(!s||!line||!block)throw Error('Bad TSV line');
    return {block,all:s.toLowerCase().normalize('NFC').trim().split(/\s+/),valid:w=>/^(?:\p{L}\p{M}*)+$/u.test(w)};
  });
}
function stats(rows){
 const t={rows:0,total:0,rejected:0,repeated:0,lengths:{},suffix2:{},runs:{},exact2ByTail:{},profiles:{},blocks:0};
 const blocks=new Set();const inc=(x,k,n=1)=>x[k]=(x[k]||0)+n;
 for(const {block,all,valid} of rows){
   blocks.add(block); t.rows++;
   for(const w of all){
     if(!valid(w)){t.rejected++;continue;}
     const a=w.match(/\p{L}\p{M}*/gu)||[], len=a.length;
     t.total++; const b=t.lengths[len]??={total:0,repeated:0}; b.total++;
     if(len>=2)inc(t.suffix2,a.slice(-2).join(''));
     let yes=false;
     for(let i=0;i<len;){
       let j=i+1;while(j<len&&a[j]===a[i])j++;
       if(j-i>=2){
         yes=true;inc(t.runs,j-i);
         if(j-i===2){
           inc(t.exact2ByTail,len-j);
           const p=t.profiles[a[i]]??={total:0,left:{},right:{},tail:{}};p.total++;
           inc(p.left,a[i-1]??'^');inc(p.right,a[j]??'$');inc(p.tail,len-j);
         }
       } i=j;
     }
     if(yes){t.repeated++;b.repeated++;}
   }
 }
 t.blocks=blocks.size;return t;
}
function compare(z,i){
 const a=eva(z),b=eva(i);
 const ix=[...a.keys()].filter(k=>b.get(k)?.group===a.get(k).group);
 return Object.fromEntries(['A','B'].map(g=>[g,
   [a,b].map(m=>stats(ix.map(k=>m.get(k)).filter(r=>r.group===g)))]));
}
if(typeof require==='function'&&require.main===module){
 const fs=require('node:fs');const f=p=>fs.readFileSync(p,'utf8');
 const [z,i,...h]=process.argv.slice(2);
 if(!z||!i)throw Error('Provide ZL3b and IT2a');
 console.log(JSON.stringify({eva:compare(f(z),f(i)),historical:Object.fromEntries(h.map(p=>[p,stats(historical(f(p)))]))},null,2));
}
