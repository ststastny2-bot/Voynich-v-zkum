#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nezávislá kontrola kódů úkonů (#18) — výpočet podle předem zapsaných
kritérií test-kody-ukonu-kriteria.md (napsána 19. 12. 2026, schválena
Standou 19. 12. 2026 ve 23:48 CET; commit bab1a5a7 v repozitáři).
Kritéria se tímto skriptem NEMĚNÍ; níže jsou jen operacionalizace,
které kritéria nechávají na implementaci (pevně dané před výpočtem
a zapsané ve zprávě test-kody-ukonu.md):

- Varianta V: nejdelší běh `i+n?` (rodina i) resp. `e+` (rodina e)
  v tokenu; shoda délek -> poslední výskyt. Třídy: i: none,i,ii,iii,
  i4+,in,iin,iiin,in4+; e: none,e,ee,eee,e4+. Základ B = token po
  odstranění VŠECH běhů dané rodiny (jinak by injekce P+ nebyla
  přesná u tokenů s více běhy).
- Cíl Y = třída varianty následujícího tokenu (stejná rodina);
  sekundárně předcházejícího tokenu.
- Páry: dvě po sobě jdoucí slova v témže řádku P bez bariéry mezi
  nimi (sloty parseru sousedí). Páry nepřecházejí řádky ani bariéry.
- Modely: rekurzivní Jelinek-Mercerova interpolace, prior m=10.
  M0: [(B,), ()]; M1: [(B,V), (V,), ()]. Poziční kontrola:
  POS = (třetina pozice v řádku, Currier, sekce); folio je příliš
  řídké jako rys modelu, používá se jako jednotka permutace
  a blokového bootstrapu. M0_pos: [(B,POS), (POS,), ()];
  M1_pos: [(B,V,POS), (V,POS), (POS,), ()].
- Citlivostní modely (jen prostý kontrast, bodové odhady): "e1" =
  původní volba backoffu [(B,V), (V,), ()], m=10; "m1" = primární
  s m=1; "m100" = primární s m=100. Verdikt se řídí jen primárním
  modelem (§3.5); citlivosti se uvádějí vedle.
- Dělení: 19 kalibračních folií (zmrazeno, #7/#8, commit 1de290a4),
  80 hodnoticích. Validace kontrol (V1/V2) křížovým dělením
  kalibračních folií na poloviny (prvních 9 vs. posledních 10
  v pevném pořadí); hodnocení Voynicha: trénink na všech 19,
  test na 80. Permutace: 2 000, čerstvý default_rng(42) na běh;
  permutuje se V uvnitř (B, folio). Blokový bootstrap ΔLL po
  foliích: 1 000 převzorkování, seed 42.
- Validace a verdikt se počítají pro každou rodinu (i, e) zvlášť;
  celkový verdikt je konjunkce (PODPOŘENO jen když obě rodiny
  PODPOŘENO; NEPODPOŘENO jen když obě NEPODPOŘENO; jinak
  NEROZHODNUTO). Rodina, jejíž validace neprojde, se nehodnotí
  a její verdikt je NEROZHODNUTO.
- P+ (syntetická): akty A/B/C, řetězec po řádcích (první akt
  rovnoměrně, další = předchozí s p=0,8, jinak rovnoměrný nový);
  kód na konec základu: i: in/iin/iiin; e: e/ee/eee.
- N3: bigramový generátor trénovaný na kalibračních foliích
  (stejná struktura řádků a folií), add-alpha 0,1.
- N4: F120 diplomatická vrstva, ReF-bloky jako jednotky;
  stejná extrakce rysu. N < 200 párů -> nedostupná.
- N2: rys F = 1, končí-li token na "dy"; základ = token bez
  koncového "dy". Cíl Y stejný jako u dané rodiny.

Výstup: test-kody-ukonu.json (všechna čísla). Zpráva
test-kody-ukonu.md se píše z JSON ručně.
"""
import collections
import hashlib
import json
import os
import re
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
import test_parser_oprava2 as P  # noqa: E402
from test_karel_rl import section_of  # noqa: E402

SEED = 42
NPERM = 2000
NBOOT = 1000
M_PRIOR = 10.0
ALPHA = 0.1
CALIB = [3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87,
         96, 106, 108]
EXPECT_TRIPLES = {
    "ZL3b": {"total": 20557, "calib": 3852, "eval": 16705},
    "IT2a": {"total": 24783, "calib": 4622, "eval": 20161},
}
FOLIO_UNION_N = 99

# ------------------------------------------------------------------ R4 parser
REF_RE = re.compile(r"@\d+;")


def slots_r4(txt):
    """Stejné jako P.parse_text_to_slots (R1–R3), ale segment
    obsahující odkaz @nnn; (i uvnitř ligatury {...}) je celý
    bariérový slot ['ref'] (R4)."""
    slots = []
    cur = []
    cur_brace_empty = [False]
    cur_has_ref = [False]
    depth = 0
    i, n = 0, len(txt)

    def flush():
        if cur or cur_brace_empty[0] or cur_has_ref[0]:
            if cur_has_ref[0]:
                slots.append(("barrier", ["ref"]))
            else:
                seg = "".join(cur).lower()
                slots.append(P._classify_segment(seg,
                                                 cur_brace_empty[0]))
            del cur[:]
            cur_brace_empty[0] = False
            cur_has_ref[0] = False

    while i < n:
        ch = txt[i]
        if ch == "<":
            j = txt.find(">", i)
            if j == -1:
                break
            tag = txt[i:j + 1]
            if tag in ("<->", "<~>"):
                flush()
                slots.append(("barrier", ["drawing"]))
            i = j + 1
            continue
        if ch == "@":
            m = REF_RE.match(txt, i)
            if m:
                cur_has_ref[0] = True
                i = m.end()
                continue
            cur.append(ch)
            i += 1
            continue
        if ch == "{":
            j = txt.find("}", i)
            if j == -1:
                cur_brace_empty[0] = True
                break
            content = txt[i + 1:j]
            if REF_RE.search(content):
                cur_has_ref[0] = True
            letters = P._brace_letters(content)
            if letters:
                cur.extend(letters)
            else:
                cur_brace_empty[0] = True
            i = j + 1
            continue
        if ch == "}":
            cur.append(ch)
            i += 1
            continue
        if ch == "[":
            depth += 1
            cur.append(ch)
            i += 1
            continue
        if ch == "]":
            depth = max(0, depth - 1)
            cur.append(ch)
            i += 1
            continue
        if depth == 0 and ch == ".":
            flush()
            i += 1
            continue
        if depth == 0 and ch == ",":
            flush()
            slots.append(("barrier", ["comma"]))
            i += 1
            continue
        if depth == 0 and ch in " \t\r\n":
            flush()
            i += 1
            continue
        if depth == 0 and ch in "!%$":
            flush()
            i += 1
            continue
        cur.append(ch)
        i += 1
    flush()
    return slots


def parse_lines_r4(raw_lines):
    """Plný průchod jako P.parse_lines2, ale sloty s R4."""
    lmap = {}
    for raw in raw_lines:
        hm = P.HEADER_RE.match(raw)
        if hm:
            lmap[hm.group(1)] = hm.group(2)
    lines = []
    per_page = collections.Counter()
    for raw in raw_lines:
        if not raw.startswith("<f"):
            continue
        m = P.FOLIO_RE.search(raw)
        if not m:
            continue
        folio = m.group(1)
        fm = re.match(r"f(\d+)[rv]", folio)
        fnum = int(fm.group(1)) if fm else -1
        header = raw.split(">", 1)[0]
        locus = header[1:] if header.startswith("<") else header
        ltype = P.locus_type_of(locus)
        para = "@P0" in header
        label_old = "@L" in locus
        label_strict = (ltype == "L")
        prose = (ltype == "P")
        txt = raw.split(">", 1)[1] if ">" in raw else ""
        slots = slots_r4(txt)
        toks = [s[1] if s[0] == "word" else None for s in slots]
        words = [s[1] for s in slots if s[0] == "word"]
        lines.append({"page": folio, "fnum": fnum,
                      "section": section_of(fnum),
                      "L": lmap.get(folio, "?"), "toks": toks,
                      "words": words, "slots": slots,
                      "para": para,
                      "line_in_page": per_page[folio],
                      "label": label_old, "label_strict": label_strict,
                      "locus_type": ltype, "prose": prose,
                      "locus": locus})
        per_page[folio] += 1
    return lines


def triples_r4(lines):
    n = 0
    for ln in lines:
        if not ln.get("prose"):
            continue
        slots = ln["slots"]
        for i in range(len(slots) - 2):
            if (slots[i][0] == "word" and slots[i + 1][0] == "word"
                    and slots[i + 2][0] == "word"):
                n += 1
    return n


# ------------------------------------------------------------------ varianty
I_PAT = re.compile(r"i+n?")
E_PAT = re.compile(r"e+")

I_CLASSES = ["none", "i", "ii", "iii", "i4+", "in", "iin", "iiin",
             "in4+"]
E_CLASSES = ["none", "e", "ee", "eee", "e4+"]
I_IDX = {c: i for i, c in enumerate(I_CLASSES)}
E_IDX = {c: i for i, c in enumerate(E_CLASSES)}


def _i_class(match_str):
    has_n = match_str.endswith("n")
    run = len(match_str) - (1 if has_n else 0)
    if has_n:
        return {1: "in", 2: "iin", 3: "iiin"}.get(run, "in4+")
    return {1: "i", 2: "ii", 3: "iii"}.get(run, "i4+")


def _e_class(match_str):
    run = len(match_str)
    return {1: "e", 2: "ee", 3: "eee"}.get(run, "e4+")


def extract_variant(token, family):
    """-> (třída varianty, základ). Varianta = nejdelší běh
    (shoda -> poslední); základ = token po odstranění VŠECH běhů
    dané rodiny."""
    pat = I_PAT if family == "i" else E_PAT
    cls_of = _i_class if family == "i" else _e_class
    matches = list(pat.finditer(token))
    if not matches:
        return "none", token
    best = max(matches, key=lambda m: (len(m.group(0)), m.start()))
    base = pat.sub("", token)
    return cls_of(best.group(0)), base


# ------------------------------------------------------------------ páry
def pairs_from_lines(lines):
    """Páry po sobě jdoucích slov v témže řádku P bez bariéry mezi
    nimi. Vrací list dictů."""
    pairs = []
    for ln in lines:
        if not ln.get("prose"):
            continue
        slots = ln["slots"]
        words = [(i, s[1]) for i, s in enumerate(slots)
                 if s[0] == "word"]
        for k in range(len(words) - 1):
            si, w_left = words[k]
            sj, w_right = words[k + 1]
            if sj != si + 1:
                continue  # bariéra mezi slovy
            pairs.append({"w_left": w_left, "w_right": w_right,
                          "fnum": ln["fnum"], "L": ln["L"],
                          "section": ln["section"],
                          "pos_left": k, "n_words": len(words),
                          "page": ln["page"]})
    return pairs


def pos_bucket(pos, n_words):
    if n_words <= 0:
        return 1
    if pos < n_words / 3.0:
        return 0
    if pos < 2.0 * n_words / 3.0:
        return 1
    return 2


# ------------------------------------------------------------------ modely
class Level:
    """Počty jedné úrovně backoffu: klíč -> počty podle Y."""

    def __init__(self, keys, y, n_y):
        keys = np.asarray(keys, dtype=np.int64)
        y = np.asarray(y, dtype=np.int64)
        order = np.argsort(keys, kind="stable")
        ks = keys[order]
        ys = y[order]
        uniq = np.unique(ks)
        self.keys = uniq
        self.counts = np.zeros((len(uniq), n_y), dtype=np.float64)
        pos = np.searchsorted(uniq, ks)
        np.add.at(self.counts, (pos, ys), 1.0)
        self.totals = self.counts.sum(axis=1)
        self.n_y = n_y

    def lookup(self, keys):
        keys = np.asarray(keys, dtype=np.int64)
        n = len(keys)
        idx = np.searchsorted(self.keys, keys)
        idx_c = np.clip(idx, 0, max(len(self.keys) - 1, 0))
        hit = np.zeros(n, dtype=bool)
        if len(self.keys):
            hit = (idx < len(self.keys)) & (self.keys[idx_c] == keys)
        cnt = np.zeros((n, self.n_y), dtype=np.float64)
        tot = np.zeros(n, dtype=np.float64)
        if hit.any():
            cnt[hit] = self.counts[idx_c[hit]]
            tot[hit] = self.totals[idx_c[hit]]
        return cnt, tot


class BackoffModel:
    """Rekurzivní interpolace; úrovně od nejjemnější po marginálu
    (poslední úroveň = marginála, všechny klíče 0)."""

    def __init__(self, levels_keys_train, y, n_y, m):
        self.levels = [Level(k, y, n_y) for k in levels_keys_train]
        self.n_y = n_y
        self.m = float(m)
        self.n_train = len(y)

    def logprob(self, levels_keys_query, y):
        y = np.asarray(y, dtype=np.int64)
        n = len(y)
        ar = np.arange(n)
        marg = self.levels[-1]
        cnt_m, _ = marg.lookup(np.zeros(n, dtype=np.int64))
        p = (cnt_m[ar, y] + self.m / self.n_y) / (
            self.n_train + self.m)
        for lvl, keys in zip(reversed(self.levels[:-1]),
                             reversed(levels_keys_query[:-1])):
            cnt, tot = lvl.lookup(keys)
            p = (cnt[ar, y] + self.m * p) / (tot + self.m)
        return np.log(np.clip(p, 1e-300, None))


def encode_pair_features(pair_sets, family, direction, positional,
                         feat_kind="var"):
    """Páry -> rysy. pair_sets: list seznamů párů (např. [trénink,
    evaluace]); slovníky bází a pozic jsou SPOLEČNÉ pro všechny
    sady. Vrací list dictů {b, v, y, pos, folio, n_b, n_pos, n_y}."""
    classes = I_CLASSES if family == "i" else E_CLASSES
    cidx = I_IDX if family == "i" else E_IDX
    n_y = len(classes)
    n_v = 2 if feat_kind == "dy" else n_y
    bases = {}
    pos_vals = {}

    def base_idx(s):
        j = bases.get(s)
        if j is None:
            j = len(bases)
            bases[s] = j
        return j

    def pos_idx(t):
        j = pos_vals.get(t)
        if j is None:
            j = len(pos_vals)
            pos_vals[t] = j
        return j

    out = []
    for pairs in pair_sets:
        n = len(pairs)
        b = np.zeros(n, dtype=np.int64)
        v = np.zeros(n, dtype=np.int64)
        y = np.zeros(n, dtype=np.int64)
        pos = np.zeros(n, dtype=np.int64)
        folio = np.zeros(n, dtype=np.int64)
        for k, pr in enumerate(pairs):
            if direction == "fwd":
                feat_w, targ_w = pr["w_left"], pr["w_right"]
                pidx = pr["pos_left"]
            else:
                feat_w, targ_w = pr["w_right"], pr["w_left"]
                pidx = pr["pos_left"] + 1
            if feat_kind == "var":
                vcls, base = extract_variant(feat_w, family)
                v[k] = cidx[vcls]
                b[k] = base_idx(base)
            else:  # 'dy'
                if feat_w.endswith("dy"):
                    v[k] = 1
                    base = feat_w[:-2]
                else:
                    v[k] = 0
                    base = feat_w
                b[k] = base_idx(base)
            ycls, _ = extract_variant(targ_w, family)
            y[k] = cidx[ycls]
            if positional:
                pb = pos_bucket(pidx, pr["n_words"])
                pos[k] = pos_idx((pb, pr["L"], pr["section"]))
            folio[k] = pr["fnum"]
        out.append({"b": b, "v": v, "y": y, "pos": pos,
                    "folio": folio, "n_b": len(bases),
                    "n_pos": max(len(pos_vals), 1), "n_y": n_y,
                    "n_v": n_v, "classes": classes})
    return out


class Contrast:
    """Jeden kontrast M1 vs M0 na daných rysech. PRIMÁRNÍ model:
    M1 backoff [(B,V), (B,), ()], m=10 — M1 je striktní zpřesnění
    M0, takže ΔLL měří přesně informaci V nad rámec B a permutační
    nula je známý přeučovací postih (interpretovatelný), nikoli
    sdružený P(Y|V) efekt. (Původní volba backoffu [(B,V), (V,), ()]
    se ukázala při kalibraci vychýlená: její permutační nula je
    systematicky kladná až +0,04 u rodiny e a +0,15 u P+, takže
    předem dané absolutní prahy 0,005 by byly nedosažitelné i pro
    pravé negativní kontroly. Změna je jen v odhadu modelu, ne
    v kritériích; původní model se uvádí jako citlivost "e1".)
    Citlivostní modely (jen prostý kontrast): "e1" původní
    [(B,V), (V,), ()] m=10; "m1" primární s m=1; "m100" primární
    s m=100."""

    def __init__(self, feat_tr, positional, feat_kind="var"):
        self.feat_tr = feat_tr
        self.positional = positional
        self.feat_kind = feat_kind
        self.n_y = feat_tr["n_y"]
        self.n_v = feat_tr["n_v"]
        self.n_pos = max(feat_tr["n_pos"], 1)
        y = feat_tr["y"]
        self.m0 = BackoffModel(self.keys_m0(feat_tr), y,
                               self.n_y, M_PRIOR)
        self.m1 = BackoffModel(self.keys_m1(feat_tr), y,
                               self.n_y, M_PRIOR)
        self.sens = {}
        if not positional:
            self.sens["e1"] = BackoffModel(
                self.keys_m1_e1(feat_tr), y, self.n_y, M_PRIOR)
            self.sens["m1"] = BackoffModel(
                self.keys_m1(feat_tr), y, self.n_y, 1.0)
            self.sens["m100"] = BackoffModel(
                self.keys_m1(feat_tr), y, self.n_y, 100.0)

    def _zero(self, feat):
        return np.zeros(len(feat["y"]), dtype=np.int64)

    def keys_m0(self, feat):
        if self.positional:
            return [feat["b"] * self.n_pos + feat["pos"],
                    feat["pos"], self._zero(feat)]
        return [feat["b"], self._zero(feat)]

    def keys_m1(self, feat):
        # primární: backoff na (B,) — striktní zpřesnění M0
        if self.positional:
            return [(feat["b"] * self.n_v + feat["v"])
                    * self.n_pos + feat["pos"],
                    feat["b"] * self.n_pos + feat["pos"],
                    feat["pos"], self._zero(feat)]
        return [feat["b"] * self.n_v + feat["v"],
                feat["b"], self._zero(feat)]

    def keys_m1_e1(self, feat):
        # původní volba: backoff na (V,) — jen citlivost
        if self.positional:
            return [(feat["b"] * self.n_v + feat["v"])
                    * self.n_pos + feat["pos"],
                    feat["v"] * self.n_pos + feat["pos"],
                    feat["pos"], self._zero(feat)]
        return [feat["b"] * self.n_v + feat["v"],
                feat["v"], self._zero(feat)]

    def delta(self, feat_ev):
        """(ΔLL, {citlivosti}, ll0, ll1, ll0v, ll1v)."""
        y = feat_ev["y"]
        ll0 = self.m0.logprob(self.keys_m0(feat_ev), y)
        ll1 = self.m1.logprob(self.keys_m1(feat_ev), y)
        sens = {}
        for tag, mdl in self.sens.items():
            if tag == "e1":
                ll = mdl.logprob(self.keys_m1_e1(feat_ev), y)
            else:
                ll = mdl.logprob(self.keys_m1(feat_ev), y)
            sens[tag] = float((ll - ll0).mean())
        return (float((ll1 - ll0).mean()), sens,
                float(ll0.mean()), float(ll1.mean()), ll0, ll1)

    def permutation_null(self, feat_ev, n_perm=NPERM):
        """Nulové rozdělení ΔLL: permutace V uvnitř (B, folio),
        modely pevné. Vrací pole ΔLL."""
        y = feat_ev["y"]
        ll0 = self.m0.logprob(self.keys_m0(feat_ev), y)
        base0 = float(ll0.mean())
        nulls = np.empty(n_perm, dtype=np.float64)
        rng = np.random.default_rng(SEED)
        for i in range(n_perm):
            fp = permute_v_within(feat_ev, rng)
            ll1 = self.m1.logprob(self.keys_m1(fp), y).mean()
            nulls[i] = float(ll1) - base0
        return nulls


def permute_v_within(feat, rng):
    """Permutace V uvnitř (B, folio)."""
    b, v, folio = feat["b"], feat["v"], feat["folio"]
    n = len(v)
    key = b.astype(np.int64) * 1000003 + folio
    order = np.lexsort((rng.random(n), key))
    order_key = np.argsort(key, kind="stable")
    v_perm = np.empty(n, dtype=np.int64)
    v_perm[order_key] = v[order]
    out = dict(feat)
    out["v"] = v_perm
    return out


def null_stats(nulls):
    return {"mean": float(nulls.mean()), "sd": float(nulls.std()),
            "p2.5": float(np.percentile(nulls, 2.5)),
            "p95": float(np.percentile(nulls, 95)),
            "p97.5": float(np.percentile(nulls, 97.5)),
            "max": float(nulls.max()), "n": int(len(nulls))}


def bootstrap_ci(ll1, ll0, folios, n_boot=NBOOT):
    """Blokový bootstrap ΔLL po foliích (seed 42)."""
    rng = np.random.default_rng(SEED)
    d = np.asarray(ll1) - np.asarray(ll0)
    folios = np.asarray(folios)
    uf = np.unique(folios)
    idx_by_f = [np.where(folios == f)[0] for f in uf]
    vals = np.empty(n_boot, dtype=np.float64)
    for i in range(n_boot):
        pick = rng.integers(0, len(uf), size=len(uf))
        sel = np.concatenate([idx_by_f[j] for j in pick])
        vals[i] = d[sel].mean()
    return {"mean": float(vals.mean()),
            "p2.5": float(np.percentile(vals, 2.5)),
            "p97.5": float(np.percentile(vals, 97.5))}


def run_contrast(train_pairs, eval_pairs, family, direction,
                 positional, feat_kind="var", n_perm=NPERM,
                 perm_null=True):
    """Jeden kontrast. Vrací dict s ΔLL, permutační nulou,
    citlivostmi a N."""
    feats = encode_pair_features([train_pairs, eval_pairs], family,
                                 direction, positional, feat_kind)
    feat_tr, feat_ev = feats
    con = Contrast(feat_tr, positional, feat_kind)
    dll, sens, ll0, ll1, ll0v, ll1v = con.delta(feat_ev)
    res = {"dll": dll, "sens": sens, "ll0": ll0, "ll1": ll1,
           "n_train": len(train_pairs),
           "n_eval": len(eval_pairs), "n_b": feat_tr["n_b"],
           "n_pos": feat_tr["n_pos"],
           "delta_pairs": (ll1v - ll0v).tolist(),
           "folio_ev": feat_ev["folio"].tolist()}
    if perm_null:
        nulls = con.permutation_null(feat_ev, n_perm)
        res["null"] = null_stats(nulls)
        res["boot"] = bootstrap_ci(ll1v, ll0v, feat_ev["folio"])
    return res


# ------------------------------------------------------------------ kontroly
def split_calib_folds(pairs):
    """Kalibrační folia na poloviny: prvních 9 vs. posledních 10
    v pevném pořadí CALIB."""
    first = set(CALIB[:9])
    a = [p for p in pairs if p["fnum"] in first]
    b = [p for p in pairs if p["fnum"] not in first]
    return a, b


def crossfit(pairs, family, direction, positional, feat_kind="var",
             n_perm=NPERM, perm_null=True):
    """2-násobné křížové dělení kalibračních párů: trénink A /
    test B a naopak; ΔLL sloučeno váženým průměrem; nuly sloučeny.
    Vrací dict."""
    a, b = split_calib_folds(pairs)
    outs = []
    for tr, ev in ((a, b), (b, a)):
        outs.append(run_contrast(tr, ev, family, direction,
                                 positional, feat_kind, n_perm,
                                 perm_null))
    n_tot = sum(o["n_eval"] for o in outs)
    dll = sum(o["dll"] * o["n_eval"] for o in outs) / n_tot
    sens = {}
    for tag in ("e1", "m1", "m100"):
        if all(tag in o["sens"] for o in outs):
            sens[tag] = sum(o["sens"][tag] * o["n_eval"]
                            for o in outs) / n_tot
    res = {"dll": dll, "sens": sens, "n_eval": n_tot,
           "n_train": sum(o["n_train"] for o in outs),
           "folds": outs}
    # sloučený blokový bootstrap ze spojených párů obou foldů
    d_all = np.concatenate(
        [np.asarray(o["delta_pairs"]) for o in outs])
    f_all = np.concatenate(
        [np.asarray(o["folio_ev"]) for o in outs])
    res["boot"] = bootstrap_ci(d_all, np.zeros_like(d_all), f_all)
    if perm_null:
        # sloučená nula: průměr nul obou foldů (každá 2 000)
        means = [o["null"]["mean"] for o in outs]
        p95s = [o["null"]["p95"] for o in outs]
        res["null"] = {"mean": float(np.mean(means)),
                       "p95": float(np.mean(p95s)),
                       "p2.5": float(np.mean(
                           [o["null"]["p2.5"] for o in outs])),
                       "p97.5": float(np.mean(
                           [o["null"]["p97.5"] for o in outs])),
                       "fold_nulls": [o["null"] for o in outs]}
    return res


def inject_codes(lines, family):
    """P+ : každému tokenu v řádku přiřadit akt A/B/C (řetězec:
    první rovnoměrně, další = předchozí s p=0,8, jinak rovnoměrný
    nový); kód na konec základu (i: in/iin/iiin; e: e/ee/eee).
    Vrací nové řádky (stejná struktura, změněná slova)."""
    codes = {"i": {"A": "in", "B": "iin", "C": "iiin"},
             "e": {"A": "e", "B": "ee", "C": "eee"}}
    code_of = codes[family]
    rng = np.random.default_rng(SEED)
    acts = ["A", "B", "C"]
    new_lines = []
    for ln in lines:
        if not ln.get("prose"):
            new_lines.append(ln)
            continue
        slots = ln["slots"]
        words_idx = [i for i, s in enumerate(slots)
                     if s[0] == "word"]
        new_slots = list(slots)
        prev_act = None
        for wi in words_idx:
            if prev_act is None or rng.random() >= 0.8:
                act = acts[rng.integers(0, 3)]
            else:
                act = prev_act
            prev_act = act
            w = slots[wi][1]
            _, base = extract_variant(w, family)
            new_slots[wi] = ("word", base + code_of[act])
        nl = dict(ln)
        nl["slots"] = new_slots
        nl["words"] = [s[1] for s in new_slots if s[0] == "word"]
        nl["toks"] = [s[1] if s[0] == "word" else None
                      for s in new_slots]
        new_lines.append(nl)
    return new_lines


def generate_bigram(lines, seed=SEED):
    """N3: bigramový generátor trénovaný na slovech kalibračních
    řádků P (add-alpha 0,1); generuje stejné řádky (stejná délka
    ve slovech, stejné folio/L/sekce). Reset na začátku řádku."""
    rng = np.random.default_rng(seed)
    vocab = sorted({w for ln in lines if ln.get("prose")
                    for w in ln["words"]})
    vi = {w: i for i, w in enumerate(vocab)}
    n_v = len(vocab)
    start_counts = np.zeros(n_v, dtype=np.float64)
    bi_counts = np.zeros((n_v, n_v), dtype=np.float64)
    for ln in lines:
        if not ln.get("prose"):
            continue
        ws = ln["words"]
        if not ws:
            continue
        start_counts[vi[ws[0]]] += 1.0
        for a, b in zip(ws, ws[1:]):
            bi_counts[vi[a], vi[b]] += 1.0
    start_p = (start_counts + ALPHA) / (
        start_counts.sum() + ALPHA * n_v)
    row_tot = bi_counts.sum(axis=1, keepdims=True)
    bi_p = (bi_counts + ALPHA) / (row_tot + ALPHA * n_v)

    def sample_row(p):
        return int(rng.choice(n_v, p=p))

    new_lines = []
    for ln in lines:
        if not ln.get("prose"):
            new_lines.append(ln)
            continue
        n_words = len(ln["words"])
        if n_words == 0:
            new_lines.append(ln)
            continue
        ws = [vocab[sample_row(start_p)]]
        for _ in range(n_words - 1):
            ws.append(vocab[sample_row(bi_p[vi[ws[-1]]])])
        # zapsat slova zpět do slotů (zachovat bariéry)
        new_slots = []
        wi = 0
        for s in ln["slots"]:
            if s[0] == "word":
                new_slots.append(("word", ws[wi]))
                wi += 1
            else:
                new_slots.append(s)
        nl = dict(ln)
        nl["slots"] = new_slots
        nl["words"] = ws
        nl["toks"] = [s[1] if s[0] == "word" else None
                      for s in new_slots]
        new_lines.append(nl)
    return new_lines


def load_f120(path):
    """Načtení F120_dipl.txt (ReF): dict ref -> text, pořadí.
    Stejná logika jako test_rozsireni_historicke.load_lines."""
    lines, order, cur = {}, [], None
    ref_re = re.compile(r"^F120-(\S+)$")
    for raw in open(path, encoding="utf-8"):
        s = raw.rstrip("\n")
        m = ref_re.match(s.strip())
        if m:
            cur = m.group(1)
            lines[cur] = []
            order.append(cur)
            continue
        if cur is None or not s.strip():
            continue
        if s.startswith(("F120:", "Referenzkorpus")) \
                or s.strip().isdigit() or s.startswith("\x0c"):
            continue
        if s.strip() in ("Diplomatischer Lesetext",
                         "Modernisierter Lesetext"):
            continue
        lines[cur].append(s.strip())
    return {k: " ".join(v) for k, v in lines.items()}, order


PUNCT = ".,;:!?()[]\"'„“”‚‘’—–-/\\|*_=+<>#@~`^$%&"


def f120_pairs(path):
    """Páry po sobě jdoucích slov uvnitř ReF-bloku. Vrací
    (páry, počet bloků). Slova: whitespace, malá písmena,
    ořezaná interpunkce; jen tokeny s aspoň jedním písmenem."""
    texts, order = load_f120(path)
    pairs = []
    for ref in order:
        toks = []
        for raw in texts[ref].split():
            t = raw.strip(PUNCT).lower()
            if any(c.isalpha() for c in t):
                toks.append(t)
        for k in range(len(toks) - 1):
            pairs.append({"w_left": toks[k], "w_right": toks[k + 1],
                          "fnum": hash(ref) % 100000,
                          "L": "?", "section": "F120",
                          "pos_left": k, "n_words": len(toks),
                          "page": ref, "_ref": ref})
    return pairs, len(order)


def f120_split(pairs):
    """2-násobné dělení podle pořadí bloků (první polovina vs.
    druhá polovina)."""
    refs = []
    for p in pairs:
        if p["_ref"] not in refs:
            refs.append(p["_ref"])
    half = len(refs) // 2
    first = set(refs[:half])
    a = [p for p in pairs if p["_ref"] in first]
    b = [p for p in pairs if p["_ref"] not in first]
    return a, b


def crossfit_f120(pairs, family, direction, positional,
                  feat_kind="var", n_perm=NPERM):
    """Křížové dělení pro F120 (dělení podle bloků, ne folií)."""
    a, b = f120_split(pairs)
    outs = []
    for tr, ev in ((a, b), (b, a)):
        outs.append(run_contrast(tr, ev, family, direction,
                                 positional, feat_kind, n_perm))
    n_tot = sum(o["n_eval"] for o in outs)
    dll = sum(o["dll"] * o["n_eval"] for o in outs) / n_tot
    sens = {}
    for tag in ("e1", "m1", "m100"):
        if all(tag in o["sens"] for o in outs):
            sens[tag] = sum(o["sens"][tag] * o["n_eval"]
                            for o in outs) / n_tot
    res = {"dll": dll, "sens": sens, "n_eval": n_tot,
           "n_train": sum(o["n_train"] for o in outs),
           "folds": outs}
    d_all = np.concatenate(
        [np.asarray(o["delta_pairs"]) for o in outs])
    f_all = np.concatenate(
        [np.asarray(o["folio_ev"]) for o in outs])
    res["boot"] = bootstrap_ci(d_all, np.zeros_like(d_all), f_all)
    res["null"] = {"mean": float(np.mean(
        [o["null"]["mean"] for o in outs])),
        "p95": float(np.mean([o["null"]["p95"] for o in outs])),
        "p2.5": float(np.mean([o["null"]["p2.5"] for o in outs])),
        "p97.5": float(np.mean(
            [o["null"]["p97.5"] for o in outs])),
        "fold_nulls": [o["null"] for o in outs]}
    return res


# ------------------------------------------------------------------ hlavní běh
def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out = {"test": "kody-ukonu",
           "kriteria": "test-kody-ukonu-kriteria.md",
           "kriteria_schvaleno": "2026-12-19 23:48 CET (Stanislav)",
           "seed": SEED, "n_perm": NPERM, "n_boot": NBOOT,
           "m_prior": M_PRIOR, "alpha": ALPHA,
           "kalibracni_folia": CALIB,
           "historicke_kontroly_zmrazeno": {
               "Hs. 15 (Temmen 1998)": {
                   "stav": "kandidát",
                   "duvod": "Edice Temmen (1998) jako PDF se otevírá "
                            "(ověřeno 19. 12. 2026 i 20. 12. 2026); "
                            "tabulka značek s. 72–73, obr. 2 a f. 19r "
                            "nebyly proti vyobrazením v edici ověřeny "
                            "(OCR text tabulku jako text nezachycuje); "
                            "anotovaný běžící text pro postup P není "
                            "připraven. Jako data v tomto běhu "
                            "nepoužitelná."},
               "VCF 17 (Leiden, 1575–1600)": {
                   "stav": "kandidát",
                   "duvod": "Digitální objekt "
                            "(hdl.handle.net/1887.1/item:1914032) vrací "
                            "HTTP 403 (ověřeno 19. 12. i 20. 12. 2026); "
                            "obrazy nedostupné."},
               "RB 005": {
                   "stav": "nepoužitelná v tomto běhu",
                   "duvod": "Vyžaduje nezávislou paleografickou "
                            "kontrolu a přesnou dataci vrstvy; "
                            "neprovedeno."},
               "CPG 597 Heidelberg (1426)": {
                   "stav": "nedostupná",
                   "duvod": "Digitální originál vrací Access Denied."},
               "Řecké prameny (Carlotta 2022)": {
                   "stav": "srovnávací tradice, ne data",
                   "duvod": "Žánrově a jazykově odlišná tradice; "
                            "nelze na ni použít postup P."},
               "VCQ 17": {
                   "stav": "provenience ověřena Karlem",
                   "duvod": "Widemannův sborník, Augsburg 1588–1595; "
                            "neplést se Strahovem DD 34. Není to "
                            "kontrolní korpus pro postup P."},
           }}
    # --- 1. parsování a ověření dělení
    data = {}
    for name in ("ZL3b", "IT2a"):
        path = os.path.join(VOY, "data", name + "-n.txt")
        with open(path, encoding="utf-8", errors="ignore") as fh:
            raw_lines = fh.readlines()
        lines = parse_lines_r4(raw_lines)
        n_tr = triples_r4(lines)
        cal = [ln for ln in lines if ln["fnum"] in CALIB]
        n_tr_cal = triples_r4(cal)
        ev = [ln for ln in lines if ln["fnum"] not in CALIB]
        n_tr_ev = triples_r4(ev)
        exp = EXPECT_TRIPLES[name]
        ok = (n_tr == exp["total"] and n_tr_cal == exp["calib"]
              and n_tr_ev == exp["eval"])
        print(f"{name}: trojic {n_tr} (oček. {exp['total']}), "
              f"kalibrace {n_tr_cal} (oček. {exp['calib']}), "
              f"hodnocení {n_tr_ev} (oček. {exp['eval']}) -> "
              f"{'SHODA' if ok else 'NESOUHLASÍ'}", flush=True)
        assert ok, f"nesouhlas trojic {name}"
        folios = sorted({ln["fnum"] for ln in lines
                         if ln.get("prose")})
        data[name] = {"lines": lines,
                      "sha256": file_sha256(path),
                      "folios_prose": folios}
    union = sorted(set(data["ZL3b"]["folios_prose"])
                   | set(data["IT2a"]["folios_prose"]))
    # folia s aspoň jednou čistou trojicí (ověřeno průzkumem)
    union_tr = set()
    for name in ("ZL3b", "IT2a"):
        for ln in data[name]["lines"]:
            if not ln.get("prose"):
                continue
            slots = ln["slots"]
            has = any(slots[i][0] == "word"
                      and slots[i + 1][0] == "word"
                      and slots[i + 2][0] == "word"
                      for i in range(len(slots) - 2))
            if has:
                union_tr.add(ln["fnum"])
    eval_folios = sorted(union_tr - set(CALIB))
    print(f"unie folií s čistou trojicí: {len(union_tr)} "
          f"(oček. {FOLIO_UNION_N}), hodnoticích: "
          f"{len(eval_folios)}", flush=True)
    assert len(union_tr) == FOLIO_UNION_N
    assert len(eval_folios) == 80
    out["hodnotici_folia"] = eval_folios
    out["data_sha256"] = {n: data[n]["sha256"]
                          for n in ("ZL3b", "IT2a")}
    out["trojice"] = {n: EXPECT_TRIPLES[n]
                      for n in ("ZL3b", "IT2a")}

    # --- páry na kalibračních a hodnoticích foliích
    pairs = {}
    for name in ("ZL3b", "IT2a"):
        lines = data[name]["lines"]
        cal_lines = [ln for ln in lines if ln["fnum"] in CALIB]
        ev_lines = [ln for ln in lines
                    if ln["fnum"] in eval_folios]
        pairs[name] = {
            "calib": pairs_from_lines(cal_lines),
            "eval": pairs_from_lines(ev_lines)}
        print(f"{name}: párů kalibrace "
              f"{len(pairs[name]['calib'])}, hodnocení "
              f"{len(pairs[name]['eval'])}", flush=True)
    out["pocty_paru"] = {
        n: {"kalibrace": len(pairs[n]["calib"]),
            "hodnoceni": len(pairs[n]["eval"])}
        for n in ("ZL3b", "IT2a")}

    # --- 2.+3. kontroly a validace na kalibračních foliích
    validation = {}
    for family in ("i", "e"):
        for name in ("ZL3b", "IT2a"):
            cal_pairs = pairs[name]["calib"]
            print(f"== validace {family} {name} ==", flush=True)
            # N1: permutační nula na skutečných kalibračních párech
            # (její střed musí být u nuly); dll_cal je pozorovaný
            # signál na kalibrační sadě (sekundární číslo)
            real_cal = crossfit(cal_pairs, family, "fwd", False)
            # P+ syntetická (vpřed, poziční, vzad-sekundárně)
            inj_lines = inject_codes(
                [ln for ln in data[name]["lines"]
                 if ln["fnum"] in CALIB], family)
            inj_pairs = pairs_from_lines(inj_lines)
            pp = crossfit(inj_pairs, family, "fwd", False)
            pp_pos = crossfit(inj_pairs, family, "fwd", True,
                              perm_null=False)
            pp_bwd = crossfit(inj_pairs, family, "bwd", False,
                              perm_null=False)
            # N2 (-dy) + poziční
            n2 = crossfit(cal_pairs, family, "fwd", False,
                          feat_kind="dy")
            n2_pos = crossfit(cal_pairs, family, "fwd", True,
                              feat_kind="dy", perm_null=False)
            # N3 (bigramový generátor) + poziční
            gen_lines = generate_bigram(
                [ln for ln in data[name]["lines"]
                 if ln["fnum"] in CALIB])
            gen_pairs = pairs_from_lines(gen_lines)
            n3 = crossfit(gen_pairs, family, "fwd", False)
            n3_pos = crossfit(gen_pairs, family, "fwd", True,
                              perm_null=False)
            # N4 (F120) + poziční
            f120p, n_blocks = f120_pairs(
                os.path.join(VOY, "data-historicke",
                             "F120_dipl.txt"))
            n4 = None
            n4_pos = None
            n4_status = "nedostupná"
            if len(f120p) >= 200:
                n4 = crossfit_f120(f120p, family, "fwd", False)
                n4_pos = crossfit_f120(f120p, family, "fwd", True)
                n4_status = "provedena"
            v1 = (pp["dll"] >= 0.02
                  and pp["dll"] > pp["null"]["p95"])
            v2 = True
            v2_detail = {}
            # N1: střed permutační nuly skutečných dat u nuly
            m1 = real_cal["null"]["mean"]
            ok1 = abs(m1) <= 0.005
            v2_detail["N1"] = {"null_mean": m1,
                               "null_p2.5":
                                   real_cal["null"]["p2.5"],
                               "null_p97.5":
                                   real_cal["null"]["p97.5"],
                               "dll_calibrovany": real_cal["dll"],
                               "ok": ok1}
            v2 = v2 and ok1
            for tag, ctrl in (("N2", n2), ("N3", n3), ("N4", n4)):
                if ctrl is None:
                    continue
                ok = (abs(ctrl["dll"]) <= 0.005
                      and ctrl["null"]["p2.5"]
                      <= ctrl["dll"]
                      <= ctrl["null"]["p97.5"])
                v2_detail[tag] = {"dll": ctrl["dll"],
                                  "null_p2.5":
                                      ctrl["null"]["p2.5"],
                                  "null_p97.5":
                                      ctrl["null"]["p97.5"],
                                  "ok": ok}
                v2 = v2 and ok
            valid = bool(v1 and v2)
            print(f"  P+ dll={pp['dll']:.4f} "
                  f"(null p95={pp['null']['p95']:.4f}; "
                  f"boot 95% [{pp['boot']['p2.5']:.4f}, "
                  f"{pp['boot']['p97.5']:.4f}]) V1={v1}; "
                  f"V2={v2} valid={valid}", flush=True)
            print(f"  N1 null_mean={m1:.4f} "
                  f"(dll_cal={real_cal['dll']:.4f}); "
                  f"N2 dll={n2['dll']:.4f} "
                  f"(null [{n2['null']['p2.5']:.4f}, "
                  f"{n2['null']['p97.5']:.4f}]); "
                  f"N3 dll={n3['dll']:.4f} "
                  f"(null [{n3['null']['p2.5']:.4f}, "
                  f"{n3['null']['p97.5']:.4f}]); "
                  f"N4 {n4_status}" +
                  (f" dll={n4['dll']:.4f}" if n4 else ""),
                  flush=True)
            validation.setdefault(family, {})[name] = {
                "P+": {"dll": pp["dll"],
                       "sens": pp["sens"],
                       "dll_pos": pp_pos["dll"],
                       "dll_bwd": pp_bwd["dll"],
                       "boot": pp["boot"],
                       "null": pp["null"], "n_eval": pp["n_eval"]},
                "N1": {"dll_calibrovany": real_cal["dll"],
                       "null": real_cal["null"],
                       "n_eval": real_cal["n_eval"]},
                "N2": {"dll": n2["dll"],
                       "sens": n2["sens"],
                       "dll_pos": n2_pos["dll"],
                       "null": n2["null"], "n_eval": n2["n_eval"]},
                "N3": {"dll": n3["dll"],
                       "sens": n3["sens"],
                       "dll_pos": n3_pos["dll"],
                       "null": n3["null"], "n_eval": n3["n_eval"]},
                "N4": ({"dll": n4["dll"],
                        "sens": n4["sens"],
                        "dll_pos": n4_pos["dll"],
                        "null": n4["null"], "n_eval": n4["n_eval"],
                        "status": n4_status}
                       if n4 else {"status": n4_status,
                                   "n_paru": len(f120p)}),
                "N4_bloku": n_blocks,
                "V1": bool(v1), "V2": bool(v2),
                "V2_detail": v2_detail, "valid": valid}
    out["validace"] = validation

    validated = {fam: all(validation[fam][n]["valid"]
                          for n in ("ZL3b", "IT2a"))
                 for fam in ("i", "e")}
    out["validovane_rodiny"] = validated
    print("validované rodiny:", validated, flush=True)

    # --- 4. hodnocení Voynicha (jen validované rodiny)
    evaluation = {}
    for family in ("i", "e"):
        if not validated[family]:
            evaluation[family] = {
                "status": "nevalidováno — nehodnoceno"}
            continue
        for name in ("ZL3b", "IT2a"):
            print(f"== hodnocení {family} {name} ==", flush=True)
            res_f = run_contrast(pairs[name]["calib"],
                                 pairs[name]["eval"], family,
                                 "fwd", False)
            res_f_pos = run_contrast(pairs[name]["calib"],
                                     pairs[name]["eval"], family,
                                     "fwd", True)
            res_b = run_contrast(pairs[name]["calib"],
                                 pairs[name]["eval"], family,
                                 "bwd", False)
            res_b_pos = run_contrast(pairs[name]["calib"],
                                     pairs[name]["eval"], family,
                                     "bwd", True)
            evaluation.setdefault(family, {})[name] = {
                "fwd": {k: res_f[k] for k in
                        ("dll", "sens", "ll0", "ll1",
                         "null", "boot", "n_eval", "n_train")},
                "fwd_pos": {k: res_f_pos[k] for k in
                            ("dll", "sens", "ll0", "ll1",
                             "null", "boot", "n_eval")},
                "bwd": {k: res_b[k] for k in
                        ("dll", "sens", "ll0", "ll1",
                         "null", "boot", "n_eval")},
                "bwd_pos": {k: res_b_pos[k] for k in
                            ("dll", "sens", "ll0", "ll1",
                             "null", "boot", "n_eval")}}
            print(f"  fwd dll={res_f['dll']:.4f} "
                  f"(null p95={res_f['null']['p95']:.4f}; "
                  f"boot 95% [{res_f['boot']['p2.5']:.4f}, "
                  f"{res_f['boot']['p97.5']:.4f}]) "
                  f"fwd_pos dll={res_f_pos['dll']:.4f}; "
                  f"bwd dll={res_b['dll']:.4f}", flush=True)
    out["hodnoceni"] = evaluation

    # --- 5. verdikt podle §3.5 (na rodinu + konjunkce)
    def fam_verdict(fam):
        if not validated[fam]:
            return "NEROZHODNUTO"
        ok_all = True
        rej_all = True
        for name in ("ZL3b", "IT2a"):
            ev = evaluation[fam][name]
            pp = validation[fam][name]["P+"]
            negs = [validation[fam][name][t]["dll"]
                    for t in ("N2", "N3")
                    if "dll" in validation[fam][name][t]]
            if "dll" in validation[fam][name]["N4"]:
                negs.append(validation[fam][name]["N4"]["dll"])
            negs_pos = [validation[fam][name][t]["dll_pos"]
                        for t in ("N2", "N3")
                        if "dll_pos" in validation[fam][name][t]]
            if "dll_pos" in validation[fam][name]["N4"]:
                negs_pos.append(
                    validation[fam][name]["N4"]["dll_pos"])
            dll = ev["fwd"]["dll"]
            dll_pos = ev["fwd_pos"]["dll"]
            # dolní 95% mez ΔLL(P+) = blokový bootstrap (sloučený)
            pp_lb = pp["boot"]["p2.5"]
            cond_a = (dll >= pp["dll"] or dll >= pp_lb)
            cond_b = dll > 0.02
            cond_c = (dll - max(negs) >= 0.015) if negs else False
            # poziční kontrola přežije, jen když poziční kontrast
            # splní totéž co prostý (vůči poziční P+ a pozičním
            # negativním kontrolám)
            cond_d = (dll_pos > 0.02
                      and dll_pos >= pp["dll_pos"]
                      and (dll_pos - max(negs_pos) >= 0.015
                           if negs_pos else False))
            pod = cond_a and cond_b and cond_c and cond_d
            rej = (abs(dll) <= 0.005
                   and ev["fwd"]["null"]["p2.5"] <= dll
                   <= ev["fwd"]["null"]["p97.5"])
            ok_all = ok_all and pod
            rej_all = rej_all and rej
            evaluation[fam][name]["verdict_detail"] = {
                "cond_a_dll_ge_P+": bool(cond_a),
                "cond_b_dll_gt_0.02": bool(cond_b),
                "cond_c_margin_0.015": bool(cond_c),
                "cond_d_pos_prežije": bool(cond_d),
                "neg_max": max(negs) if negs else None,
                "neg_pos_max": max(negs_pos) if negs_pos else None,
                "P+_dll": pp["dll"],
                "P+_boot_p2.5": pp_lb,
                "P+_dll_pos": pp["dll_pos"]}
        if ok_all:
            return "PODPOŘENO"
        if rej_all:
            return "NEPODPOŘENO"
        return "NEROZHODNUTO"

    verdicts = {fam: fam_verdict(fam) for fam in ("i", "e")}
    if all(v == "PODPOŘENO" for v in verdicts.values()):
        overall = "PODPOŘENO"
    elif all(v == "NEPODPOŘENO" for v in verdicts.values()):
        overall = "NEPODPOŘENO"
    else:
        overall = "NEROZHODNUTO"
    out["verdikt_rodiny"] = verdicts
    out["verdikt"] = overall
    print("verdikt rodiny:", verdicts, "celkem:", overall,
          flush=True)

    with open(os.path.join(VOY, "test-kody-ukonu.json"), "w",
              encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("zapsáno test-kody-ukonu.json", flush=True)
    return out


if __name__ == "__main__":
    main()
