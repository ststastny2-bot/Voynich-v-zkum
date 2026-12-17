#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostika dopadu oprav R1–R3 (dodatek c. 2) na pocty trojic.

Porovnava parser z dodatku c. 1 (test_parser_oprava.py, zaklad V0)
s variantami noveho parseru (test_parser_oprava2.py):
  V_alloff = vsechny priznaky vypnute (kontrola: musi se rovnat V0),
  V1 = jen R1 (ligatury), V2 = jen R2 (proza typu P),
  V3 = jen R3 (<-> / <~> jako bariera),
  V123 = vsechny opravy (hlavni volba).
Trojice se porovnavaji jako multiset (page, line_in_page, a, b, c);
pozice (pos) se neporovnava, protoze R3 vklada barierove sloty
a posouva sloty za kresbou. Jen diagnostika parseru — NE hlavni
vypocet testu (zadne kontrasty, zadna metrika E, zadna kalibrace).
"""
import collections
import json
import os
import sys

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_parser_oprava import (  # noqa: E402
    parse_file_corrected as old_parse,
    triples_of_corrected as old_triples)
from test_parser_oprava2 import (  # noqa: E402
    parse_file_corrected2 as new_parse,
    triples_of_corrected2 as new_triples,
    locus_type_of)


def triple_counter(triples):
    """Multiset trojic podle (page, line_in_page, a, b, c)."""
    return collections.Counter(
        (t["page"], t["line_in_page"], t["a"], t["b"], t["c"])
        for t in triples)


def compare(old_tr, new_tr):
    """Vraci (n_old, n_new, n_common, n_vanished, n_new_only)."""
    co = triple_counter(old_tr)
    cn = triple_counter(new_tr)
    common = sum((co & cn).values())
    return (len(old_tr), len(new_tr), common,
            len(old_tr) - common, len(new_tr) - common)


def verify_v1(old_lines, old_tr, new_lines, new_tr):
    """V1 (jen R1) smi jen pridavat trojice. Kazda nova trojice
    musi na svych slotech ve starem parseru mit aspon jeden
    barierovy slot (segment s ligaturou). Vraci pocet
    neoverenych novych trojic."""
    co = triple_counter(old_tr)
    cn = triple_counter(new_tr)
    new_only = list((cn - co).elements())
    old_by_line = {(ln["page"], ln["line_in_page"]): ln
                   for ln in old_lines}
    new_by_line = {(ln["page"], ln["line_in_page"]): ln
                   for ln in new_lines}
    unexplained = 0
    for key in new_only:
        page, lip, a, b, c = key
        nln = new_by_line[(page, lip)]
        # Najdi trojici v novych trojicich (pos = slot slova a).
        pos = None
        for t in new_tr:
            if (t["page"], t["line_in_page"], t["a"], t["b"],
                    t["c"]) == key:
                pos = t["pos"]
                break
        oln = old_by_line[(page, lip)]
        slots = oln["slots"]
        ok = any(slots[p][0] == "barrier"
                 for p in (pos, pos + 1, pos + 2)
                 if 0 <= p < len(slots))
        if not ok:
            unexplained += 1
    return len(new_only), unexplained


def verify_v2(old_lines, old_tr, new_tr):
    """V2 (jen R2) smi jen ubirat trojice. Kazda zanikla trojice
    musi pochazet z radku, jehoz typ neni P. Vraci
    (n_vanished, n_neovereno, n_vanished_z_neP)."""
    co = triple_counter(old_tr)
    cn = triple_counter(new_tr)
    vanished = list((co - cn).elements())
    old_by_line = {(ln["page"], ln["line_in_page"]): ln
                   for ln in old_lines}
    from_non_p = 0
    for key in vanished:
        page, lip = key[0], key[1]
        ln = old_by_line[(page, lip)]
        if locus_type_of(ln["locus"]) != "P":
            from_non_p += 1
    return len(vanished), len(vanished) - from_non_p, from_non_p


def verify_v3(old_lines, old_tr, new_lines, new_tr):
    """V3 (jen R3) smi jen ubirat trojice. Kazda zanikla trojice
    musi prechazet pres barieru kresby v novem parseru.
    Vraci (n_vanished, n_neovereno)."""
    co = triple_counter(old_tr)
    cn = triple_counter(new_tr)
    vanished = list((co - cn).elements())
    new_by_line = {(ln["page"], ln["line_in_page"]): ln
                   for ln in new_lines}
    unexplained = 0
    for key in vanished:
        page, lip, a, b, c = key
        nln = new_by_line[(page, lip)]
        words = nln["words"]
        slots = nln["slots"]
        # Najdi (a, b, c) jako tri po sobe jdoucich slov.
        found = None
        for j in range(len(words) - 2):
            if (words[j], words[j + 1], words[j + 2]) == (a, b, c):
                found = j
                break
        if found is None:
            unexplained += 1
            continue
        # Sloty techto slov: mezi prvnim a tretim musi byt
        # bariera kresby (jinak by trojice vznikla i v novem).
        wslots = [s for s, (kind, _v) in enumerate(slots)
                  if kind == "word"]
        s1, s3 = wslots[found], wslots[found + 2]
        if s3 - s1 <= 2:
            unexplained += 1
            continue
        between = [slots[s] for s in range(s1 + 1, s3)]
        if not any(s == ("barrier", ["drawing"]) for s in between):
            unexplained += 1
    return len(vanished), unexplained


def run_transcription(name, fname):
    path = os.path.join(VOY, "data", fname)
    out = {"transcription": name}
    old_lines, old_stats = old_parse(path)
    old_tr = old_triples(old_lines)
    out["baseline_dodatek1"] = {
        "n_lines": old_stats["n_lines"],
        "n_words": old_stats["n_words"],
        "n_triples": len(old_tr),
        "n_barrier_slots": old_stats["n_barrier_slots"],
        "n_barrier_by_reason": old_stats["n_barrier_by_reason"],
        "n_comma_barriers": old_stats["n_comma_barriers"],
        "n_label_lines_old_def": old_stats["n_label_lines"],
        "n_label_tokens_old_def": old_stats["n_label_tokens"],
    }
    variants = {
        "V_alloff": dict(use_r1=False, use_r2=False, use_r3=False),
        "V1_R1_only": dict(use_r1=True, use_r2=False, use_r3=False),
        "V2_R2_only": dict(use_r1=False, use_r2=True, use_r3=False),
        "V3_R3_only": dict(use_r1=False, use_r2=False, use_r3=True),
        "V123_all": dict(use_r1=True, use_r2=True, use_r3=True),
    }
    out["variants"] = {}
    for vname, flags in variants.items():
        lines, stats = new_parse(path, **flags)
        tr = new_triples(lines, use_r2=flags["use_r2"])
        n_old, n_new, n_common, n_van, n_newonly = compare(old_tr, tr)
        rec = {"flags": flags, "n_lines": stats["n_lines"],
               "n_words": stats["n_words"], "n_triples": n_new,
               "n_common_with_baseline": n_common,
               "n_vanished_vs_baseline": n_van,
               "n_new_only_vs_baseline": n_newonly,
               "net_change_vs_baseline": n_new - n_old,
               "n_barrier_slots": stats["n_barrier_slots"],
               "n_barrier_by_reason": stats["n_barrier_by_reason"],
               "n_comma_barriers": stats["n_comma_barriers"],
               "n_drawing_barriers": stats["n_drawing_barriers"],
               "n_ligature_groups": stats["n_ligature_groups"],
               "n_ligature_groups_readable":
                   stats["n_ligature_groups_readable"],
               "n_ligature_groups_empty":
                   stats["n_ligature_groups_empty"],
               "n_prose_lines": stats["n_prose_lines"],
               "n_prose_words": stats["n_prose_words"],
               "n_label_lines_strict": stats["n_label_lines"],
               "n_label_lines_old_def":
                   stats["n_label_lines_old_def"],
               "n_lines_by_locus_type": stats["n_lines_by_locus_type"]}
        out["variants"][vname] = rec
        print(f"  {name} {vname}: trojic {n_new} (zaklad {n_old}), "
              f"spolecnych {n_common}, zaniklo {n_van}, "
              f"novych {n_newonly}", flush=True)
    # --- overeni pricin u jednotlivych oprav
    lines_alloff, _ = new_parse(path, use_r1=False, use_r2=False,
                                use_r3=False)
    tr_alloff = new_triples(lines_alloff, use_r2=False)
    same = triple_counter(tr_alloff) == triple_counter(old_tr)
    out["check_alloff_equals_baseline"] = bool(same)
    print(f"  {name} kontrola V_alloff == zaklad: {same}", flush=True)
    lines1, _ = new_parse(path, use_r1=True, use_r2=False,
                          use_r3=False)
    tr1 = new_triples(lines1, use_r2=False)
    n_new1, unexpl1 = verify_v1(old_lines, old_tr, lines1, tr1)
    out["verify_V1"] = {"n_new_only": n_new1,
                        "n_unexplained": unexpl1}
    print(f"  {name} V1 overeni: novych {n_new1}, "
          f"neovereno {unexpl1}", flush=True)
    lines2, _ = new_parse(path, use_r1=False, use_r2=True,
                          use_r3=False)
    tr2 = new_triples(lines2, use_r2=True)
    n_van2, unexpl2, from_non_p = verify_v2(old_lines, old_tr, tr2)
    out["verify_V2"] = {"n_vanished": n_van2,
                        "n_from_nonP_lines": from_non_p,
                        "n_unexplained": unexpl2}
    print(f"  {name} V2 overeni: zaniklo {n_van2}, z ne-P radku "
          f"{from_non_p}, neovereno {unexpl2}", flush=True)
    lines3, _ = new_parse(path, use_r1=False, use_r2=False,
                          use_r3=True)
    tr3 = new_triples(lines3, use_r2=False)
    n_van3, unexpl3 = verify_v3(old_lines, old_tr, lines3, tr3)
    out["verify_V3"] = {"n_vanished": n_van3,
                        "n_unexplained": unexpl3}
    print(f"  {name} V3 overeni: zaniklo {n_van3}, "
          f"neovereno {unexpl3}", flush=True)
    return out


def main():
    res = {"parser": "test_parser_oprava2.py (dodatek c. 2, R1–R3)",
           "baseline": "test_parser_oprava.py (dodatek c. 1)",
           "comparison_key": "(page, line_in_page, a, b, c) multiset; "
           "pos se neporovnava (R3 posouva sloty)",
           "transcriptions": {}}
    for name, fname in (("ZL3b", "ZL3b-n.txt"),
                        ("IT2a", "IT2a-n.txt")):
        print(f"== {name} ==", flush=True)
        res["transcriptions"][name] = run_transcription(name, fname)
    out_path = os.path.join(VOY, "parser_oprava2_diagnostika.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved parser_oprava2_diagnostika.json")


if __name__ == "__main__":
    main()
