#!/usr/bin/env python3
"""Nezavisly test vazby: predchozi slovo konci -dy -> nasledujici slovo zacina qo-.
Vlastni kod od nuly. Data: ZL3b-n.txt (primarni), IT2a-n.txt (replikace).
Currier B (priblizne deleni, prevzato z test-karel-rl.md): folia
39, 40, 49-56, 75-86, 103-116. A = ostatni textova folia.
"""
import json, math, random, re
from collections import Counter, defaultdict

B_FOLIOS = set([39, 40] + list(range(49, 57)) + list(range(75, 87)) + list(range(103, 117)))

def parse(path):
    """Vrati seznam radku: dict(folio:int, locus:str, para:bool, tokens:list[str])."""
    lines = []
    folio = None
    with open(path, encoding="utf-8", errors="ignore") as f:
        for raw in f:
            if not raw.startswith("<f"):
                continue
            m = re.match(r"<f(\d+)[rv]", raw)
            if not m:
                continue
            folio = int(m.group(1))
            locus = raw.split(">", 1)[0][1:]
            para = "@P0" in raw or "*P0" in raw or "<%>" in raw
            text = raw.split(">", 1)[1] if ">" in raw else ""
            text = re.sub(r"<[^>]*>", " ", text)
            text = re.sub(r"\{[^}]*\}", " ", text)
            text = re.sub(r"\[[^\]]*\]", " ", text)
            text = re.sub(r"@\d+;", " ", text)
            text = re.sub(r"[!%$,]", " ", text)
            toks = [t for t in re.split(r"[\s.]+", text) if re.fullmatch(r"[a-z]+", t)]
            if toks:
                lines.append({"folio": folio, "locus": locus, "para": para, "tokens": toks})
    return lines

def pairs_same_line(lines, subset=None):
    """Sousedni dvojice na stejnem radku. subset: 'B'/'A'/None."""
    out = []
    for li, ln in enumerate(lines):
        if subset == "B" and ln["folio"] not in B_FOLIOS:
            continue
        if subset == "A" and ln["folio"] in B_FOLIOS:
            continue
        toks = ln["tokens"]
        for i in range(len(toks) - 1):
            out.append((toks[i], toks[i + 1], ln["folio"], li, i))
    return out

def pairs_stream(lines, subset=None):
    """Sousedni dvojice v proudu tokenu folia (vcetne pres konec radku)."""
    out = []
    by_folio = defaultdict(list)
    for ln in lines:
        if subset == "B" and ln["folio"] not in B_FOLIOS:
            continue
        if subset == "A" and ln["folio"] in B_FOLIOS:
            continue
        by_folio[ln["folio"]].append(ln)
    for fol, lns in by_folio.items():
        toks = []
        for ln in lns:
            toks.extend(ln["tokens"])
        for i in range(len(toks) - 1):
            out.append((toks[i], toks[i + 1], fol, -1, i))
    return out

def cross_line_pairs(lines, subset=None):
    """Posledni slovo radku -> prvni slovo dalsiho radku (stejne folio)."""
    out = []
    for a, b in zip(lines, lines[1:]):
        if a["folio"] != b["folio"]:
            continue
        if subset == "B" and a["folio"] not in B_FOLIOS:
            continue
        if subset == "A" and a["folio"] in B_FOLIOS:
            continue
        out.append((a["tokens"][-1], b["tokens"][0], a["folio"], -1, -1))
    return out

def cond_stats(pairs, prev_pred, next_pred):
    n_dy = sum(1 for p, _, *_ in pairs if prev_pred(p))
    n_not = len(pairs) - n_dy
    q_after_dy = sum(1 for p, q, *_ in pairs if prev_pred(p) and next_pred(q))
    q_after_not = sum(1 for p, q, *_ in pairs if not prev_pred(p) and next_pred(q))
    p_dy = q_after_dy / n_dy if n_dy else 0.0
    p_not = q_after_not / n_not if n_not else 0.0
    # ocekavana P(qo) pri nezavislosti = marginal
    p_marg = (q_after_dy + q_after_not) / len(pairs) if pairs else 0.0
    # binarni MI mezi prev_pred a next_pred (naty)
    mi = 0.0
    cells = [(q_after_dy, n_dy), (q_after_not, n_not)]
    tot = len(pairs)
    for qn, n in cells:
        for val, cnt in ((1, qn), (0, n - qn)):
            if cnt == 0:
                continue
            pxy = cnt / tot
            px = n / tot
            py = (q_after_dy + q_after_not) / tot if val == 1 else 1 - (q_after_dy + q_after_not) / tot
            mi += pxy * math.log(pxy / (px * py))
    return {"n": len(pairs), "n_prev": n_dy, "n_prev_not": n_not,
            "q_after_prev": q_after_dy, "q_after_not": q_after_not,
            "P_next_after_prev": round(p_dy, 4), "P_next_after_not": round(p_not, 4),
            "P_next_marginal": round(p_marg, 4), "ratio": round(p_dy / p_not, 3) if p_not else None,
            "lift_vs_marginal": round(p_dy / p_marg, 3) if p_marg else None,
            "MI_binary_nats": round(mi, 5)}

def cat_mi(pairs, prev_key, next_key):
    """MI mezi kategorickymi klici prev a next (naty)."""
    joint = Counter()
    px, py = Counter(), Counter()
    for p, q, *_ in pairs:
        a, b = prev_key(p), next_key(q)
        joint[(a, b)] += 1
        px[a] += 1
        py[b] += 1
    n = len(pairs)
    mi = 0.0
    for (a, b), c in joint.items():
        mi += (c / n) * math.log((c / n) / ((px[a] / n) * (py[b] / n)))
    return mi

def tvd(pairs, prev_pred, next_key):
    """TVD mezi distribuci next_key po prev_pred a po opaku."""
    c1, c2 = Counter(), Counter()
    for p, q, *_ in pairs:
        (c1 if prev_pred(p) else c2)[next_key(q)] += 1
    keys = set(c1) | set(c2)
    n1, n2 = sum(c1.values()), sum(c2.values())
    return 0.5 * sum(abs(c1[k] / n1 - c2[k] / n2) for k in keys) if n1 and n2 else 0.0

def perm_baseline(pairs, prev_pred, next_pred, n_perm=200, seed=42, mode="shuffle_next"):
    rng = random.Random(seed)
    prevs = [p for p, _, *_ in pairs]
    nexts = [q for _, q, *_ in pairs]
    vals = []
    for _ in range(n_perm):
        if mode == "shuffle_next":
            sh = nexts[:]
            rng.shuffle(sh)
            pr = [(p, q) for p, q in zip(prevs, sh)]
        elif mode == "shuffle_prev":
            sh = prevs[:]
            rng.shuffle(sh)
            pr = [(p, q) for p, q in zip(sh, nexts)]
        else:
            raise ValueError(mode)
        n_dy = sum(1 for p, _ in pr if prev_pred(p))
        qd = sum(1 for p, q in pr if prev_pred(p) and next_pred(q))
        vals.append(qd / n_dy if n_dy else 0.0)
    vals.sort()
    return {"mean": round(sum(vals) / len(vals), 4), "p95": round(vals[int(0.95 * len(vals))], 4),
            "max": round(vals[-1], 4), "n_perm": n_perm, "mode": mode}

def held_out(lines, seed=7):
    """Trenink na polovine folii B (stridave), test na druhe; i naopak."""
    folios = sorted({ln["folio"] for ln in lines if ln["folio"] in B_FOLIOS})
    half = {f: (i % 2 == 0) for i, f in enumerate(folios)}
    res = {}
    for train_even in (True, False):
        train = [ln for ln in lines if ln["folio"] in B_FOLIOS and half[ln["folio"]] == train_even]
        test = [ln for ln in lines if ln["folio"] in B_FOLIOS and half[ln["folio"]] != train_even]
        tr = pairs_same_line(train)
        te = pairs_same_line(test)
        # treninkove podminene distribuce prvnich 2 znaku
        from collections import Counter as C
        c_dy, c_not = C(), C()
        for p, q, *_ in tr:
            (c_dy if p.endswith("dy") else c_not)[q[:2]] += 1
        marg = C(q[:2] for _, q, *_ in tr)
        def loglik(pairs, cond, base):
            ll = 0.0
            for p, q, *_ in pairs:
                d = cond if p.endswith("dy") else base
                tot = sum(d.values())
                ll += math.log((d[q[:2]] + 0.5) / (tot + 0.5 * len(d)))
            return ll / len(pairs)
        # marginalni model: P(next start) bez ohledu na prev
        ll_cond = loglik(te, c_dy, c_not)
        ll_marg = 0.0
        tot = sum(marg.values())
        for _, q, *_ in te:
            ll_marg += math.log((marg[q[:2]] + 0.5) / (tot + 0.5 * len(marg)))
        ll_marg /= len(te)
        res["train_even" if train_even else "train_odd"] = {
            "n_train_pairs": len(tr), "n_test_pairs": len(te),
            "loglik_cond_per_pair": round(ll_cond, 4), "loglik_marginal_per_pair": round(ll_marg, 4),
            "delta_nats_per_pair": round(ll_cond - ll_marg, 4)}
    return res

def analyze(path, label):
    lines = parse(path)
    folios = {ln["folio"] for ln in lines}
    toks = [t for ln in lines for t in ln["tokens"]]
    out = {"label": label, "n_lines": len(lines), "n_folios": len(folios),
           "n_tokens": len(toks),
           "n_end_dy": sum(1 for t in toks if t.endswith("dy")),
           "n_start_qo": sum(1 for t in toks if t.startswith("qo")),
           "n_start_q": sum(1 for t in toks if t.startswith("q"))}
    is_dy = lambda p: p.endswith("dy")
    is_qo = lambda q: q.startswith("qo")
    is_q = lambda q: q.startswith("q")
    for subset in ("B", "A", None):
        name = subset or "ALL"
        pr = pairs_same_line(lines, subset)
        out[f"same_line_{name}"] = {
            "dy_qo": cond_stats(pr, is_dy, is_qo),
            "dy_q": cond_stats(pr, is_dy, is_q),
            "MI_end2_start2": round(cat_mi(pr, lambda p: p[-2:], lambda q: q[:2]), 4),
            "TVD_dy_vs_not_start2": round(tvd(pr, is_dy, lambda q: q[:2]), 4),
            "perm_baseline_dy_qo": perm_baseline(pr, is_dy, is_qo),
        }
        # ostatni koncovky: pro kazdou koncovku (posledni 2 znaky, n>=100) max P(qo|koncovka)
        ends = Counter(p[-2:] for p, _, *_ in pr)
        ranking = []
        for e, n in ends.items():
            if n < 100:
                continue
            sub = [q for p, q, *_ in pr if p[-2:] == e]
            ranking.append({"ending": e, "n": n, "P_qo": round(sum(1 for q in sub if q.startswith("qo")) / len(sub), 4),
                            "P_q": round(sum(1 for q in sub if q.startswith("q")) / len(sub), 4)})
        ranking.sort(key=lambda r: -r["P_qo"])
        out[f"same_line_{name}"]["ending_ranking_by_P_qo"] = ranking[:12]
        # obecna MI vsech koncovek -> zacatek (kontrola proti 0,1721 z test-karel-rl)
        out[f"same_line_{name}"]["MI_all_endings_start1"] = round(
            cat_mi(pr, lambda p: p[-2:], lambda q: q[:1]), 4)
    # pres konec radku
    for subset in ("B", "A"):
        pr = cross_line_pairs(lines, subset)
        out[f"cross_line_{subset}"] = cond_stats(pr, is_dy, is_qo)
        out[f"cross_line_{subset}"]["MI_end2_start2"] = round(
            cat_mi(pr, lambda p: p[-2:], lambda q: q[:2]), 4)
    # pozice: prvni / posledni slovo radku jako predchozi
    prB = pairs_same_line(lines, "B")
    # dvojice je (prev, next, folio, line_index, position_in_line); pozice je 5. prvek
    first_pairs = [(p, q, *r) for p, q, *r in prB if r[2] == 0]  # prev je prvni slovo radku
    last_pairs = []
    for ln in lines:
        if ln["folio"] not in B_FOLIOS or len(ln["tokens"]) < 2:
            continue
        last_pairs.append((ln["tokens"][-2], ln["tokens"][-1], ln["folio"], -1, len(ln["tokens"]) - 2))
    out["position_B"] = {
        "prev_is_first_word_of_line": cond_stats(first_pairs, is_dy, is_qo),
        "prev_is_second_last_word": cond_stats(last_pairs, is_dy, is_qo),
    }
    # odstavec: radky zacinajici odstavec
    para_lines = [ln for ln in lines if ln["para"] and ln["folio"] in B_FOLIOS]
    para_pairs = []
    for ln in para_lines:
        for i in range(len(ln["tokens"]) - 1):
            para_pairs.append((ln["tokens"][i], ln["tokens"][i + 1], ln["folio"], -1, i))
    out["paragraph_lines_B"] = {"n_lines": len(para_lines), "n_pairs": len(para_pairs),
                                "dy_qo": cond_stats(para_pairs, is_dy, is_qo)}
    # dulezite: prvni slovo odstavce/radku po -dy? (prev je posledni slovo predchoziho radku)
    # kontrola: míchání jen koncovek / jen začátků (uvnitř folia)
    rng = random.Random(123)
    by_folio = defaultdict(list)
    for p, q, fol, *_ in prB:
        by_folio[fol].append((p, q))
    for mode in ("shuffle_endings", "shuffle_starts"):
        vals = []
        for _ in range(100):
            tot_dy = tot_q = 0
            n_dy = 0
            for fol, ps in by_folio.items():
                prevs = [p for p, _ in ps]
                nexts = [q for _, q in ps]
                if mode == "shuffle_endings":
                    rng.shuffle(prevs)
                else:
                    rng.shuffle(nexts)
                for p, q in zip(prevs, nexts):
                    if p.endswith("dy"):
                        n_dy += 1
                        if q.startswith("qo"):
                            tot_q += 1
            vals.append(tot_q / n_dy if n_dy else 0.0)
        vals.sort()
        out[f"control_{mode}_B"] = {"mean_P_qo_after_dy": round(sum(vals) / len(vals), 4),
                                    "max": round(vals[-1], 4), "n_perm": 100}
    # TOP slova: vylouceni TOP10 -dy slov a TOP10 qo- slov
    top_dy = [w for w, _ in Counter(p for p, _, *_ in prB if p.endswith("dy")).most_common(10)]
    top_qo = [w for w, _ in Counter(q for _, q, *_ in prB if q.startswith("qo")).most_common(10)]
    pr_filt = [(p, q, *r) for p, q, *r in prB if p not in top_dy and q not in top_qo]
    out["excl_top_words_B"] = {"top_dy_words": top_dy, "top_qo_words": top_qo,
                               "n_pairs_after_exclusion": len(pr_filt),
                               "dy_qo": cond_stats(pr_filt, is_dy, is_qo)}
    # jen minimalni kontrast: -dy vs -y (jina y-koncovka) a -dy vs -ey
    pr_y = [(p, q, *r) for p, q, *r in prB if p.endswith("y")]
    out["contrast_B"] = {
        "prev_ends_y": cond_stats(pr_y, is_dy, is_qo),
        "P_qo_after_ey": None,
    }
    ey = [(p, q, *r) for p, q, *r in prB if p.endswith("ey")]
    if ey:
        out["contrast_B"]["P_qo_after_ey"] = {
            "n": len(ey), "P_qo": round(sum(1 for _, q, *_ in ey if q.startswith("qo")) / len(ey), 4)}
    out["held_out_B"] = held_out(lines)
    return out

def main():
    zl = analyze("/home/hatch/workspace/voynich/data/ZL3b-n.txt", "ZL3b")
    it = analyze("/home/hatch/workspace/voynich/data/IT2a-n.txt", "IT2a")
    # shoda transkripci: pocty -dy a qo- podle folia
    def counts(path):
        lines = parse(path)
        c = {}
        for ln in lines:
            d = c.setdefault(ln["folio"], [0, 0, 0])
            for t in ln["tokens"]:
                d[2] += 1
                if t.endswith("dy"):
                    d[0] += 1
                if t.startswith("qo"):
                    d[1] += 1
        return c
    cz, ci = counts("/home/hatch/workspace/voynich/data/ZL3b-n.txt"), counts("/home/hatch/workspace/voynich/data/IT2a-n.txt")
    folios = sorted(set(cz) & set(ci))
    import statistics
    diffs_dy = [abs(cz[f][0] - ci[f][0]) for f in folios]
    diffs_qo = [abs(cz[f][1] - ci[f][1]) for f in folios]
    agreement = {"n_common_folios": len(folios),
                 "total_dy_ZL": sum(cz[f][0] for f in folios), "total_dy_IT": sum(ci[f][0] for f in folios),
                 "total_qo_ZL": sum(cz[f][1] for f in folios), "total_qo_IT": sum(ci[f][1] for f in folios),
                 "mean_abs_diff_dy_per_folio": round(statistics.mean(diffs_dy), 2),
                 "mean_abs_diff_qo_per_folio": round(statistics.mean(diffs_qo), 2),
                 "max_abs_diff_dy": max(diffs_dy), "max_abs_diff_qo": max(diffs_qo)}
    res = {"ZL3b": zl, "IT2a": it, "transcription_agreement_per_folio": agreement,
           "note": "Currier B = folia 39,40,49-56,75-86,103-116 (priblizne deleni z test-karel-rl.md)."}
    with open("/home/hatch/workspace/voynich/dy_qo.json", "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    # strucny vypis
    for lab, r in (("ZL3b", zl), ("IT2a", it)):
        b = r["same_line_B"]["dy_qo"]
        a = r["same_line_A"]["dy_qo"]
        print(lab, "B dy->qo:", b)
        print(lab, "A dy->qo:", a)
        print(lab, "B MI end2->start2:", r["same_line_B"]["MI_end2_start2"],
              "MI all endings->start1:", r["same_line_B"]["MI_all_endings_start1"])
        print(lab, "cross-line B:", r["cross_line_B"])
        print(lab, "held-out:", r["held_out_B"])
        print(lab, "excl TOP:", r["excl_top_words_B"]["dy_qo"])
    print("agreement:", agreement)

if __name__ == "__main__":
    main()
