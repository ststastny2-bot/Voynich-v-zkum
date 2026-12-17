// Run with Node.js: node audit-parser2.mjs ZL3b-n.txt IT2a-n.txt
import {readFileSync} from "node:fs";
for (const path of process.argv.slice(2)) console.log(path, audit(readFileSync(path,"utf8")));
function audit(data) {
  function extract(strict) {
    const triples=new Set(); let rows=0, coded=0, changedSlots=0;
    for (const [i,line] of data.split(/\r?\n/).entries()) {
      const m=line.match(/^<(f\d+[rv]\d*)[^>]*?,[^A-Za-z]*P[^>]*>(.*)$/);
      if(!m) continue;
      rows++;
      const s=m[2].replace(/<[-~]>/g,",").replace(/<[^>]*>/g,"")
        .replace(/@\d+;/g, strict?"\u0001":"")
        .replace(/\{([^{}]*)\}/g,(_,p)=>p.includes("\u0001")?"\u0001":p.match(/[a-z]/gi)?.join("")??"?")
        .replace(/\[[^\]]*\]/g,"?");
      let slot=0, last=[];
      for (const [idx,seg] of s.split(",").entries()) {
        if(idx){slot++;last=[];}
        for(const t of seg.trim().split(/[.\s!%$]+/)) {
          if(!t)continue;
          if(t.includes("\u0001"))changedSlots++;
          if(/^[a-z]+$/i.test(t)){
            last.push(t.toLowerCase());
            if(last.length>=3)triples.add(JSON.stringify([i,slot-2,...last.slice(-3)]));
          }else last=[];
          slot++;
        }
      }
      if(/@\d+;/.test(m[2].replace(/<[^>]*>/g,"")))coded++;
    }
    return {triples,rows,coded,changedSlots};
  }
  const a=extract(false), b=extract(true);
  return {rows:a.rows,rowsWithExtendedCodes:a.coded,strictBarrierSlots:b.changedSlots,deleteCodes:a.triples.size,barrierCodes:b.triples.size,removed:[...a.triples].filter(t=>!b.triples.has(t)).length,added:[...b.triples].filter(t=>!a.triples.has(t)).length};
}
