"""Exploratory k/t check; run from any dir with repository data in ../data.
No evaluation folio content is parsed. Frozen criteria: kt-prefix-kriteria-2026-12-30.md.
"""
import hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WL = ROOT / "poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(WL) == "a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c"
wl = json.loads(WL.read_text())
allowed = set(wl["kalibracni_folia"])
assert len(allowed) == 19 and allowed.isdisjoint(wl["hodnotici_folia"]) and allowed.isdisjoint(wl["rozsirujici_folia"])
prefixes = ["", "qo", "o", "y", "l", "ol"]
middles = ["k", "t"]
ends = ["ar", "or", "al", "ol", "ain", "aiin", "am", "y"]
shapes = {p+m+e:(p,m,e) for p in prefixes for m in middles for e in ends}
assert len(shapes) == 96
expected = {"ZL3b":("bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",753,5412),
            "IT2a":("7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5",752,6292)}
def cell(p,m):
    return (0 if p in ("l","ol") else 2)+(m=="t")
def odds(a,b,c,d):
    return (a*d)/(b*c) if b*c else None
def summarize(name):
    file = ROOT / "data" / (name+"-n.txt")
    digest, nlines, ntoks = expected[name]
    assert sha(file) == digest
    lines = tokens = 0
    vocab = Counter()
    strata = defaultdict(lambda: [0]*4)
    folio = defaultdict(lambda: [0]*4)
    prefix = {p: [0,0] for p in prefixes}
    table = [0]*4
    with file.open() as f:
        for line in f:
            h = re.match(r"^<f(\d+)", line)
            if not h or int(h[1]) not in allowed:
                continue
            # From this point on the folio is explicitly allowed.
            pm = re.match(r"^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$", line)
            if not pm:
                continue
            lines += 1
            fo = int(pm[1])
            body = re.sub(r"<%>|<\$>", "", pm[4])
            for s in re.split(r"\.|<->|<~>", body):
                s = s.strip()
                if not re.fullmatch(r"[a-z]+", s):
                    continue
                tokens += 1
                if s not in shapes:
                    continue
                p,m,e = shapes[s]
                vocab[s] += 1
                i = cell(p,m)
                table[i] += 1
                prefix[p][m=="t"] += 1
                folio[fo][i] += 1
                strata[fo,e][i] += 1
    assert (lines,tokens) == (nlines,ntoks), (name, lines,tokens)
    info = {}
    info_folia = set()
    num = den = 0.
    for (fo,e), (a,b,c,d) in sorted(strata.items()):
        n = a+b+c+d
        if min(a+b,c+d,a+c,b+d) == 0:
            continue
        num += a*d/n
        den += b*c/n
        info[f"f{fo}:{e}"] = [a,b,c,d]
        info_folia.add(fo)
    or_mh = num/den if den else None
    a,b,c,d = table
    matrix = {s:vocab[s] for s in shapes}
    return dict(sha256=digest, lines=lines, tokens=tokens, observed_types=len(vocab), family_tokens=sum(vocab.values()),
                matrix=matrix, prefix=prefix, table_order=["l/ol k","l/ol t","other k","other t"], table=table,
                odds_ratio=odds(*table), mh_odds_ratio=or_mh, mh_numerator=num,mh_denominator=den,
                informative_strata=len(info), informative_folia=sorted(info_folia), strata_all={f"f{fo}:{e}":v for (fo,e),v in sorted(strata.items())},
                strata_informative=info, per_folio=dict(sorted(folio.items())))

def main():
    out = {name:summarize(name) for name in expected}
    def enough(r):
        return r["table"][1]>=5 and len(r["informative_folia"])>=5
    support = all(enough(r) and r["odds_ratio"] is not None and r["mh_odds_ratio"] is not None and min(r["odds_ratio"],r["mh_odds_ratio"])>=2 for r in out.values())
    opposite = all(enough(r) and r["odds_ratio"] is not None and r["mh_odds_ratio"] is not None and max(r["odds_ratio"],r["mh_odds_ratio"])<=1 for r in out.values())
    result = {"scope":"19 calibration folia only; descriptive", "threshold_support_met":support,"threshold_opposite_met":opposite,
              "verdict":"descriptive support, not confirmation" if support else "descriptive opposite" if opposite else "inconclusive",
              "calibration_folia":sorted(allowed),"results":out}
    p=Path(__file__).with_name("kt-prefix-calib-2026-12-30.json")
    p.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    for name,r in out.items():
        print(name, {k:r[k] for k in ("lines","tokens","observed_types","family_tokens","prefix","table","odds_ratio","mh_odds_ratio","informative_strata","informative_folia")})
    print(result["verdict"])
if __name__ == "__main__":
    main()
