#!/usr/bin/env python3
"""
Test zkratky jako operátorů na autentickém rukopisu: BSB Cgm 38,
Konrad von Megenberg, Buch der Natur, c. 1350-1375, Regensburg (?).
Zdroje: ReF F001 diplomatický a modernizovaný Lesetext (stejné vzorkované
folie 009ra,01-018ra,37; 101va,09-109ra,19; 204rb,15-209vb,17, cca 17 100 WF).
  dipl: https://linguistics.ruhr-uni-bochum.de/ref/pub/texts/F001_dipl.pdf
  anno: https://www.linguistics.rub.de/ref/pub/texts/F001_anno.pdf
Stažené PDF jsou v ~/workspace/voynich/data-historicke/.

Metoda:
- pdftotext (bez -layout) -> řádky rukopisu podle reference F001-<folio>,<řádek>;
  pokračovací vizuální řádky PDF (zalamování, jen na hranici slov) se spojují mezerou.
- Tokeny diplomatické a modernizované vrstvy se zarovnají po řádcích difflibem
  na normalizované podobě; bloky, kde se dělení slov liší (např. dipl "puͦ ch"
  vs. anno "puoch", nebo dipl "vmbſchlungē" vs. anno "vmb schlungen"), se
  sloučí do jednoho slovního útvaru v obou vrstvách. Tím mají obě vrstvy
  stejné páry (stejné N, stejné pozice) a liší se jen formou.
- Slova rozdělená přes konec řádku se spojí: značená ("-"/"="/" na konci
  řádku v dipl) i neznačená, pokud je počáteční útvar následujícího řádku
  v obou vrstvách fragmentem (nikdy se nevyskytuje uprostřed řádku).
- Míry: MI (naty), TVD, permutační baseline (míchání následujících začátků
  uvnitř vzorkovaného bloku, 200 permutací, seed 42). Všechny páry jsou
  uvnitř řádku (stejně jako v test-karel-rl.py), pokud není uvedeno jinak.
- Zkratka (úzká definice, jen skutečné zkracovací značky): titulus/macron
  (kombinující U+0304, předkombinované ā ē ī ō ū, macron nad souhláskou),
  superscript s (ˢ = "er"), superscript a (ᵃ), ꝰ (= "us"), ꝑ (= "per"),
  kombinující superscript v/t/c. Superscript e/o (ͤ/ͦ) jsou značky
  dvojhlásky (uo/ue/ie), NE zkratka, a do úzké definice nepatří; uvádíme
  i širokou definici (včetně ͤ/ͦ) pro srovnání.
"""
import re, os, json, math, random, subprocess, unicodedata, collections
import difflib

BASE = os.path.expanduser("~/workspace/voynich/data-historicke")
DIPL_PDF = os.path.join(BASE, "F001_dipl.pdf")
ANNO_PDF = os.path.join(BASE, "F001_anno.pdf")
DIPL_TXT = os.path.join(BASE, "F001_dipl_raw.txt")
ANNO_TXT = os.path.join(BASE, "F001_anno_raw.txt")
OUT = os.path.expanduser("~/workspace/voynich/zkratky_historicke.json")
SEED = 42

def extract(pdf, txt):
    if not os.path.exists(txt):
        subprocess.run(["pdftotext", pdf, txt], check=True)
    return txt

def load_lines(path):
    """-> ordered dict ref -> text (spojené vizuální řádky PDF mezerou)."""
    lines, order, cur = {}, [], None
    for raw in open(path, encoding="utf-8"):
        s = raw.rstrip("\n")
        m = re.match(r"^F001-(\S+)$", s.strip())
        if m:
            cur = m.group(1); lines[cur] = []; order.append(cur); continue
        if cur is None or not s.strip():
            continue
        # Hlavičky/zápatí PDF stránek se jinak připíšou k poslednímu řádku stránky.
        if s.startswith(("F001:", "Referenzkorpus")) or s.strip().isdigit() or s.startswith("\x0c"):
            continue
        if s.strip() in ("Diplomatischer Lesetext", "Modernisierter Lesetext"):
            continue
        lines[cur].append(s.strip())
    return {k: " ".join(v) for k, v in lines.items()}, order

def norm(tok):
    t = tok.replace("ſ", "s").replace("ꝰ", "us").replace("ꝑ", "per")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.replace("̄", "").replace("ˢ", "s").replace("ᵃ", "a")
    return t.lower()

def base_letters(tok):
    """Základní písmena tokenu (bez kombinujících značek, ſ->s), malá."""
    t = tok.replace("ſ", "s")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn"
                and c not in "ˢᵃꝰꝑ")
    return t.lower()

def first_letter(tok):
    b = base_letters(tok)
    b = re.sub(r"[^a-z]", "", b)
    return b[0] if b else "?"

def last_letter(tok):
    b = base_letters(tok)
    b = re.sub(r"[^a-z]", "", b)
    return b[-1] if b else "?"

MACRON_PRE = set("āēīōū")
def abbrev_marks(tok):
    """Vrátí množinu typů zkracovacích značek v tokenu (úzká definice)."""
    marks = set()
    if any(c in MACRON_PRE for c in tok):
        marks.add("macron_vowel")
    for c in tok:
        if c == "\u0304":
            marks.add("macron_comb")
        elif c == "ˢ":
            marks.add("sup_s")
        elif c == "ᵃ":
            marks.add("sup_a")
        elif c == "ꝰ":
            marks.add("us_sign")
        elif c == "ꝑ":
            marks.add("per_sign")
        elif c in ("ͮ", "ͭ", "ͨ", "͗"):
            marks.add("sup_other")
    return marks

def has_diphthong_mark(tok):
    return any(c in tok for c in ("ͤ", "ͦ"))

def is_abbrev(tok):
    return bool(abbrev_marks(tok))

def align_line(d_toks, a_toks):
    """Zarovnání tokenů jednoho řádku -> seznam útvarů (dipl_str, anno_str)."""
    sm = difflib.SequenceMatcher(a=[norm(x) for x in d_toks],
                                 b=[norm(x) for x in a_toks], autojunk=False)
    units, pending_d, pending_a = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for d, a in zip(d_toks[i1:i2], a_toks[j1:j2]):
                units.append((d, a))
        elif tag in ("replace",):
            # sloučit celý blok do jednoho útvaru (hranice zůstávají, vnitřní
            # pár se ztratí; to je dokumentováno)
            units.append((" ".join(d_toks[i1:i2]), " ".join(a_toks[j1:j2])))
        elif tag == "delete":
            pending_d.extend(d_toks[i1:i2])
        elif tag == "insert":
            pending_a.extend(a_toks[j1:j2])
        if pending_d or pending_a:
            # připojit k poslednímu útvaru, jinak počkat na další
            if units:
                d0, a0 = units[-1]
                units[-1] = (d0 + (" " + " ".join(pending_d) if pending_d else ""),
                             a0 + (" " + " ".join(pending_a) if pending_a else ""))
                pending_d, pending_a = [], []
    if pending_d or pending_a:
        units.append((" ".join(pending_d), " ".join(pending_a)))
    return units

def mi_tvd(pairs):
    """pairs: seznam (x, y). Vrací MI (naty), TVD mezi P(y|x) pro x s >=30 výskyty
    (zde jen binární x: počítáme TVD mezi distribucemi pro dvě hodnoty x),
    N, a marginální distribuce."""
    n = len(pairs)
    cx = collections.Counter(x for x, y in pairs)
    cy = collections.Counter(y for x, y in pairs)
    cxy = collections.Counter(pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += (c / n) * math.log((c * n) / (cx[x] * cy[y]))
    return mi, n, cx, cy, cxy

def tvd_binary(pairs, x0, x1):
    c0 = collections.Counter(y for x, y in pairs if x == x0)
    c1 = collections.Counter(y for x, y in pairs if x == x1)
    keys = set(c0) | set(c1)
    n0, n1 = sum(c0.values()), sum(c1.values())
    if n0 == 0 or n1 == 0:
        return None, n0, n1
    return 0.5 * sum(abs(c0[k] / n0 - c1[k] / n1) for k in keys), n0, n1

def perm_baseline(pairs, nperm=200, seed=SEED):
    """Míchání y uvnitř celého souboru párů (zachová marginály)."""
    rng = random.Random(seed)
    xs = [x for x, y in pairs]; ys = [y for x, y in pairs]
    vals = []
    for _ in range(nperm):
        ys2 = ys[:]; rng.shuffle(ys2)
        mi, _, _, _, _ = mi_tvd(list(zip(xs, ys2)))
        vals.append(mi)
    vals.sort()
    return {"mean": sum(vals) / len(vals),
            "sd": (sum((v - sum(vals) / len(vals)) ** 2 for v in vals) / len(vals)) ** 0.5,
            "max": vals[-1], "p95": vals[int(0.95 * len(vals))]}

def main():
    extract(DIPL_PDF, DIPL_TXT); extract(ANNO_PDF, ANNO_TXT)
    dipl, order = load_lines(DIPL_TXT)
    anno, _ = load_lines(ANNO_TXT)
    assert set(dipl) == set(anno), "řádky se neshodují"
    # bloky vzorkování
    def block(ref):
        f = ref.split(",")[0]
        num = int(re.sub(r"\D", "", f))
        return "009-018" if num < 100 else ("101-109" if num < 200 else "204-209")
    # zarovnání po řádcích
    lines_units = {}   # ref -> [(dipl, anno)]
    for ref in order:
        lines_units[ref] = align_line(dipl[ref].split(), anno[ref].split())
    n_units = sum(len(v) for v in lines_units.values())
    n_dipl_tok = sum(len(dipl[r].split()) for r in order)
    n_anno_tok = sum(len(anno[r].split()) for r in order)
    # fragmenty: útvar, který se nikdy nevyskytuje uprostřed řádku
    def mid_counts(units_by_line, idx):
        c = collections.Counter()
        for v in units_by_line.values():
            for u in v[1:-1]:
                c[norm(u[idx])] += 1
        return c
    mid_d, mid_a = mid_counts(lines_units, 0), mid_counts(lines_units, 1)
    # spojení přes konec řádku
    joined_marked = 0; joined_frag = 0; joined_list = []
    # pracujeme na seznamu (ref, units) v pořadí
    seq = [(ref, list(lines_units[ref])) for ref in order]
    i = 0
    while i < len(seq) - 1:
        ref, units = seq[i]
        ref2, units2 = seq[i + 1]
        if not units or not units2:
            i += 1; continue
        d_last, a_last = units[-1]
        d_first, a_first = units2[0]
        marked = d_last.rstrip().endswith(("-", "="))
        frag = (mid_d[norm(d_first)] == 0 and mid_a[norm(a_first)] == 0
                and len(norm(d_first)) <= 6 and len(norm(a_first)) <= 6
                and d_first[0].islower() and a_first[0].islower())
        if marked or frag:
            nd = d_last.rstrip("-=") + d_first
            na = a_last.rstrip("-=") + a_first if not a_last.endswith(("-", "=")) else a_last.rstrip("-=") + a_first
            # anno značené dělení nemá; spojit prostě
            na = a_last + a_first
            units[-1] = (nd, na)
            units2.pop(0)
            if marked: joined_marked += 1
            else: joined_frag += 1
            if len(joined_list) < 40:
                joined_list.append({"ref": ref, "dipl": nd, "anno": na,
                                    "marked": bool(marked)})
            # po spojení se jednotka už nepočítá jako poslední/první řádku
            seq[i] = (ref, units); seq[i + 1] = (ref2, units2)
        i += 1
    # plochý seznam útvarů s pozicí
    flat = []  # dict
    for ref, units in seq:
        for pos, (d, a) in enumerate(units):
            flat.append({"ref": ref, "block": block(ref), "pos": pos,
                         "line_len": len(units), "dipl": d, "anno": a,
                         "dipl_abbr": is_abbrev(d),
                         "dipl_marks": sorted(abbrev_marks(d)),
                         "dipl_diph": has_diphthong_mark(d)})
    # páry uvnitř řádku (stejný řádek, sousední útvary)
    by_line = collections.defaultdict(list)
    for u in flat:
        by_line[u["ref"]].append(u)
    pairs = []  # (prev, next) jako dict s oběma vrstvami
    for ref, us in by_line.items():
        for p, n_ in zip(us, us[1:]):
            pairs.append({"ref": ref, "block": p["block"],
                          "prev_dipl": p["dipl"], "next_dipl": n_["dipl"],
                          "prev_anno": p["anno"], "next_anno": n_["anno"],
                          "prev_abbr": p["dipl_abbr"],
                          "prev_pos": p["pos"], "line_len": p["line_len"]})
    res = {"source": {"shelfmark": "BSB Cgm 38", "work": "Konrad von Megenberg, Buch der Natur",
                      "date": "c. 1350-1375", "place": "Regensburg (?)",
                      "dipl_pdf": "https://linguistics.ruhr-uni-bochum.de/ref/pub/texts/F001_dipl.pdf",
                      "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F001_anno.pdf",
                      "folios_header_claim": "009ra,01-018ra,37; 101va,09-109ra,19; 204rb,15-209vb,17; ca. 17 100 WF",
                      "folios_actually_in_pdf": "009ra,01-013ra,41 (693 lines, 22 PDF pages); "
                      "PDF konci na 013ra,41 uprostred deleneho slova ('Ma='), bloky 101va a 204rb "
                      "v stazenem PDF nejsou. Rozsah v hlavicce PDF tedy neodpovida obsahu "
                      "stazeneho souboru (overeno 10. 12. 2026, md5 dipl b56d2425cfca4ae216fc13d34af0c59e)."},
           "n_lines": len(order),
           "n_dipl_whitespace_tokens": n_dipl_tok,
           "n_anno_whitespace_tokens": n_anno_tok,
           "n_units_aligned": len(flat),
           "n_pairs_within_line": len(pairs),
           "joined_across_line": {"marked": joined_marked, "unmarked_fragment": joined_frag,
                                  "examples": joined_list},
           }
    # 1) hustota zkratek
    ab = sum(1 for u in flat if u["dipl_abbr"])
    diph = sum(1 for u in flat if u["dipl_diph"])
    res["abbrev_density"] = {"units_with_abbrev_mark_narrow": ab,
        "pct": ab / len(flat), "units_with_diphthong_mark": diph,
        "pct_diph": diph / len(flat),
        "mark_counts": dict(collections.Counter(m for u in flat for m in u["dipl_marks"]))}
    # pozice: první / poslední / prostřední útvar řádku
    pos_stats = {}
    for label, sel in [("first", lambda u: u["pos"] == 0),
                       ("last", lambda u: u["pos"] == u["line_len"] - 1),
                       ("middle", lambda u: 0 < u["pos"] < u["line_len"] - 1)]:
        s = [u for u in flat if sel(u)]
        pos_stats[label] = {"n": len(s), "abbr_n": sum(1 for u in s if u["dipl_abbr"]),
                            "abbr_pct": (sum(1 for u in s if u["dipl_abbr"]) / len(s) if s else None)}
    res["position_abbrev_density"] = pos_stats
    # řádky končící děleným slovem (značené v dipl, po spojení už je to 1 útvar,
    # proto počítáme z původních řádků)
    res["lines_ending_split_marked"] = sum(1 for r in order if dipl[r].split() and dipl[r].split()[-1].endswith(("-", "=")))
    res["lines_total"] = len(order)
    # první řádek bloku vs ostatní
    first_lines = [r for r in order if r.endswith((",01", ",09", ",15"))]
    # 2) MI end->start, obě vrstvy, stejné páry
    for layer in ("dipl", "anno"):
        prs = [(last_letter(p[f"prev_{layer}"]), first_letter(p[f"next_{layer}"])) for p in pairs]
        mi, n, cx, cy, cxy = mi_tvd(prs)
        base = perm_baseline(prs)
        res[f"mi_end_start_{layer}"] = {"mi_nats": mi, "n": n, "perm_mean": base["mean"],
            "perm_sd": base["sd"], "perm_max": base["max"], "perm_p95": base["p95"],
            "ratio_vs_perm": mi / base["mean"] if base["mean"] else None}
        # binární: předchozí zkrácen vs plný (definice z dipl) -> začátek dalšího
        prs_b = [(("abbr" if p["prev_abbr"] else "full"), first_letter(p[f"next_{layer}"])) for p in pairs]
        mi_b, _, _, _, _ = mi_tvd(prs_b)
        tvd, n0, n1 = tvd_binary(prs_b, "abbr", "full")
        res[f"mi_abbrflag_start_{layer}"] = {"mi_nats": mi_b, "tvd_abbr_vs_full": tvd,
            "n_abbr": n0, "n_full": n1, "perm": perm_baseline(prs_b)}
        # stratifikace: MI end->start jen mezi zkrácenými / jen mezi plnými předchozími
        for lab, sel in [("prev_abbr", lambda p: p["prev_abbr"]),
                         ("prev_full", lambda p: not p["prev_abbr"])]:
            sub = [(last_letter(p[f"prev_{layer}"]), first_letter(p[f"next_{layer}"])) for p in pairs if sel(p)]
            mi_s, n_s, _, _, _ = mi_tvd(sub)
            res[f"mi_end_start_{layer}_{lab}"] = {"mi_nats": mi_s, "n": n_s,
                "perm_mean": perm_baseline(sub)["mean"] if n_s > 100 else None}
    # rozdělení začátků po zkráceném vs plném (dipl vrstva, pro tabulku)
    for lab, sel in [("abbr", lambda p: p["prev_abbr"]), ("full", lambda p: not p["prev_abbr"])]:
        c = collections.Counter(first_letter(p["next_dipl"]) for p in pairs if sel(p))
        tot = sum(c.values())
        res[f"next_start_dist_dipl_prev_{lab}"] = {k: round(v / tot, 3) for k, v in c.most_common()}
    # 3) síla vazby podle pozice páru v řádku (první polovina vs druhá)
    for layer in ("dipl", "anno"):
        for lab, sel in [("early", lambda p: p["prev_pos"] < p["line_len"] / 2),
                         ("late", lambda p: p["prev_pos"] >= p["line_len"] / 2)]:
            sub = [(last_letter(p[f"prev_{layer}"]), first_letter(p[f"next_{layer}"])) for p in pairs if sel(p)]
            mi_s, n_s, _, _, _ = mi_tvd(sub)
            res.setdefault(f"mi_by_position_{layer}", {})[lab] = {"mi_nats": mi_s, "n": n_s}
    # 4) kontrola frekvence: bez TOP10 nejčastějších předchozích útvarů
    top_prev = [w for w, _ in collections.Counter(p["prev_dipl"] for p in pairs).most_common(10)]
    res["top_prev_dipl"] = top_prev
    for layer in ("dipl", "anno"):
        sub = [(last_letter(p[f"prev_{layer}"]), first_letter(p[f"next_{layer}"])) for p in pairs if p["prev_dipl"] not in top_prev]
        mi_s, n_s, _, _, _ = mi_tvd(sub)
        res[f"mi_end_start_{layer}_no_top10prev"] = {"mi_nats": mi_s, "n": n_s,
            "perm_mean": perm_baseline(sub)["mean"]}
    # 5) macron / superscript: expanze (dipl útvar -> anno útvar)
    def expansion_table(mark):
        rows = collections.Counter()
        ex = collections.defaultdict(list)
        for u in flat:
            if mark in u["dipl_marks"]:
                rows[(u["dipl"], u["anno"])] += 1
        return rows
    mac = expansion_table("macron_vowel")
    mac_c = expansion_table("macron_comb")
    # seskupit podle posledního písmene základu a přidaných písmen
    def macron_expansions():
        out = collections.Counter(); examples = collections.defaultdict(list)
        for u in flat:
            marks = u["dipl_marks"]
            if "macron_vowel" in marks or "macron_comb" in marks:
                d, a = u["dipl"], u["anno"]  # surové tvary, macron nesmí zmizet
                # přidaná písmena: anno minus dipl (normalizovaně, hrubě)
                key = (d, a)
                out[key] += 1
                if len(examples[key]) < 3:
                    examples[key].append(u["ref"])
        return out, examples
    me, mex = macron_expansions()
    res["macron_pairs_top"] = [{"dipl": d, "anno": a, "n": n, "refs": mex[(d, a)][:3]}
                               for (d, a), n in me.most_common(30)]
    sups = collections.Counter()
    sup_ex = collections.defaultdict(list)
    for u in flat:
        if "sup_s" in u["dipl_marks"]:
            sups[(u["dipl"], u["anno"])] += 1
            if len(sup_ex[(u["dipl"], u["anno"])]) < 3:
                sup_ex[(u["dipl"], u["anno"])].append(u["ref"])
    res["sup_s_pairs_top"] = [{"dipl": d, "anno": a, "n": n, "refs": sup_ex[(d, a)][:3]}
                              for (d, a), n in sups.most_common(20)]
    # Graficky stejná značka, různá funkce (analýza na úrovni tokenu):
    # jen útvary 1 dipl token <-> 1 anno token, aby se nemíchaly sloučené
    # bloky. U macronu: nad jakým písmenem stojí a jaká písmena anno přidává.
    # U superscript s: jaká písmena anno přidává v místě značky.
    singles = []
    for ref in order:
        for d, a in align_line(dipl[ref].split(), anno[ref].split()):
            if " " not in d and " " not in a:
                singles.append((d, a, ref))
    res["n_single_single_units"] = len(singles)

    def _bl(t):
        return re.sub(r"[^a-z]", "", "".join(
            c for c in unicodedata.normalize("NFD", t)
            if unicodedata.category(c) != "Mn").replace("ſ", "s").lower())

    def _added(db, ab):
        sm = difflib.SequenceMatcher(a=db, b=ab, autojunk=False)
        return "".join(ab[j1:j2] for tag, i1, i2, j1, j2 in sm.get_opcodes()
                       if tag == "insert")
    mac = collections.Counter(); macex = collections.defaultdict(list)
    for d, a, ref in singles:
        nfd = unicodedata.normalize("NFD", d)
        infos, base = [], []
        for ch in nfd:
            if ch == "\u0304":
                infos.append(base[-1] if base else "?")
            elif unicodedata.category(ch) == "Mn":
                pass
            else:
                base.append(ch)
        # Pozn.: předkombinované ā ē ī ō ū se v NFD rozloží na samohlásku +
        # kombinující macron, takže výše uvedený průchod je stačí; žádné
        # další započtení, jinak by se token počítal dvakrát.
        if not infos:
            continue
        added = _added(_bl(d), _bl(a))
        for over in infos:
            # dvojí započtení precomposed+comb u téhož tokenu odstraníme
            pass
        # infos může obsahovat duplicitu (precomposed + comb); bereme unikátní
        for over in sorted(set(infos)):
            key = (over, added if added else "NONE")
            mac[key] += 1
            if len(macex[key]) < 3:
                macex[key].append({"dipl": d, "anno": a, "ref": ref})
    res["macron_by_base_letter_and_added"] = {
        f"over_{k[0]}:adds_{k[1]}": v for k, v in mac.most_common()}
    res["macron_examples"] = {f"{k[0]}:adds_{k[1]}": v for k, v in macex.items()}
    sup = collections.Counter(); supex = collections.defaultdict(list)
    for d, a, ref in singles:
        if "ˢ" not in d:
            continue
        added = _added(_bl(d), _bl(a))
        key = added if added else "NONE"
        sup[key] += 1
        if len(supex[key]) < 3:
            supex[key].append({"dipl": d, "anno": a, "ref": ref})
    res["sup_s_added"] = {k: v for k, v in sup.most_common()}
    res["sup_s_examples"] = dict(supex)
    # macron nad koncovým n: vn̄ vs. ostatní slova končící na n̄
    vn = collections.Counter()
    for d, a, ref in singles:
        if d.endswith("n\u0304"):
            vn[(d, a)] += 1
    res["macron_over_final_n"] = [{"dipl": d, "anno": a, "n": n}
                                  for (d, a), n in vn.most_common()]
    # Srovnání s Voynichem (stejná metrika, z test-karel-rl.py / karel_rl.json)
    try:
        kj = json.load(open(os.path.expanduser("~/workspace/voynich/karel_rl.json")))
        res["voynich_comparison"] = {
            "source": "karel_rl.json (ZL3b, same-line, all endings -> first letter)",
            "mi_all_endings_B": kj["ZL3b"]["same_line_B_mi_all_endings_init1"],
            "mi_all_endings_A": kj["ZL3b"]["same_line_A_mi_all_endings_init1"],
            "mi_all_endings_ALL": kj["ZL3b"]["same_line_ALL_mi_all_endings_init1"],
            "mi_rl_only_B": kj["ZL3b"]["same_line_B_init1"]["mi_nats"],
            "note": "Voynich MI je bez permutační baseline pro all-endings v karel_rl.json; "
                    "porovnání je proto orientační, ne test rovnosti."}
    except Exception as e:
        res["voynich_comparison"] = {"error": str(e)}
    # ꝰ a ꝑ
    for mark in ("us_sign", "per_sign"):
        rows = [(u["dipl"], u["anno"], u["ref"]) for u in flat if mark in u["dipl_marks"]]
        res[f"{mark}_examples"] = [{"dipl": d, "anno": a, "ref": r} for d, a, r in rows[:20]]
        res[f"{mark}_n"] = len(rows)
    # kolik různých expanzí má stejná zkrácená forma (konzistence)
    form2anno = collections.defaultdict(set)
    for u in flat:
        if u["dipl_abbr"]:
            form2anno[u["dipl"]].add(u["anno"])
    multi = {k: sorted(v) for k, v in form2anno.items() if len(v) > 1}
    res["abbrev_forms_with_multiple_expansions"] = {"n_forms": len(multi),
        "examples": dict(list(multi.items())[:20])}
    # nejčastější zkrácené útvary a jejich další slovo (pro formuli)
    res["most_common_abbrev_units"] = [{"dipl": d, "anno": a, "n": n}
        for (d, a), n in collections.Counter((u["dipl"], u["anno"]) for u in flat if u["dipl_abbr"]).most_common(20)]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: res[k] for k in ("n_lines", "n_units_aligned", "n_pairs_within_line",
        "abbrev_density", "position_abbrev_density", "lines_ending_split_marked",
        "mi_end_start_dipl", "mi_end_start_anno", "mi_abbrflag_start_dipl",
        "mi_abbrflag_start_anno", "joined_across_line")}, ensure_ascii=False, indent=1))
    print("TOP prev:", top_prev)
    print("macron top:", res["macron_pairs_top"][:10])
    print("sup_s top:", res["sup_s_pairs_top"][:10])

if __name__ == "__main__":
    main()
