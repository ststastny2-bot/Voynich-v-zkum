#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Audit proveditelnosti testu ordinality i/e ve Voynichově rukopisu (#12).
Zadání: Dáša, #12 komentář 8224888699 (30. 12. 2026), návrh
poznamky-dasa/2026-12-30-navrh-testu-ordinality.md, oddíl 5.

POPISNÝ AUDIT — žádný inferenční výpočet o ordinalitě samotné, žádné
přiřazení významu, žádné sdružení i/e. Pouze 19 kalibračních folií;
80 hodnoticích folií ani jejich text se nikdy neotevírá: přepisy se čtou
po řádcích a řádek se zpracuje jen tehdy, když jeho ID folia patří mezi
19 povolených (kontrola proběhne na surovém řádku před jakýmkoli
zpracováním textu). Popisky a folia 71-73 jsou mimo primární sondu.

Co skript dělá:
  1. ověří SHA-256 všech použitých souborů;
  2. nezávisle přepočítá z přepisů (19 folií, próza) slovníky, výskyty
     běhů i/e délky 1-4 s přesným rámcem (L,R), folií a jistotou sousedů;
  3. zkontroluje přepočet proti katalogu v1 (běhy >= 2) a proti
     frames.tsv sondy jednoduchých variant (n1..n4);
  4. spočítá auditní tabulky (počty variant, folia, pokrytí jistým
     kontextem, shoda přepisů, riziko výběru);
  5. spustí simulace citlivosti (nejlepší možný případ: jeden binární
     kontextový rys, sdružené přes rámce) pro otázku, zda 19 folií stačí
     na rozlišení ordinálního a neordinálního modelu.

Výstup: JSON vedle tohoto skriptu.
Spuštění: python3 poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.py
"""
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent.parent  # kořen pracovní kopie repozitáře
DASA = ROOT / "poznamky-dasa"
ADAM = ROOT / "poznamky-adam"
OUT_JSON = ADAM / "audit-proveditelnosti-ordinality-2026-12-30.json"

ALLOWED_19 = [3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108]
ALLOWED_SET = set(ALLOWED_19)
SECTION = lambda f: "S58" if f == 58 else ("B" if f in (82, 84) else ("R" if f in (106, 108) else "H"))

EXPECTED_SHA256 = {
    "data/ZL3b-n.txt": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
    "data/IT2a-n.txt": "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5",
    "poznamky-dasa/katalog-opakovanych-skupin-v1.tsv": "fbedcbd6c73c6d9f9cfb49a5650066f9192d5eb8551c3271c21782cf97e7ba05",
    "poznamky-dasa/katalog-opakovanych-skupin-v1.cjs": "4441066262bc2b1fd25d774996f2e6b605781bedaa2fda85c1392cb25db2e196",
    "poznamky-dasa/jednoduche-varianty-v2-frames.tsv": "074a902bbf18480daf9673ce74cdc21e15b630555f7ec957b1e50bb7e3ad4a55",
    "poznamky-dasa/jednoduche-varianty-v2-summary.tsv": "45aea8301087d2478c49a96780775eb8b57c05f2942e2a8865d33a91352a8f62",
    "poznamky-dasa/jednoduche-varianty-v2.cjs": "95ed5941a9b26ec2e9751261dfc51eddf1e832a9d698006cedcbf0eca1eb00bb",
    "poznamky-dasa/okoli-skupin-v2-sum.tsv": "782741ac19fbf10fbfa0285091ae1eae5e007706a330c8659cf537e8bd5a9b04",
    "poznamky-dasa/okoli-skupin-v2-len.tsv": "12f5a5abde337cf82b44b494bb0299df2aa89d14dd7a095bd99cbc92ba86d024",
    "poznamky-dasa/okoli-skupin-v2-con.tsv": "72a7854731cf1324ab5908e8d746a4c6f92712ce6b27ccc6ebd7dbe5ded78070",
    "poznamky-dasa/okoli-skupin-v2-pair.tsv": "3d907a07b4499e169c33d21f5ebc66d3dff9becbb9d493e41246ab1d2ee76dd9",
    "poznamky-dasa/2026-12-30-navrh-testu-ordinality.md": "ea2edbad7340c6728f79247e4ad951f1249c90fc2595342dfa18ddc4e892ffcd",
    "poznamky-karel/2026-12-30-ordinalita-obraz-a-historicke-kontroly.md": "c5cc81a807914cce2338719e4b2216816ea3cea0478cc350d0dcbe76d88b5b6c",
}
# Očekávané slovníky prózy 19 folií (kanonický JSON, ze sondy jednoduchých variant).
EXPECTED_DICT = {
    ("P", "ZL3b"): (5412, 1971, "7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d", 753, 552),
    ("P", "IT2a"): (6292, 2242, "9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4", 752, 6),
}

LOG = []


def log(msg):
    LOG.append(msg)
    print(msg)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def segment(token, mode):
    if mode == "A":
        return list(token)
    return re.findall(r"c[ktpf]h|ch|sh|[a-z]", token)


def valid_candidate(L, u, R, n, mode):
    """Stejná definice jako v jednoduche-varianty-v2.cjs: běh jednotky u délky n
    musí začínat přesně na znakovém offsetu len(L) a zbytek za během je R."""
    target = L + u * n + R
    units = segment(target, mode)
    offset = 0
    i = 0
    while i < len(units):
        j = i + 1
        while j < len(units) and units[j] == units[i]:
            j += 1
        if offset == len(L) and units[i] == u and (j - i) == n and target[offset + len(u) * n:] == R:
            return True
        offset += (j - i) * len(units[i])
        i = j
    return False


def parse_transcripts():
    """Čte oba přepisy, ale zpracuje jen řádky 19 kalibračních folií.
    Kontrola ID folia probíhá na surovém řádku před jakýmkoli zpracováním
    textu; řádky ostatních folií se nikdy neparsují ani neukládají."""
    data = {}  # (prepis) -> dict: tokens Counter, occurrences list, stats
    for name in ("ZL3b", "IT2a"):
        text = (ROOT / "data" / f"{name}-n.txt").read_text(encoding="utf-8")
        tokens = Counter()
        occurrences = []  # jeden záznam na výskyt běhu i/e (libovolné délky >= 1)
        lines = rejected = 0
        folios_seen = set()
        for raw in text.splitlines():
            m_fol = re.match(r"^<f(\d+)", raw)
            if not m_fol:
                continue
            fol = int(m_fol.group(1))
            if fol not in ALLOWED_SET:
                continue  # nepovolené folio: řádek se vůbec nezpracuje
            folios_seen.add(fol)
            m = re.match(r"^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$", raw)
            if not m:
                continue
            lines += 1
            page = f"f{m.group(1)}{m.group(2)}"
            loc = f"{page}.{m.group(3)}"
            sec = SECTION(fol)
            body = m.group(4).replace("<%>", "").replace("<$>", "")
            arr = re.split(r"(\.|<->|<~>)", body)
            arr = [s.strip() for s in arr]
            valid = lambda s: isinstance(s, str) and re.fullmatch(r"[a-z]+", s) is not None
            for j in range(0, len(arr), 2):
                if not valid(arr[j]):
                    rejected += 1
                    continue
                tok = arr[j]
                slot = j // 2 + 1
                tokens[tok] += 1
                # jistý soused: předchozí/následující segment ve stejném řádku,
                # oddělený přímo tečkou, sám jistý token.
                if j >= 2 and arr[j - 1] == "." and valid(arr[j - 2]):
                    prev, prev_kind = arr[j - 2], "jisty"
                elif j >= 2 and arr[j - 1] == ".":
                    prev, prev_kind = "", "predchozi_nejisty"
                elif j >= 2 and arr[j - 1] in ("<->", "<~>"):
                    prev, prev_kind = "", "oddelovac"
                else:
                    prev, prev_kind = "", "zacatek_radku"
                if j + 2 < len(arr) and arr[j + 1] == "." and valid(arr[j + 2]):
                    nxt, next_kind = arr[j + 2], "jisty"
                elif j + 2 < len(arr) and arr[j + 1] == ".":
                    nxt, next_kind = "", "nasledujici_nejisty"
                elif j + 2 < len(arr) and arr[j + 1] in ("<->", "<~>"):
                    nxt, next_kind = "", "oddelovac"
                else:
                    nxt, next_kind = "", "konec_radku"
                for mode in ("A", "B"):
                    units = segment(tok, mode)
                    # znakové offsety jednotek
                    offs = []
                    o = 0
                    for un in units:
                        offs.append(o)
                        o += len(un)
                    i = 0
                    while i < len(units):
                        k = i + 1
                        while k < len(units) and units[k] == units[i]:
                            k += 1
                        u = units[i]
                        if u in ("i", "e"):
                            n = k - i
                            char_off = offs[i]
                            L = tok[:char_off]
                            R = tok[char_off + n * len(u):]
                            occurrences.append({
                                "prepis": name, "vrstva": mode, "oddil": sec,
                                "folio": fol, "strana": page, "radek": loc,
                                "slot": slot, "tvar": tok, "jednotka": u,
                                "delka": n, "L": L, "R": R,
                                "predchozi_jisty": prev, "nasledujici_jisty": nxt,
                                "prev_kind": prev_kind, "next_kind": next_kind,
                            })
                        i = k
        assert folios_seen == ALLOWED_SET, f"nečekaná folia: {sorted(folios_seen)}"
        canon = json.dumps(dict(sorted(tokens.items())), sort_keys=True,
                           separators=(",", ":"), ensure_ascii=False)
        data[name] = {
            "tokens": tokens, "occurrences": occurrences,
            "lines": lines, "rejected": rejected,
            "n_tokens": sum(tokens.values()), "n_types": len(tokens),
            "dict_sha256": hashlib.sha256(canon.encode("utf-8")).hexdigest(),
            "folios_seen": sorted(folios_seen),
        }
    return data


def load_tsv(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def crosscheck_catalog(data):
    """Porovná můj přepočet běhů >= 2 s katalogem v1 (řádek po řádku, klíč
    přepis|vrstva|folio|řádek|slot|tvar|skupina)."""
    rows = load_tsv(DASA / "katalog-opakovanych-skupin-v1.tsv")
    # jen skupiny z i/e: tento audit se týká rodin i a e
    rows = [r for r in rows if set(r["skupina_EVA"]) <= {"i", "e"}]
    cat = {}
    for r in rows:
        # klíč včetně offsetu: token může mít dva běhy téže skupiny
        # (např. psheessheeor f96v.1, 2x ee)
        key = (r["prepis"], r["vrstva"], r["folio"], r["radek"],
               r["pozice_segmentu"], r["tvar_EVA"], r["skupina_EVA"],
               r["offset_znaku_0"])
        assert key not in cat, f"duplicitní klíč v katalogu: {key}"
        cat[key] = r
    mine = {}
    for name, d in data.items():
        for occ in d["occurrences"]:
            if occ["delka"] < 2:
                continue
            # znakový offset běhu = len(L)
            key = (occ["prepis"], occ["vrstva"], occ["strana"], occ["radek"],
                   str(occ["slot"]), occ["tvar"], occ["jednotka"] * occ["delka"],
                   str(len(occ["L"])))
            assert key not in mine, f"duplicitní klíč v mém přepočtu: {key}"
            mine[key] = occ
    mism = []
    if set(cat) != set(mine):
        only_cat = set(cat) - set(mine)
        only_mine = set(mine) - set(cat)
        mism.append(f"klíče jen v katalogu: {len(only_cat)}; jen v mém přepočtu: {len(only_mine)}")
        for k in sorted(only_cat)[:5]:
            mism.append(f"  jen katalog: {k}")
        for k in sorted(only_mine)[:5]:
            mism.append(f"  jen přepočet: {k}")
    else:
        for key, r in cat.items():
            o = mine[key]
            diffs = []
            if int(r["pocet_opakovani"]) != o["delka"]:
                diffs.append("delka")
            if r["L"] != o["L"] or r["R"] != o["R"]:
                diffs.append("L/R")
            if r["predchozi_jisty"] != o["predchozi_jisty"]:
                diffs.append("predchozi_jisty")
            if r["nasledujici_jisty"] != o["nasledujici_jisty"]:
                diffs.append("nasledujici_jisty")
            if diffs:
                mism.append(f"{key}: {diffs}")
    return {"katalog_radku": len(rows), "muj_prepocet_behu_ge2": len(mine),
            "neshody": mism}


def crosscheck_frames(data):
    """Porovná mé počty n1..n4 na rámec (text=P, rozsah=all) s frames.tsv."""
    rows = load_tsv(DASA / "jednoduche-varianty-v2-frames.tsv")
    # mé počty: (prepis, segmentace, jednotka, L, R) -> {n: počet výskytů}
    mine = defaultdict(Counter)
    for name, d in data.items():
        for occ in d["occurrences"]:
            mine[(name, occ["vrstva"], occ["jednotka"], occ["L"], occ["R"])][occ["delka"]] += 1
    mism = []
    checked = 0
    frames_rows = [r for r in rows if r["text"] == "P" and r["rozsah"] == "all"
                   and r["jednotka"] in ("i", "e")]
    for r in frames_rows:
        key = (r["prepis"], r["segmentace"], r["jednotka"], r["L"], r["R"])
        checked += 1
        for n in (1, 2, 3, 4):
            got = mine[key][n]
            exp = r[f"n{n}"]
            if exp == "NA":
                # NA znamená: tvar není v daném členění přípustný; můj přepočet
                # by pak měl dát 0, protože takový běh nemůže vzniknout.
                if got != 0:
                    mism.append(f"{key} n{n}: frames=NA, přepočet={got}")
            elif got != int(exp):
                mism.append(f"{key} n{n}: frames={exp}, přepočet={got}")
    # rámce, které mám já, ale frames.tsv ne (nemají kotvu >= 2)
    in_frames = {(r["prepis"], r["segmentace"], r["jednotka"], r["L"], r["R"])
                 for r in frames_rows}
    extra = {k: dict(v) for k, v in mine.items() if k not in in_frames}
    extra_only1 = {k: v for k, v in extra.items()
                   if v.get(2, 0) == 0 and v.get(3, 0) == 0 and v.get(4, 0) == 0}
    return {"kontrolovanych_radku_frames": checked, "neshody": mism,
            "ramce_mimo_frames_celkem": len(extra),
            "ramce_pouze_s_delkou_1": len(extra_only1),
            "vyskytu_delky_1_v_ramcich_pouze_s_1": sum(v.get(1, 0) for v in extra_only1.values())}


def frame_counts(data):
    """Počty na rámec (L,R) z mého přepočtu: (prepis, segmentace, jednotka)
    -> {(L,R): {1:n, 2:n, 3:n, 4:n}}."""
    out = defaultdict(lambda: defaultdict(Counter))
    for name, d in data.items():
        for occ in d["occurrences"]:
            out[(name, occ["vrstva"], occ["jednotka"])][(occ["L"], occ["R"])][occ["delka"]] += 1
    return out


def inventory(fc):
    """Inventář rámců pro i/e, segmentace B (primární) a A (kontrola)."""
    res = {}
    for seg in ("B", "A"):
        for unit in ("i", "e"):
            per = {}
            for pre in ("ZL3b", "IT2a"):
                frames = fc[(pre, seg, unit)]
                full = {k: dict(v) for k, v in frames.items()
                        if v.get(1, 0) > 0 and v.get(2, 0) > 0 and v.get(3, 0) > 0}
                per[pre] = {
                    "ramcu_celkem": len(frames),
                    "s_123": len(full),
                    "sum_n1": sum(v.get(1, 0) for v in frames.values()),
                    "sum_n2": sum(v.get(2, 0) for v in frames.values()),
                    "sum_n3": sum(v.get(3, 0) for v in frames.values()),
                    "sum_n4": sum(v.get(4, 0) for v in frames.values()),
                    "full_frames": {f"{k[0]}|{k[1]}": [v.get(1, 0), v.get(2, 0), v.get(3, 0), v.get(4, 0)]
                                    for k, v in sorted(full.items())},
                }
            z = set(per["ZL3b"]["full_frames"])
            it = set(per["IT2a"]["full_frames"])
            common = sorted(z & it)
            res[f"{seg}_{unit}"] = {
                "ZL3b": per["ZL3b"], "IT2a": per["IT2a"],
                "spolecne_full": len(common),
                "spolecne_full_seznam": [
                    {"L": k.split("|")[0], "R": k.split("|")[1],
                     "ZL3b_n1234": per["ZL3b"]["full_frames"][k],
                     "IT2a_n1234": per["IT2a"]["full_frames"][k]} for k in common],
                # shoda přepisů na společných plných rámcích
                "shoda_n1_n2_n3": sum(
                    1 for k in common
                    if per["ZL3b"]["full_frames"][k][:3] == per["IT2a"]["full_frames"][k][:3]),
                "rozdil_n3_celkem": sum(
                    abs(per["ZL3b"]["full_frames"][k][2] - per["IT2a"]["full_frames"][k][2])
                    for k in common),
            }
    return res


def folio_presence(data, fc, common_frames):
    """Počet nezávislých fyzických folií (čísel folií; navíc stran r/v),
    na nichž se vyskytuje každá délka; a rozložení rámců podle variant."""
    res = {}
    for seg in ("B", "A"):
        for unit in ("i", "e"):
            per = {}
            for pre in ("ZL3b", "IT2a"):
                occs = [o for o in data[pre]["occurrences"]
                        if o["vrstva"] == seg and o["jednotka"] == unit]
                fol_by_len = {}
                pg_by_len = {}
                for n in (1, 2, 3, 4):
                    fol_by_len[n] = sorted({o["folio"] for o in occs if o["delka"] == n})
                    pg_by_len[n] = sorted({o["strana"] for o in occs if o["delka"] == n})
                # jen v 19 společných plných rámcích
                cf = {(c["L"], c["R"]) for c in common_frames[f"{seg}_{unit}"]["spolecne_full_seznam"]}
                occs_cf = [o for o in occs if (o["L"], o["R"]) in cf]
                fol_cf = {n: sorted({o["folio"] for o in occs_cf if o["delka"] == n})
                          for n in (1, 2, 3)}
                # kolik folií hostí všechny tři délky (v plných rámcích)
                fol_all3 = sorted(set(fol_cf[1]) & set(fol_cf[2]) & set(fol_cf[3]))
                # rámce podle variant (všechny rámce s kotvou v tomto přepisu)
                frames = fc[(pre, seg, unit)]
                cats = Counter()
                for v in frames.values():
                    have = tuple(n for n in (1, 2, 3) if v.get(n, 0) > 0)
                    cats[have] += 1
                # společné rámce (v obou přepisech) podle variant
                zf = set(fc[("ZL3b", seg, unit)])
                itf = set(fc[("IT2a", seg, unit)])
                common_all = zf & itf
                cats_common = Counter()
                for k in common_all:
                    have = tuple(n for n in (1, 2, 3)
                                 if fc[("ZL3b", seg, unit)][k].get(n, 0) > 0
                                 and fc[("IT2a", seg, unit)][k].get(n, 0) > 0)
                    cats_common[have] += 1
                per[pre] = {
                    "folia_podle_delky_vsechny_ramce": {str(n): fol_by_len[n] for n in (1, 2, 3, 4)},
                    "pocet_folii_podle_delky": {str(n): len(fol_by_len[n]) for n in (1, 2, 3, 4)},
                    "pocet_stran_podle_delky": {str(n): len(pg_by_len[n]) for n in (1, 2, 3, 4)},
                    "folia_podle_delky_plne_ramce": {str(n): fol_cf[n] for n in (1, 2, 3)},
                    "folia_se_vsemi_tremi_delkami_v_plnych_ramcich": fol_all3,
                    "ramce_podle_variant_v_prepisu": {",".join(map(str, k)): v
                                                      for k, v in sorted(cats.items())},
                    "spolecne_ramce_podle_variant": {",".join(map(str, k)): v
                                                     for k, v in sorted(cats_common.items())},
                    "spolecnych_ramcu_celkem": len(common_all),
                }
            res[f"{seg}_{unit}"] = per
    return res


def neighbour_coverage(data, common_frames):
    """Pokrytí jistým kontextem: u každého výskytu jistý soused vlevo/vpravo.
    Zvlášť pro všechny výskyty a zvlášť pro 19 společných plných rámců."""
    res = {}
    for seg in ("B", "A"):
        for unit in ("i", "e"):
            per = {}
            for pre in ("ZL3b", "IT2a"):
                occs = [o for o in data[pre]["occurrences"]
                        if o["vrstva"] == seg and o["jednotka"] == unit]
                cf = {(c["L"], c["R"]) for c in common_frames[f"{seg}_{unit}"]["spolecne_full_seznam"]}
                occs_cf = [o for o in occs if (o["L"], o["R"]) in cf]
                for label, subset in (("vsechny_vyskyty", occs), ("plne_ramce", occs_cf)):
                    tab = {}
                    reasons = Counter()
                    for n in (1, 2, 3, 4):
                        sub = [o for o in subset if o["delka"] == n]
                        both = sum(1 for o in sub if o["predchozi_jisty"] and o["nasledujici_jisty"])
                        left = sum(1 for o in sub if o["predchozi_jisty"] and not o["nasledujici_jisty"])
                        right = sum(1 for o in sub if not o["predchozi_jisty"] and o["nasledujici_jisty"])
                        none = sum(1 for o in sub if not o["predchozi_jisty"] and not o["nasledujici_jisty"])
                        tab[str(n)] = {"celkem": len(sub), "oba_jisti": both,
                                       "jen_levy": left, "jen_pravy": right, "zadny": none}
                        for o in sub:
                            if not o["predchozi_jisty"]:
                                reasons[f"bez_L:{o['prev_kind']}"] += 1
                            if not o["nasledujici_jisty"]:
                                reasons[f"bez_R:{o['next_kind']}"] += 1
                    per.setdefault(label, {})[pre] = {"tabulka": tab, "duvody_chybejiciho_souseda": dict(reasons)}
            res[f"{seg}_{unit}"] = per
    return res


def transcription_agreement(fc):
    """Shoda ZL3b vs IT2a na rámcích: v kolika rámcích se počty shodují."""
    res = {}
    for seg in ("B", "A"):
        for unit in ("i", "e"):
            zf = fc[("ZL3b", seg, unit)]
            itf = fc[("IT2a", seg, unit)]
            common = set(zf) & set(itf)
            agree = {n: 0 for n in (1, 2, 3, 4)}
            diffs = {n: [] for n in (1, 2, 3, 4)}
            all3 = 0
            for k in common:
                ok = True
                for n in (1, 2, 3, 4):
                    a, b = zf[k].get(n, 0), itf[k].get(n, 0)
                    if a == b:
                        agree[n] += 1
                    else:
                        ok = False
                        diffs[n].append({"L": k[0], "R": k[1], "ZL3b": a, "IT2a": b,
                                         "rozdil": b - a})
                if all(zf[k].get(n, 0) == itf[k].get(n, 0) for n in (1, 2, 3)):
                    all3 += 1
            res[f"{seg}_{unit}"] = {
                "spolecnych_ramcu": len(common),
                "shoda_po_delkach": agree,
                "shoda_vsech_tri_delek": all3,
                "nejvetsi_rozdily_n3": sorted(diffs[3], key=lambda d: -abs(d["rozdil"]))[:10],
                "pocet_ramcu_s_rozdilem_n3": len(diffs[3]),
                "soucet_abs_rozdilu": {str(n): sum(abs(d["rozdil"]) for d in diffs[n])
                                       for n in (1, 2, 3, 4)},
            }
    return res


def selection_risk(fc, inv):
    """Riziko výběru: kolik rámců vypadne při prahu n>=k; jak se změní pokrytí."""
    res = {}
    for seg in ("B",):
        for unit in ("i", "e"):
            common = inv[f"{seg}_{unit}"]["spolecne_full_seznam"]
            # počty n3 v 19 plných rámcích (menší z obou přepisů)
            n3min = sorted(min(c["ZL3b_n1234"][2], c["IT2a_n1234"][2]) for c in common)
            n3max = sorted(max(c["ZL3b_n1234"][2], c["IT2a_n1234"][2]) for c in common)
            out = {"rozdeleni_n3_min_z_prepisu": Counter(n3min),
                   "rozdeleni_n3_max_z_prepisu": Counter(n3max)}
            for thr in (2, 3, 5):
                surv = [c for c in common
                        if min(c["ZL3b_n1234"][2], c["IT2a_n1234"][2]) >= thr]
                surv_all = [c for c in common
                            if min(min(c["ZL3b_n1234"][:3]), min(c["IT2a_n1234"][:3])) >= thr]
                out[f"prah_n3_ge_{thr}"] = {
                    "ramcu_zustava": len(surv),
                    "soucet_n3_ZL3b": sum(c["ZL3b_n1234"][2] for c in surv),
                    "soucet_n3_IT2a": sum(c["IT2a_n1234"][2] for c in surv)}
                out[f"prah_vsechny_delky_ge_{thr}"] = {
                    "ramcu_zustava": len(surv_all),
                    "soucet_n3_ZL3b": sum(c["ZL3b_n1234"][2] for c in surv_all),
                    "soucet_n3_IT2a": sum(c["IT2a_n1234"][2] for c in surv_all)}
            # kolik rámců s kotvou >= 2 má n1 = 0 (chybí jednoduchá forma) atd.
            for pre in ("ZL3b", "IT2a"):
                frames = fc[(pre, seg, unit)]
                out[f"{pre}_ramce_s_kotvou_bez_n1"] = sum(
                    1 for v in frames.values() if v.get(1, 0) == 0)
                out[f"{pre}_ramce_s_kotvou_bez_n3"] = sum(
                    1 for v in frames.values() if v.get(3, 0) == 0)
            res[f"{seg}_{unit}"] = out
    return res


def section_breakdown():
    """Rozpad 19 plných rámců po oddílech z frames.tsv (řádky section:*)."""
    rows = load_tsv(DASA / "jednoduche-varianty-v2-frames.tsv")
    out = {}
    for seg in ("B",):
        for unit in ("i", "e"):
            full_all = {}
            for r in rows:
                if r["text"] != "P" or r["segmentace"] != seg or r["jednotka"] != unit:
                    continue
                if r["rozsah"] == "all" and r["prepis"] in ("ZL3b", "IT2a"):
                    if int(r["n1"]) > 0 and int(r["n2"]) > 0 and int(r["n3"]) > 0:
                        full_all.setdefault((r["L"], r["R"]), {})[r["prepis"]] = r
            tab = {}
            for (L, R), rr in sorted(full_all.items()):
                entry = {"L": L, "R": R}
                for sec in ("H", "B", "S58", "R"):
                    srow = [x for x in rows if x["text"] == "P" and x["segmentace"] == seg
                            and x["jednotka"] == unit and x["rozsah"] == f"section:{sec}"
                            and x["L"] == L and x["R"] == R]
                    entry["oddil_" + sec] = {x["prepis"]: [int(x["n1"]), int(x["n2"]), int(x["n3"])]
                                             for x in srow}
                tab[f"{L}|{R}"] = entry
            out[f"{seg}_{unit}"] = tab
    return out


# ---------------------------------------------------------------- simulace
def _expit(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))


def _nll_ordinal(params, cnt):
    """cnt: pole 2x3, cnt[x, y], y=0,1,2 pro délky 1,2,3. Kumulativní logit
    se společným sklonem: P(Y<=k) = expit(a_k - b*x)."""
    a0, d, b = params
    a1 = a0 + math.exp(d)
    ll = 0.0
    for x in (0, 1):
        p0 = _expit(a0 - b * x)
        p1 = _expit(a1 - b * x)
        probs = np.array([p0, p1 - p0, 1.0 - p1])
        probs = np.clip(probs, 1e-12, 1.0)
        ll += float(np.sum(cnt[x] * np.log(probs)))
    return -ll


def _nll_nominal(params, cnt):
    """Multinomiální logit, referenční kategorie y=2 (délka 3)."""
    a0, b0, a1, b1 = params
    ll = 0.0
    for x in (0, 1):
        z0 = a0 + b0 * x
        z1 = a1 + b1 * x
        m = max(z0, z1, 0.0)
        e0, e1, e2 = math.exp(z0 - m), math.exp(z1 - m), math.exp(-m)
        s = e0 + e1 + e2
        probs = np.array([e0 / s, e1 / s, e2 / s])
        probs = np.clip(probs, 1e-12, 1.0)
        ll += float(np.sum(cnt[x] * np.log(probs)))
    return -ll


def _fit(model, cnt):
    # Úlohy jsou konvexní (multinomiální logit; kumulativní logit s uspořádanými
    # prahy) — stačí jeden start z nul.
    if model == "ordinal":
        r = minimize(_nll_ordinal, [0.0, 0.0, 0.0], args=(cnt,), method="L-BFGS-B",
                     bounds=[(-8, 8), (-6, 3), (-6, 6)])
        return r.fun, r.x
    r = minimize(_nll_nominal, [0.0, 0.0, 0.0, 0.0], args=(cnt,), method="L-BFGS-B",
                 bounds=[(-8, 8)] * 4)
    return r.fun, r.x


def _counts(x, y):
    """Agregace do tabulky 2x3: cnt[x, y]."""
    return np.bincount(x * 3 + y, minlength=6).reshape(2, 3).astype(float)


def _probs_ordinal(params, x):
    a0, d, b = params
    a1 = a0 + math.exp(d)
    p0 = _expit(a0 - b * x)
    p1 = _expit(a1 - b * x)
    return np.clip(np.array([p0, p1 - p0, 1.0 - p1]), 1e-12, 1.0)


def _probs_nominal(params, x):
    a0, b0, a1, b1 = params
    z0, z1 = a0 + b0 * x, a1 + b1 * x
    m = max(z0, z1, 0.0)
    e0, e1, e2 = math.exp(z0 - m), math.exp(z1 - m), math.exp(-m)
    s = e0 + e1 + e2
    return np.clip(np.array([e0 / s, e1 / s, e2 / s]), 1e-12, 1.0)


def _make_folds(folio_totals, k=5):
    """Rozdělení folií do k bloků, vyvážené podle počtu výskytů."""
    order = sorted(folio_totals, key=lambda f: -folio_totals[f])
    folds = [[] for _ in range(k)]
    sums = [0] * k
    for f in order:
        j = int(np.argmin(sums))
        folds[j].append(f)
        sums[j] += folio_totals[f]
    return folds


def simulate(design, scenarios, reps, seed, scale=1, label=""):
    """design: seznam (delka 1..3, folio) pro výskyty v plných rámcích.
    Simuluje jeden binární kontextový rys X s P(X=1|delka) podle scénáře,
    fituje ordinální vs neordinální model (jeden rys, sdruženě přes rámce
    = nejlepší možný případ: bez rámcových efektů, bez shlukování) a srovná
    blokovou predikční log-loss (bloky = folia) a AIC."""
    rng = np.random.default_rng(seed)
    # škálování: replikace výskytů scale-krát s novými ID folií
    rows = []
    for rep in range(scale):
        for (ln, fol) in design:
            rows.append((ln, fol * 100 + rep))
    folio_totals = Counter(f for _, f in rows)
    folds = _make_folds(folio_totals, 5)
    fold_of = {f: i for i, fl in enumerate(folds) for f in fl}
    y = np.array([ln - 1 for ln, _ in rows])
    fld = np.array([fold_of[f] for _, f in rows])
    N = len(rows)
    out = {}
    for sname, probs in scenarios.items():
        p = np.array(probs)
        d_cv, d_aic = [], []
        win_cv, win_cv_005, win_cv_01, win_aic = 0, 0, 0, 0
        for _ in range(reps):
            x = (rng.random(N) < p[y]).astype(int)
            # in-sample AIC
            cnt_all = _counts(x, y)
            nll_o, par_o = _fit("ordinal", cnt_all)
            nll_n, par_n = _fit("nominal", cnt_all)
            aic_o = 2 * 3 + 2 * nll_o
            aic_n = 2 * 4 + 2 * nll_n
            d_aic.append((aic_o - aic_n) / N)
            win_aic += int(aic_o < aic_n)
            # 5-fold bloková CV log-loss (vektorizovaně přes tabulky 2x3)
            ll_o = ll_n = 0.0
            for k in range(5):
                tr = fld != k
                te = fld == k
                cnt_tr = _counts(x[tr], y[tr])
                _, po = _fit("ordinal", cnt_tr)
                _, pn = _fit("nominal", cnt_tr)
                cnt_te = _counts(x[te], y[te])
                for xi in (0, 1):
                    lo = np.log(_probs_ordinal(po, xi))
                    ln = np.log(_probs_nominal(pn, xi))
                    ll_o += float(np.sum(cnt_te[xi] * lo))
                    ll_n += float(np.sum(cnt_te[xi] * ln))
            d = (-ll_o - (-ll_n)) / N  # <0: ordinální lepší
            d_cv.append(d)
            win_cv += int(d < 0)
            win_cv_005 += int(d < -0.005)
            win_cv_01 += int(d < -0.01)
        out[sname] = {
            "N": N, "reps": reps,
            "stredni_rozdil_CV_logloss_na_vyskyt": float(np.mean(d_cv)),
            "podil_ordinal_lepsi_CV": win_cv / reps,
            "podil_ordinal_lepsi_o_0.005": win_cv_005 / reps,
            "podil_ordinal_lepsi_o_0.01": win_cv_01 / reps,
            "stredni_rozdil_AIC_na_vyskyt": float(np.mean(d_aic)),
            "podil_ordinal_lepsi_AIC": win_aic / reps,
        }
    return out


def main():
    result = {"poznamka": "POPISNÝ AUDIT PROVEDITELNOSTI — žádný inferenční výpočet o ordinalitě."}
    # 1. SHA-256 vstupů
    sha = {}
    for rel, exp in EXPECTED_SHA256.items():
        got = sha256_file(ROOT / rel)
        sha[rel] = {"sha256": got, "ocekavano": exp, "shoda": got == exp}
        assert got == exp, f"SHA nesouhlasí: {rel}"
    result["sha256_vstupu"] = sha
    log("SHA-256 všech 13 vstupních souborů souhlasí s očekávanými hodnotami.")

    # 2. Přepočet z přepisů (jen 19 folií)
    data = parse_transcripts()
    dict_check = {}
    for (layer, pre), (n, ty, h, ln, rj) in EXPECTED_DICT.items():
        d = data[pre]
        dict_check[pre] = {
            "tokeny": d["n_tokens"], "typy": d["n_types"], "radky": d["lines"],
            "vyrazene_segmenty": d["rejected"], "sha256_slovniku": d["dict_sha256"],
            "ocekavano": [n, ty, h, ln, rj],
            "shoda": (d["n_tokens"], d["n_types"], d["dict_sha256"], d["lines"], d["rejected"])
                      == (n, ty, h, ln, rj),
        }
        assert dict_check[pre]["shoda"], f"slovník {pre} nesouhlasí"
    result["slovniky_prozy_19_folii"] = dict_check
    log("Slovníky prózy 19 folií reprodukovány přesně včetně SHA-256 kanonického JSON.")

    # 3. Křížové kontroly
    cc = crosscheck_catalog(data)
    result["križova_kontrola_katalog_v1"] = cc
    assert not cc["neshody"], f"neshody s katalogem v1: {cc['neshody'][:3]}"
    log(f"Katalog v1: můj přepočet {cc['muj_prepocet_behu_ge2']} běhů >= 2 souhlasí "
        f"s {cc['katalog_radku']} řádky TSV beze zbytku (včetně jistých sousedů).")
    cf = crosscheck_frames(data)
    result["križova_kontrola_frames"] = cf
    assert not cf["neshody"], f"neshody s frames.tsv: {cf['neshody'][:3]}"
    log(f"frames.tsv: {cf['kontrolovanych_radku_frames']} řádků P/all pro i/e souhlasí "
        f"s mým přepočtem n1..n4 beze zbytku.")
    log(f"Poznámka: {cf['ramce_pouze_s_delkou_1']} rámců má pouze délku 1 "
        f"({cf['vyskytu_delky_1_v_ramcich_pouze_s_1']} výskytů) — ve frames.tsv nejsou, "
        f"protože sonda je podmíněna existencí kotvy >= 2.")

    # 4. Auditní tabulky
    fc = frame_counts(data)
    inv = inventory(fc)
    result["inventar_ramcu"] = inv
    fol = folio_presence(data, fc, inv)
    result["pritomnost_na_foliich"] = fol
    nei = neighbour_coverage(data, inv)
    result["pokryti_jistym_kontextem"] = nei
    agr = transcription_agreement(fc)
    result["shoda_prepisu"] = agr
    sel = selection_risk(fc, inv)
    result["riziko_vyberu"] = sel
    sec = section_breakdown()
    result["rozpad_plnych_ramcu_po_oddilech"] = sec

    # 5. Simulace citlivosti
    scenarios = {
        "H-O silny (0.35/0.50/0.65)": (0.35, 0.50, 0.65),
        "H-O stredni (0.40/0.50/0.60)": (0.40, 0.50, 0.60),
        "H-O slaby (0.45/0.50/0.55)": (0.45, 0.50, 0.55),
        "H-C neordinalni (0.35/0.65/0.50)": (0.35, 0.65, 0.50),
        "H-0 nulovy (0.50/0.50/0.50)": (0.50, 0.50, 0.50),
    }
    sim = {}
    for pre in ("ZL3b", "IT2a"):
        for unit in ("i", "e"):
            cf_list = {(c["L"], c["R"]) for c in inv[f"B_{unit}"]["spolecne_full_seznam"]}
            design = [(o["delka"], o["folio"]) for o in data[pre]["occurrences"]
                      if o["vrstva"] == "B" and o["jednotka"] == unit
                      and (o["L"], o["R"]) in cf_list]
            n1 = sum(1 for ln, _ in design if ln == 1)
            n2 = sum(1 for ln, _ in design if ln == 2)
            n3 = sum(1 for ln, _ in design if ln == 3)
            # analytická mez: SE rozdílu P(X|3) - P(X|1) při p=0.5
            se = math.sqrt(0.25 / max(n3, 1) + 0.25 / max(n1, 1))
            sim[f"{pre}_{unit}_19_folii"] = {
                "design_N": {"n1": n1, "n2": n2, "n3": n3},
                "SE_rozdilu_P_X3_minus_P_X1_pri_p0.5": round(se, 4),
                "vysledky": simulate(design, scenarios, reps=300,
                                     seed=20261230, scale=1),
            }
            log(f"Simulace {pre}/{unit}: N=({n1},{n2},{n3}), hotovo.")
    # hypotetický přepočet na ~4x dat (76 pseudo-folií) — jen ZL3b, jako kontrast
    for unit in ("i", "e"):
        cf_list = {(c["L"], c["R"]) for c in inv[f"B_{unit}"]["spolecne_full_seznam"]}
        design = [(o["delka"], o["folio"]) for o in data["ZL3b"]["occurrences"]
                  if o["vrstva"] == "B" and o["jednotka"] == unit
                  and (o["L"], o["R"]) in cf_list]
        sim[f"ZL3b_{unit}_hypoteticky_4x"] = {
            "design_N": {"n1": 4 * sum(1 for ln, _ in design if ln == 1),
                         "n2": 4 * sum(1 for ln, _ in design if ln == 2),
                         "n3": 4 * sum(1 for ln, _ in design if ln == 3)},
            "poznamka": "HYPOTETICKÝ přepočet: stejná hustota výskytů, 76 nezávislých "
                        "pseudo-folií. Není to výsledek na datech; jen kontrast, "
                        "kolik by pomohlo 4x dat.",
            "vysledky": simulate(design, scenarios, reps=200, seed=20261231, scale=4),
        }
        log(f"Simulace ZL3b/{unit} 4x: hotovo.")
    result["simulace_citlivosti"] = sim

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"JSON zapsán: {OUT_JSON}")
    print("\n".join(LOG))


if __name__ == "__main__":
    main()
