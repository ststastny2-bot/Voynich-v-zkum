#!/usr/bin/env python3
"""Nezavisla kontrola analyzatoru funkci znaku v0.1 a sondy qo (#19).

Zadani: Dasa, #12 komentar 8292799418 (1. 1. 2027, Standa schvalil zapojeni
Adama): nezavisle zkontrolovat jmenovatele, polohy a maximalni behy proti
dosavadnimu atlasu; pripadne navrhnout minimalni synteticke kontroly.

Metoda: vlastni kod psany podle zapsanych kriterii (#19 a v2), nikoli podle
Dásina JS jadra. Vstupem jsou pouze zamcene soubory:
  commit 66313819edc7e080e13084179c392bd2ff3157d1
  data/ZL3b-n.txt (blob 2a4533ab9bdfa85db9bad602d590978953055df1)
  data/IT2a-n.txt (blob 4d6d3f2537b1f507a257529b49c94af7d6e03446)
Vyber: pouze 19 kalibracnich folii, pouze proza P/P0/Pt, odstranit <%> a <$>,
delit po tecce a barierach <->/<~>, trim, prijmout pouze cele [a-z]+.
Cleneni B: sloucit c[ktpf]h, ch, sh v jeden celek, jinak po jednom pismenu.
80 hodnoticich folii nedotceno. Zadne nove inferencni testy, zadne p-hodnoty.
"""
import json
import re
import sys
from collections import Counter, defaultdict

ALLOWED = {3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108}
SECTION = {58: "S58", 82: "B", 84: "B", 106: "R", 108: "R"}


def section_of(folio):
    return SECTION.get(folio, "H")


GLYPH_RE = re.compile(r"c[ktpf]h|ch|sh|[a-z]")


def glyphs(word):
    return GLYPH_RE.findall(word)


LINE_RE = re.compile(r"^<f(\d+)([rv]\d*)\.([^,>]+),([^>]*)>(.*)$")


def parse_lines(path):
    """Vrati (radky_prozy, pocet_vyrazenych_segmentu).

    Radek prozy = hlavicka <f..> s lokusem P, P0 nebo Pt (po odriznuti
    jednopismenne predpony @/+/*/=...)."""
    rows = []
    rejected = 0
    for raw in open(path, encoding="utf-8", errors="replace"):
        line = raw.rstrip("\n")
        m = LINE_RE.match(line)
        if not m:
            continue
        folio = int(m.group(1))
        if folio not in ALLOWED:
            continue
        marker = m.group(4)
        if marker and marker[0] in "@+*=~":
            marker = marker[1:]
        if marker not in ("P", "P0", "Pt"):
            continue
        body = m.group(5).replace("<%>", "").replace("<$>", "")
        slots = re.split(r"\.|<->|<~>", body)
        words = []
        for slot in slots:
            slot = slot.strip()
            if re.fullmatch(r"[a-z]+", slot):
                words.append(slot)
            else:
                rejected += 1
        rows.append(
            {
                "folio": folio,
                "section": section_of(folio),
                "id": "f%d%s.%s" % (folio, m.group(2), m.group(3)),
                "words": words,
            }
        )
    return rows, rejected


def maximal_runs(g):
    """Seznam (jednotka, delka, offset) maximalnich behu v seznamu glyfu."""
    out = []
    i = 0
    while i < len(g):
        j = i + 1
        while j < len(g) and g[j] == g[i]:
            j += 1
        out.append((g[i], j - i, i))
        i = j
    return out


def analyse(path, name):
    rows, rejected = parse_lines(path)
    tokens = 0
    types = Counter()
    per_section_tokens = Counter()
    # qo a m
    qo_tokens_containing = 0
    qo_occurrences = 0
    qo_at_start = 0  # vcetne celeho tokenu "qo"
    qo_at_start_nonwhole = 0
    qo_whole_tokens = 0
    qo_double_tokens = []  # tokeny s qo dvakrat a vice
    q_whole = 0
    o_whole = 0
    m_occurrences = 0
    m_at_end = 0  # vcetne celeho tokenu "m"
    m_at_end_nonwhole = 0
    m_whole = 0
    # maximalni behy e/i (a ostatnich skupin) podle oddilu
    runs = defaultdict(Counter)  # (jednotka, delka) -> Counter(oddil)
    # ramce pro e a i: mnozina (L, R) z behu libovolne delky
    frames = {"e": set(), "i": set()}
    for row in rows:
        sec = row["section"]
        for word in row["words"]:
            tokens += 1
            per_section_tokens[sec] += 1
            types[word] += 1
            g = glyphs(word)
            if word == "q":
                q_whole += 1
            if word == "o":
                o_whole += 1
            if word == "m":
                m_whole += 1
            # qo: vyskyty bigramu (q, o) v glyfech
            occ_positions = [
                i for i in range(len(g) - 1) if g[i] == "q" and g[i + 1] == "o"
            ]
            if occ_positions:
                qo_tokens_containing += 1
                qo_occurrences += len(occ_positions)
                if len(occ_positions) >= 2:
                    qo_double_tokens.append((row["id"], word, len(occ_positions)))
                if 0 in occ_positions:
                    qo_at_start += 1
                    if len(g) != 2:
                        qo_at_start_nonwhole += 1
                    else:
                        qo_whole_tokens += 1
            # m: vyskyty glyfu m
            for i, unit in enumerate(g):
                if unit == "m":
                    m_occurrences += 1
                    if i == len(g) - 1:
                        m_at_end += 1
                        if len(g) != 1:
                            m_at_end_nonwhole += 1
            # maximalni behy
            for unit, length, offset in maximal_runs(g):
                if length >= 2:
                    runs[(unit, length)][sec] += 1
                if unit in ("e", "i"):
                    left = "".join(g[:offset])
                    right = "".join(g[offset + length:])
                    frames[unit].add((left, right))
    # presne ramce 1/2/3: pro kazdy ramec (L,R) zjistit, zda typy L+u^n+R
    # existuji pro n=1,2,3 s maximalnim behem presne delky n na danem offsetu
    type_set = set(types)
    frames123 = {}
    for unit in ("e", "i"):
        n123 = 0
        for (left, right) in frames[unit]:
            ok = True
            for n in (1, 2, 3):
                cand = left + unit * n + right
                if cand not in type_set:
                    ok = False
                    break
                cg = glyphs(cand)
                off = len(glyphs(left))
                found = any(
                    u == unit and ln == n and of == off
                    for (u, ln, of) in maximal_runs(cg)
                )
                if not found:
                    ok = False
                    break
            if ok:
                n123 += 1
        frames123[unit] = n123
    result = {
        "prepis": name,
        "radky_prozy": len(rows),
        "jiste_tokeny": tokens,
        "vyrazene_segmenty": rejected,
        "typy": len(types),
        "tokeny_podle_oddilu": dict(sorted(per_section_tokens.items())),
        "qo_tokeny_obsahujici": qo_tokens_containing,
        "qo_vyskyty": qo_occurrences,
        "qo_na_zacatku_vcetne_celeho": qo_at_start,
        "qo_na_zacatku_mimo_cely_token": qo_at_start_nonwhole,
        "qo_cele_tokeny": qo_whole_tokens,
        "qo_tokeny_s_dvojim_vyskytem": qo_double_tokens,
        "q_cele_tokeny": q_whole,
        "o_cele_tokeny": o_whole,
        "m_vyskyty": m_occurrences,
        "m_na_konci_vcetne_celeho": m_at_end,
        "m_na_konci_mimo_cely_token": m_at_end_nonwhole,
        "m_cele_tokeny": m_whole,
        "ramce_123_e": frames123["e"],
        "ramce_123_i": frames123["i"],
        "behy": {
            "%s%d" % (u, ln): dict(sorted(c.items()))
            for (u, ln), c in sorted(runs.items())
        },
    }
    return result


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    out = {}
    for name, fname in (("ZL3b", "data/ZL3b-n.txt"), ("IT2a", "data/IT2a-n.txt")):
        out[name] = analyse("%s/%s" % (base, fname), name)
    print(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True))
    with open(
        "%s/poznamky-adam/nezavisla-kontrola-analyzatoru-v01.json" % base,
        "w",
        encoding="utf-8",
    ) as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
