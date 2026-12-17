// node audit-parser2-klice.mjs data/ZL3b-n.txt data/IT2a-n.txt
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
for (const path of process.argv.slice(2)) {
  const keys=[], dup=new Map();
  for (const line of readFileSync(path,"utf8").split(/\r?\n/)) {
    const m=line.match(/^<(f\d+[rv]\d*[^>]*?,[^A-Za-z]*P[^>]*)>(.*)$/);
    if (!m) continue;
    const [, locus, raw]=m, d=dup.get(locus)??0;
    dup.set(locus,d+1);
    const s=raw.replace(/<[-~]>/g,",").replace(/<[^>]*>/g,"")
      .replace(/@\d+;/g,"\u0001")
      .replace(/\{([^{}]*)\}/g,(_,p)=>p.includes("\u0001")?"\u0001":p.match(/[a-z]/gi)?.join("")??"?")
      .replace(/\[[^\]]*\]/g,"?");
    let slot=0, last=[];
    for(const [idx,seg] of s.split(",").entries()) {
      if(idx){slot++;last=[];}
      for(const token of seg.trim().split(/[.\s!%$]+/)) {
        if(!token)continue;
        if(/^[a-z]+$/i.test(token)){
          last.push(token.toLowerCase());
          if(last.length>=3)keys.push(`${locus}|${d}|${slot-2}|${last.slice(-3).join(" ")}`);
        }else last=[];
        slot++;
      }
    }
  }
  console.log(path,keys.length,createHash("sha256").update(keys.sort().join("\n"),"utf8").digest("hex"));
}
