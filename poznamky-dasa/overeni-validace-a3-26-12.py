import os, re, json, concurrent.futures, time
from pathlib import Path
import test_kody_ukonu_dodatekA as S

# No analysis or parsing of reserved folia: admit only the locked calibration set.
CAL = {}
for name in ("ZL3b","IT2a"):
    with open(f"data/{name}-n.txt", encoding="utf-8") as fh:
        raw = []
        for line in fh:
            m = re.match(r'^<f(\d+)[rv]', line)
            if m and int(m.group(1)) in S.CALIB:
                raw.append(line)
    lines = S.parse_lines_r4(raw)
    assert {x["fnum"] for x in lines} == set(S.CALIB)
    assert S.triples_r4(lines) == S.EXPECT_TRIPLES[name]["calib"]
    CAL[name] = lines
    print(name, "calibration pairs", len(S.pairs_from_lines(lines)), flush=True)
F120, nblocks = S.f120_pairs("data-historicke/F120_dipl.txt")
assert (len(F120),nblocks)==(21503,390)
REF = json.load(open("test-kody-ukonu-dodatekA-validace.json"))
def job(t):
    f,name,k,pos = t
    t0=time.monotonic()
    if name=="F120":
        res=S.crossfit_f120(F120,f,"fwd",pos,split_kind="half" if k=="N4" else "odd_even")
    else:
        lines=CAL[name]
        if k=="P+_rep": lines=S.inject_codes(lines,f)
        elif k=="P+_stredni": lines=S.inject_codes(lines,f,p=S.P_STREDNI,seed=S.SEED_P_STREDNI)
        elif k=="P+_slaby": lines=S.inject_codes(lines,f,p=S.P_SLABY,seed=S.SEED_P_SLABY)
        elif k=="P+_poz": lines=S.inject_positional(lines,f)
        elif k=="N3": lines=S.generate_bigram(lines)
        elif k=="N5": lines=S.generate_bigram(lines,seed=S.SEED_N5)
        elif k=="N7": lines=S.shuffle_lines(lines,seed=S.SEED_N7)
        pairs=S.pairs_from_lines(lines)
        res=S.crossfit(pairs,f,"fwd",pos,feat_kind="dy" if k=="N2" else "var")
    exp = REF["validace"][f][name][k]
    if pos: exp=exp["pos"]
    obs={x:res[x] for x in ("dll","dll_star","n_eval")}
    for d, ks in [("null_star",["p95","p2.5","p97.5"]),("boot_star",["p2.5","p97.5"])]:
        for x in ks: obs[f"{d}.{x}"]=res[d][x]
    diffs={x:abs(v-(exp[x.split(".",1)[0]][x.split(".",1)[1]] if "." in x else exp[x])) for x,v in obs.items()}
    return {"job":t,"values":obs,"max_diff":max(diffs.values()),"seconds":round(time.monotonic()-t0,1)}
if __name__=="__main__":
    jobs=[]
    # prioritize the mandatory gates and the F120 reproduction difference.
    for f in ("i","e"):
        for k,pos in [("N4",False),("N4",True),("N6",False),("N6",True)]:
            jobs.append((f,"F120",k,pos))
    for k in ("P+_stredni","P+_rep","N1","N2","N3","N5","N7","P+_slaby","P+_poz"):
        for f in ("i","e"):
            for name in ("ZL3b","IT2a"):
                for pos in (False,True):
                    jobs.append((f,name,k,pos))
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as pool, open("rerun_results.jsonl","w",buffering=1) as out:
        futures=[pool.submit(job,t) for t in jobs]
        for fut in concurrent.futures.as_completed(futures):
            try:
                rec=fut.result()
                print(rec["job"],"maxdiff",rec["max_diff"],"sec",rec["seconds"],flush=True)
                out.write(json.dumps(rec)+"\n")
            except Exception as e:
                print("ERROR",repr(e),flush=True)
