#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exploratorni dodatek k lag-2: L2 vrstvy (prostredni slovo, sekce).
Kriteria: test-lag2-dodatek-kriteria.md. Seed 42, 200 permutaci."""
import collections, json, os, sys
import numpy as np
VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_alternativni_vysvetleni import build_corpus_voynich
from test_karel_rl import section_of
from test_lag2 import perm_excess

res = {}
for name in ("ZL3b", "IT2a"):
    corpus = build_corpus_voynich(os.path.join(VOY, "data", f"{name}-n.txt"))
    triples = []
    for fnum, toks, _p in corpus["lines"]:
        for i in range(len(toks) - 2):
            triples.append((toks[i], toks[i+1], toks[i+2], section_of(fnum)))
    mid = collections.Counter(b for a, b, c, s in triples)
    tr = [t for t in triples if mid[t[1]] >= 20]
    rng = np.random.default_rng(42)
    res[name] = perm_excess([a[-1] for a, b, c, s in tr],
                            [c[0] for a, b, c, s in tr],
                            [(b, s) for a, b, c, s in tr], rng)
    print(name, res[name], flush=True)
with open(os.path.join(VOY, "lag2_dodatek.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
