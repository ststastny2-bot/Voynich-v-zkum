# Run beside the pinned parsers and two public IVTFF files.
# This is a count audit, not a #7/#8 statistical replay.
from pathlib import Path
import ast, collections, hashlib, json, re
import test_parser_oprava as new
tree=ast.parse(Path("test_lag2_v2.py").read_text())
names={"FOLIO_RE","HEADER_RE"}
keep=[n for n in tree.body if
 (isinstance(n,ast.FunctionDef) and n.name in {"parse_file","triples_of"}) or
 (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in n.targets))]
legacy={"collections":collections,"re":re,"section_of":lambda x:"unused"}
exec(compile(ast.Module(keep,[]),"<legacy parser>","exec"),legacy)
results={}
for file in ("ZL3b-n.txt","IT2a-n.txt"):
 raw=Path(file).read_bytes()
 lines,st=new.parse_file_corrected(file)
 triples=new.triples_of_corrected(lines)
 old=legacy["triples_of"](legacy["parse_file"](file))
 keys={(l["page"],l["line_in_page"]):l["locus"] for l in lines}
 ty=collections.Counter()
 for t in triples:
  typ=keys[(t["page"],t["line_in_page"])].rsplit(",",1)[-1]
  if typ.startswith("!"):ty["!"]+=1
  if len(typ)>1:ty[typ[1]]+=1
 selected=[s for s in raw.decode("utf-8").splitlines() if re.match(r"^<f\d+[rv]\d*\.\d+,",s)]
 punctuation=collections.Counter()
 for s in selected:
  body=s.split(">",1)[1]
  blocks=re.findall(r"\{[^}]*\}",body)
  punctuation["raw_brace_groups"]+=len(blocks)
  punctuation["raw_drawing_gaps"]+=body.count("<->")+body.count("<~>")
  punctuation["raw_extended_char_codes"]+=len(re.findall(r"@\d{3};",body))
 results[file]={"sha256":hashlib.sha256(raw).hexdigest(),
  "old_n":len(old),"pinned_first_repair_n":len(triples),
  "difference":len(old)-len(triples),"pinned_triples_by_locus_type":dict(sorted(ty.items())),
  "pinned_comma_slots":st["n_comma_barriers"],"pinned_noncomma_barrier_reason_counts":st["n_barrier_by_reason"],
  "raw_marks_exploratory":dict(punctuation),
  "scope":"Whole-source inventory; raw mark counts are not exclusive triple losses."}
print(json.dumps(results,indent=2,ensure_ascii=False))
