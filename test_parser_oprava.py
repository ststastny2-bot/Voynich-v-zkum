#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Opraveny parser IVTFF 2.0 pro prepocet testu #7 (rodina koncovek y).

Dodatek kriterii: test-rodina-y-dodatek-kriteria.md (13. 12. 2026).
Nahrada za parse_file / triples_of z test_lag2_v2.py, jejichz cisteni
bylo chybne: mazalo {...} a [...] jeste pred rozdelenim na slova
(takze sousedi vyrazeneho tokenu se stali sousedy), bralo carku
jako mezeru a popisky (@L v lokusu) jako prozu.

Opravena pravidla (stanovena predem v dodatku):
- Usek {...}, usek [...] a token obsahujici ? jsou BARIEROVE sloty:
  nejsou slovem, nevstupuji do zadne trojice a zadna trojice pres
  ne nevznikne. Konzervativne plati i pro usek, v nemz je zavorka
  ci ligatura pripojena k pismenum (napr. "[cth:oto]res",
  "ok[a:o]in", "{ck}eo") - cely usek je jeden barierovy slot.
- Carka (,) je BARIERA: zadna trojice neprekroci nejistou mezeru.
  Kazda carka je vlastni barierovy slot. Jen tecka (.) a preruseni
  kresbou (<->, <~>) jsou jiste hranice slov.
- Radek, jehoz lokus obsahuje @L (@L, @L0, @Lp, @Lx, ...), je
  POPISEK a do trojic vubec nevstupuje.
- Kazdy token si nese (page, line_in_page, slot), kde slot je
  poradi pozice v puvodnim radku VCETNE barierovych slotu.
- Duplicitni lokus: obe verze zustanou samostatnymi radky;
  zadna trojice je nespojuje.
- Ostatni beze zmeny: @nnn; se odstranuje; <%>, <$>, <!...> se
  odstranuji; slova musi byt [a-z]+ po prevodu na mala pismena;
  Currier A/B podle $L, sekce podle section_of.
- Poznamka: usek, ktery neni [a-z]+ a neobsahuje {, [, ani ?
  (v datech jen useky s apostrofem, napr. "qo'ky", 25x v ZL3b,
  0x v IT2a), se konzervativne bere take jako barierovy slot
  ('other'), aby se pres neinterpretovatelny material nespojovala
  sousedni slova. Dodatek apostrofy explicitne neresi; volba je
  zdokumentovana ve zprave prepocetu.

Vystup parse_file_corrected: (lines, stats), kde lines jsou dicty
se stejnymi klici jako u stareho parse_file (page, fnum, section,
L, toks, para, line_in_page) plus:
  "slots": list slotu, kazdy ("word", slovo) nebo ("barrier", druh),
  "toks":  seznam indexovany slotem (slovo, nebo None u bariery),
  "words": jen slova v poradi (bez barier),
  "label": True u popisku,
  "locus": retezec lokusu (obsah <...> pred prvnim >).
triples_of_corrected(lines): trojice tri po sobe jdoucich slov
uvnitr téhož radku; pos = slot slova i (vcetne barier).
"""
import collections
import os
import re
import sys

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_karel_rl import section_of  # noqa: E402

FOLIO_RE = re.compile(r'<(f\d+[rv][0-9]*)')
HEADER_RE = re.compile(r'^<(f\d+[rv][0-9]*)>\s+<!.*\$L=([AB])')
WORD_RE = re.compile(r'[a-z]+')
TAG_RE = re.compile(r'<[^>]*>')
REF_RE = re.compile(r'@\d+;')

# Barierove duvody u segmentu (mimo carku, ktera je vlastni slot).
BARRIER_REASONS = ("brace", "bracket", "question", "other")


def _classify_segment(seg):
    """Vrati ('word', slovo) nebo ('barrier', duvody).
    seg je uz malymi pismeny, bez tagu a bez @nnn;."""
    reasons = []
    if "{" in seg or "}" in seg:
        reasons.append("brace")
    if "[" in seg or "]" in seg:
        reasons.append("bracket")
    if "?" in seg:
        reasons.append("question")
    if reasons:
        return ("barrier", reasons)
    if WORD_RE.fullmatch(seg):
        return ("word", seg)
    # Neinterpretovatelny usek bez zavorek a bez ? (v datech
    # apostrofy, napr. "qo'ky"): konzervativne bariera.
    return ("barrier", ["other"])


def parse_text_to_slots(txt):
    """Text radku (za prvnim >) -> list slotu.
    Kazdy slot je ("word", slovo) nebo ("barrier", [duvody]).
    Carka vytvori vlastni barierovy slot ['comma']; tecka,
    mezera a <-> / <~> jsou jiste separatory bez slotu;
    ostatni <...> tagy a @nnn; se odstrani bez rozdeleni segmentu.
    Znacky { } [ ] uvnitr segmentu nerozdeluji segment na casti:
    tecka/carka/mezera uvnitr zavorek neni separator."""
    slots = []
    cur = []          # znaky aktualniho segmentu
    depth = 0         # hloubka v { } nebo [ ]
    i, n = 0, len(txt)

    def flush():
        if cur:
            seg = "".join(cur).lower()
            slots.append(_classify_segment(seg))
            del cur[:]

    while i < n:
        ch = txt[i]
        if ch == "<":
            j = txt.find(">", i)
            if j == -1:
                # Nedokonceny tag: zbytek zahodit.
                break
            tag = txt[i:j + 1]
            if tag in ("<->", "<~>"):
                # Jiste preruseni kresbou = jista mezera.
                flush()
            # Ostatni tagy (<%>, <$>, <!...>, <@H=...>) se
            # odstrani bez rozdeleni segmentu.
            i = j + 1
            continue
        if ch == "@":
            m = REF_RE.match(txt, i)
            if m:
                i = m.end()
                continue
            cur.append(ch)
            i += 1
            continue
        if ch in "{[":
            depth += 1
            cur.append(ch)
            i += 1
            continue
        if ch in "}]":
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
            # Jako ve starem parseru: separator, ne slot.
            flush()
            i += 1
            continue
        cur.append(ch)
        i += 1
    flush()
    return slots


def parse_lines(raw_lines):
    """Seznam surovych radku souboru -> (lines, stats).
    Stejne pocitani line_in_page (citac na folio, vcetne
    hlavickovych radku) jako stary parse_file, aby slo
    porovnat stare a nove trojice radek po radku."""
    lmap = {}
    for raw in raw_lines:
        hm = HEADER_RE.match(raw)
        if hm:
            lmap[hm.group(1)] = hm.group(2)
    lines = []
    stats = {
        "n_raw_lines": 0,
        "n_lines": 0,
        "n_label_lines": 0,
        "n_label_tokens": 0,
        "n_barrier_slots": 0,
        "n_barrier_by_reason": {r: 0 for r in BARRIER_REASONS},
        "n_comma_barriers": 0,
        "n_words": 0,
        "n_duplicate_loci": 0,
        "n_extra_lines": 0,
    }
    per_page = collections.Counter()
    locus_counts = collections.Counter()
    for raw in raw_lines:
        if not raw.startswith("<f"):
            continue
        stats["n_raw_lines"] += 1
        m = FOLIO_RE.search(raw)
        if not m:
            continue
        folio = m.group(1)
        fm = re.match(r"f(\d+)[rv]", folio)
        fnum = int(fm.group(1)) if fm else -1
        header = raw.split(">", 1)[0]
        locus = header[1:] if header.startswith("<") else header
        locus_counts[locus] += 1
        para = "@P0" in header
        label = "@L" in locus
        txt = raw.split(">", 1)[1] if ">" in raw else ""
        slots = parse_text_to_slots(txt)
        toks = [s[1] if s[0] == "word" else None for s in slots]
        words = [s[1] for s in slots if s[0] == "word"]
        n_bar = sum(1 for s in slots if s[0] == "barrier")
        n_comma = sum(1 for s in slots
                      if s[0] == "barrier" and s[1] == ["comma"])
        for s in slots:
            if s[0] == "barrier":
                for r in s[1]:
                    if r == "comma":
                        continue
                    stats["n_barrier_by_reason"][r] += 1
        stats["n_barrier_slots"] += n_bar
        stats["n_comma_barriers"] += n_comma
        stats["n_words"] += len(words)
        if label:
            stats["n_label_lines"] += 1
            stats["n_label_tokens"] += len(words)
        lines.append({"page": folio, "fnum": fnum,
                      "section": section_of(fnum),
                      "L": lmap.get(folio, "?"), "toks": toks,
                      "words": words, "slots": slots,
                      "para": para,
                      "line_in_page": per_page[folio],
                      "label": label, "locus": locus})
        per_page[folio] += 1
    stats["n_lines"] = len(lines)
    dups = {k: v for k, v in locus_counts.items() if v > 1}
    stats["n_duplicate_loci"] = len(dups)
    stats["n_extra_lines"] = sum(v - 1 for v in dups.values())
    stats["duplicate_loci"] = sorted(dups)
    return lines, stats


def parse_file_corrected(path):
    """Opraveny parser souboru IVTFF 2.0. Vraci (lines, stats)."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw_lines = fh.readlines()
    return parse_lines(raw_lines)


def triples_of_corrected(lines):
    """Trojice uvnitr radku: tri po sobe jdouci SLOVA (sloty
    bez bariery mezi nimi). Popisky nevstupuji. pos = slot
    slova i (vcetne barierovych slotu v radku)."""
    out = []
    for ln in lines:
        if ln.get("label"):
            continue
        slots = ln["slots"]
        for i in range(len(slots) - 2):
            if (slots[i][0] == "word" and slots[i + 1][0] == "word"
                    and slots[i + 2][0] == "word"):
                out.append({"a": slots[i][1], "b": slots[i + 1][1],
                            "c": slots[i + 2][1],
                            "fnum": ln["fnum"],
                            "section": ln["section"], "L": ln["L"],
                            "pos": i, "para": ln["para"],
                            "page": ln["page"],
                            "line_in_page": ln["line_in_page"]})
    return out


# ------------------------------------------------------------------ testy
def _mkline(locus, text):
    return "<%s>       %s\n" % (locus, text)


def _triples_of_text(locus, text):
    lines, _st = parse_lines([_mkline(locus, text)])
    return lines, triples_of_corrected(lines)


def test_unreadable_item():
    """1. Cela necitelna polozka: a.{...}.b.c.d neda trojici
    pres barieru; b.c.d vznikne; pozice b je slot 2, ne 1."""
    lines, tr = _triples_of_text("f1r.1,@P0", "a.{...}.b.c.d")
    assert len(lines) == 1, lines
    assert lines[0]["slots"] == [
        ("word", "a"), ("barrier", ["brace"]), ("word", "b"),
        ("word", "c"), ("word", "d")], lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d"), tr
    assert tr[0]["pos"] == 2, tr
    assert not any(t["a"] == "a" for t in tr)
    return True


def test_uncertain_space():
    """2. Nejasna mezera: a,b.c.d neda trojici pres carku;
    b.c.d vznikne; pozice se neposunou."""
    lines, tr = _triples_of_text("f1r.1,@P0", "a,b.c.d")
    assert lines[0]["slots"] == [
        ("word", "a"), ("barrier", ["comma"]), ("word", "b"),
        ("word", "c"), ("word", "d")], lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d"), tr
    assert tr[0]["pos"] == 2, tr
    return True


def test_label_line():
    """3. Popisek: radek s lokusem @L0 nevstoupi do trojic
    vubec, ani jeho tokeny samostatne."""
    lines, tr = _triples_of_text("f1r.1,@L0", "a.b.c.d.e")
    assert lines[0]["label"] is True, lines[0]
    assert len(tr) == 0, tr
    # Popisek vedle prozy: proza zustane, popisek ne.
    lines2, _st2 = parse_lines([
        _mkline("f1r.1,@L0", "a.b.c.d"),
        _mkline("f1r.2,+P0", "e.f.g.h"),
    ])
    tr2 = triples_of_corrected(lines2)
    assert lines2[0]["label"] is True and lines2[1]["label"] is False
    assert len(tr2) == 2, tr2
    assert all(t["a"] in ("e", "f") for t in tr2), tr2
    return True


def test_uncertainty_at_edge():
    """4. Nejistota v prvnim / poslednim slotu:
    {...}.b.c.d a a.b.c.[...] nedaji trojici pres barieru
    na kraji; pozice prostrednich slov odpovidaji puvodnim
    slotum."""
    lines, tr = _triples_of_text("f1r.1,@P0", "{...}.b.c.d")
    assert lines[0]["slots"][0] == ("barrier", ["brace"])
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    assert tr[0]["pos"] == 1, tr
    lines2, tr2 = _triples_of_text("f1r.1,@P0", "a.b.c.[...]")
    assert lines2[0]["slots"][-1] == ("barrier", ["bracket"])
    assert len(tr2) == 1, tr2
    assert (tr2[0]["a"], tr2[0]["b"], tr2[0]["c"]) == ("a", "b", "c")
    assert tr2[0]["pos"] == 0, tr2
    return True


def test_duplicate_locus():
    """5. Dvoji zapis téhož listu: stejny lokus dvakrat
    v souboru da dva samostatne radky; zadna trojice je
    nespojuje a pocty trojic se neduplikuji."""
    lines, _st = parse_lines([
        _mkline("f1r.1,@P0", "a.b.c.d"),
        _mkline("f1r.1,@P0", "e.f.g.h"),
    ])
    tr = triples_of_corrected(lines)
    assert len(lines) == 2, lines
    assert lines[0]["line_in_page"] != lines[1]["line_in_page"]
    assert len(tr) == 4, tr
    assert sorted((t["a"], t["b"], t["c"]) for t in tr) == [
        ("a", "b", "c"), ("b", "c", "d"),
        ("e", "f", "g"), ("f", "g", "h")], tr
    # Trojice nesmi spojovat radky: zadna trojice nema slova
    # z obou verzi.
    for t in tr:
        assert not (t["a"] in ("d", "e") and t["c"] in ("e", "f")
                    and t["b"] in ("d", "e")), t
    return True


TESTS = [
    ("1 necitelna polozka", test_unreadable_item),
    ("2 nejasna mezera", test_uncertain_space),
    ("3 popisek", test_label_line),
    ("4 nejistota na kraji", test_uncertainty_at_edge),
    ("5 dvoji zapis folia", test_duplicate_locus),
]


def run_tests(verbose=True):
    ok = True
    for name, fn in TESTS:
        try:
            fn()
            if verbose:
                print(f"  PASS {name}")
        except AssertionError as exc:
            ok = False
            print(f"  FAIL {name}: {exc!r}")
    return ok


if __name__ == "__main__":
    print("Jednotkove testy opraveneho parseru (dodatek, pred vypoctem):")
    ok = run_tests()
    print("VYSLEDEK:", "vsechny testy prosly" if ok else "NEKTERY TEST SELHAL")
    sys.exit(0 if ok else 1)
