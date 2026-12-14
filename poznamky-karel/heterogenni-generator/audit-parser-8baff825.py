import json
import test_parser_oprava as p
cases=[
("ligature","f11r.2,+P0","aa.b{ch}b.cc",1,0),
("unreadable","f11r.3,+P0","aa.bb.?.cc.dd.ee",1,3),
("alternative","f11r.4,+P0","aa.b[o:a]b.cc.dd.ee",1,2),
("comma","f11r.5,+P0","aa.bb,cc.dd.ee",1,2),
("drawing","f11r.6,+P0","aa.bb<->cc.dd.ee",1,2),
("drawing_uneven","f11r.6,+P0","aa.bb<~>cc.dd.ee",1,2),
("comment","f11r.7,+P0","aa<! editorial>.bb.cc",1,0),
("label_other_locator","f11r.8,+L0","aa.bb.cc",0,None),
("circle","f11r.9,@Cc","aa.bb.cc",0,None),
("radius","f11r.10,@Ri","aa.bb.cc",0,None),
("first_last_unknown","f11r.11,+P0","?.aa.bb.cc.?",1,1),
("nonexistent","f11r.14,!P0","aa.bb.cc",0,None),
("high_ascii_word","f11r.15,+P0","aa.b@137;b.cc",0,None),
("high_ascii_slot","f11r.16,+P0","aa.@137;.bb.cc",0,None),
]
out={}
for name,locus,txt,n,pos in cases:
 lines,tr=p._triples_of_text(locus,txt)
 got=[(x["pos"],x["a"],x["b"],x["c"]) for x in tr]
 out[name]={"pass":len(tr)==n and (not n or tr[0]["pos"]==pos),
            "expected_n":n,"expected_pos0":pos,"actual_triples":got,
            "actual_slots":lines[0]["slots"]}
print(json.dumps({"author_tests_pass":p.run_tests(False),"audit":out},indent=2,ensure_ascii=False))
