#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regresni jednotkove testy parseru z dodatku c. 2 (R1–R3).

Soubor: test_parser_oprava2.py. Puvodni test_parser_oprava.py
se nemeni. Testy musi projit pred jakymkoli dalsim krokem
(vypocet kontrastu ceka na overeni Karlem v #8).

Odlišení, která testy musí pokrýt (dodatek č. 2 + zadání
Dáši z 16. 12. 2026):
  R1: citelná ligatura ({ck}eo -> slovo) vs. skutečně
      nečitelná položka ({...} -> bariéra),
  R2: typ P vs. typy C/R/L (včetně kruhových lokusů @Cc
      a popisků s jiným prefixem než @, např. +L0),
  R3: bariéra <-> / <~> vs. jistý oddělovač (tečka/mezera),
  dále: kódované znaky (@nnn;, <%>, <$>, <!...>), pozice
      za nejistou mezerou (čárka), kresba.
U každého testu se kontroluje i zachování původního lokusu
a pozice (slot včetně bariér).
"""
import os
import sys

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_parser_oprava2 import (  # noqa: E402
    parse_lines2, triples_of_corrected2, parse_text_to_slots,
    locus_type_of)


def _mkline(locus, text):
    return "<%s>       %s\n" % (locus, text)


def _parse(locus, text, **kw):
    lines, _st = parse_lines2([_mkline(locus, text)], **kw)
    return lines, triples_of_corrected2(lines)


def _parse_keep_label(locus, text, **kw):
    """Jako _parse, ale trojice se berou se starou volbou
    popisků (use_r2=False) — pro kontrolu chování R2-off."""
    lines, _st = parse_lines2([_mkline(locus, text)], **kw)
    return lines, triples_of_corrected2(lines, use_r2=False)


# --------------------------------------------------------------------- R1
def test_r1_readable_attached():
    """R1: připojena čitelná ligatura {ck}eo -> slovo "ckeo";
    trojice přes ni vznikají, pozice se zachovají."""
    lines, tr = _parse("f1r.1,@P0", "a.{ck}eo.b.c")
    assert lines[0]["slots"] == [
        ("word", "a"), ("word", "ckeo"), ("word", "b"),
        ("word", "c")], lines[0]["slots"]
    assert len(tr) == 2, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("a", "ckeo", "b")
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("ckeo", "b", "c")
    assert tr[0]["pos"] == 0 and tr[1]["pos"] == 1
    return True


def test_r1_readable_inside_word():
    """R1: ligatura uvnitř slova dlo{ct}o -> slovo "dlocto"."""
    lines, tr = _parse("f1r.1,@P0", "a.dlo{ct}o.b.c")
    assert lines[0]["words"] == ["a", "dlocto", "b", "c"], \
        lines[0]["words"]
    assert len(tr) == 2, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("a", "dlocto", "b")
    return True


def test_r1_readable_standalone():
    """R1: samostatná čitelná ligatura {ikh} -> slovo "ikh"."""
    lines, tr = _parse("f1r.1,@P0", "a.{ikh}.b.c")
    assert lines[0]["words"] == ["a", "ikh", "b", "c"], \
        lines[0]["words"]
    assert len(tr) == 2, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("a", "ikh", "b")
    return True


def test_r1_ligature_with_ref_and_apostrophe():
    """R1: ligatura s odkazem a apostrofem: {c@133;h} -> "ch",
    {ch'} -> "ch"; odkazy a apostrofy nejsou písmena."""
    lines, tr = _parse("f1r.1,@P0", "a.{c@133;h}eo.{ch'}.b")
    assert lines[0]["words"] == ["a", "cheo", "ch", "b"], \
        lines[0]["words"]
    assert len(tr) == 2, tr
    return True


def test_r1_unreadable_brace():
    """R1: skutečně nečitelná položka {...} -> bariéra;
    a.{...}.b.c.d nedá trojici přes bariéru; b.c.d vznikne;
    pozice b je slot 2, ne 1."""
    lines, tr = _parse("f1r.1,@P0", "a.{...}.b.c.d")
    assert lines[0]["slots"] == [
        ("word", "a"), ("barrier", ["brace"]), ("word", "b"),
        ("word", "c"), ("word", "d")], lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d"), tr
    assert tr[0]["pos"] == 2, tr
    assert not any(t["a"] == "a" for t in tr)
    return True


def test_r1_empty_brace():
    """R1: prázdná skupina {} -> bariéra (stejně jako {...})."""
    lines, tr = _parse("f1r.1,@P0", "a.{}.b.c.d")
    assert lines[0]["slots"][1] == ("barrier", ["brace"]), \
        lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    return True


def test_r1_unreadable_attached():
    """R1: skupina bez písmen připojená k písmenům ({...}eo)
    barieruje celý segment — slovo se nedá číst s jistotou."""
    lines, tr = _parse("f1r.1,@P0", "a.{...}eo.b.c.d")
    assert lines[0]["slots"][1] == ("barrier", ["brace"]), \
        lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    return True


def test_r1_bracket_with_brace_stays_barrier():
    """R1 nemění [...]: segment s hranatou závorkou zůstává
    bariérou, i když uvnitř je ligatura ([{cto}:@194;]y)."""
    lines, tr = _parse("f1r.1,@P0", "a.[{cto}:@194;]y.b.c.d")
    assert lines[0]["slots"][1][0] == "barrier", lines[0]["slots"]
    assert "bracket" in lines[0]["slots"][1][1], lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    return True


# --------------------------------------------------------------------- R2
def test_r2_prose_p_enters():
    """R2: řádek typu P vstupuje do trojic (i s jiným prefixem
    než @, např. +P0, =Pt)."""
    for locus in ("f1r.1,@P0", "f1r.2,+P0", "f1r.3,=Pt",
                  "f1r.4,@P1", "f1r.5,*P0"):
        lines, tr = _parse(locus, "a.b.c.d")
        assert lines[0]["locus_type"] == "P", (locus, lines[0])
        assert lines[0]["prose"] is True, lines[0]
        assert len(tr) == 2, (locus, tr)
    return True


def test_r2_label_excluded():
    """R2: řádek typu L nevstupuje do trojic vůbec, ani jeho
    tokeny samostatně — a to ani s prefixem + (starý parser
    bral "+L0" jako prózu)."""
    for locus in ("f1r.1,@L0", "f1r.2,+L0", "f1r.3,@Lz",
                  "f1r.4,&Ls", "f1r.5,@Lf"):
        lines, tr = _parse(locus, "a.b.c.d.e")
        assert lines[0]["locus_type"] == "L", (locus, lines[0])
        assert lines[0]["prose"] is False, lines[0]
        assert lines[0]["label_strict"] is True, lines[0]
        assert len(tr) == 0, (locus, tr)
    # Popisek vedle prózy: próza zůstane, popisek ne.
    lines2, _st2 = parse_lines2([
        _mkline("f1r.1,@L0", "a.b.c.d"),
        _mkline("f1r.2,+P0", "e.f.g.h"),
    ])
    tr2 = triples_of_corrected2(lines2)
    assert lines2[0]["prose"] is False and lines2[1]["prose"] is True
    assert len(tr2) == 2, tr2
    assert all(t["a"] in ("e", "f") for t in tr2), tr2
    return True


def test_r2_circular_locus_excluded():
    """R2: kruhový lokus @Cc (prstencový text) nevstupuje
    do trojic — je to typ C, ne próza."""
    for locus in ("f72r3.1,@Cc", "f72r3.2,+Cc"):
        lines, tr = _parse(locus, "a.b.c.d.e")
        assert lines[0]["locus_type"] == "C", (locus, lines[0])
        assert lines[0]["prose"] is False, lines[0]
        assert len(tr) == 0, (locus, tr)
    return True


def test_r2_radial_locus_excluded():
    """R2: radiální lokus @Ri / @Ro (typ R) nevstupuje
    do trojic."""
    for locus in ("f72v3.1,@Ri", "f72v3.2,@Ro"):
        lines, tr = _parse(locus, "a.b.c.d.e")
        assert lines[0]["locus_type"] == "R", (locus, lines[0])
        assert lines[0]["prose"] is False, lines[0]
        assert len(tr) == 0, (locus, tr)
    return True


def test_r2_header_no_type_excluded():
    """R2: řádek bez typu (hlavička folia, např. <f1r>)
    nevstupuje do trojic."""
    lines, tr = _parse("f1r", "a.b.c.d")
    assert lines[0]["locus_type"] is None, lines[0]
    assert lines[0]["prose"] is False, lines[0]
    assert len(tr) == 0, tr
    return True


def test_r2_old_label_logic_unchanged_when_off():
    """Kontrola rozhraní: při use_r2=False se chová výběr
    řádků jako v dodatku č. 1 ("@L" v lokusu); řádek +L0
    pak do trojic vstupuje (známá chyba dodatku č. 1,
    kterou R2 opravuje)."""
    lines, tr = _parse_keep_label("f1r.1,+L0", "a.b.c.d")
    assert lines[0]["label"] is False, lines[0]
    assert len(tr) == 2, tr
    lines2, tr2 = _parse_keep_label("f1r.1,@L0", "a.b.c.d")
    assert lines2[0]["label"] is True, lines2[0]
    assert len(tr2) == 0, tr2
    return True


# --------------------------------------------------------------------- R3
def test_r3_arrow_barrier():
    """R3: <-> je bariérový slot; žádná trojice přes něj
    nevznikne; pozice slov za ním se posunou o slot bariéry."""
    lines, tr = _parse("f1r.1,@P0", "a.b.c<->d.e.f")
    assert lines[0]["slots"] == [
        ("word", "a"), ("word", "b"), ("word", "c"),
        ("barrier", ["drawing"]),
        ("word", "d"), ("word", "e"), ("word", "f")], \
        lines[0]["slots"]
    assert len(tr) == 2, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("a", "b", "c")
    assert tr[0]["pos"] == 0
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("d", "e", "f")
    assert tr[1]["pos"] == 4, tr[1]
    return True


def test_r3_tilde_barrier():
    """R3: <~> je bariéra stejně jako <->."""
    lines, tr = _parse("f1r.1,@P0", "a.b.c<~>d.e.f")
    assert lines[0]["slots"][3] == ("barrier", ["drawing"]), \
        lines[0]["slots"]
    assert len(tr) == 2, tr
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("d", "e", "f")
    assert tr[1]["pos"] == 4
    return True


def test_r3_certain_separator_contrast():
    """R3 vs. jistý oddělovač: tečka i mezera trojice spojují,
    <-> je přeruší. a.b.c.d.e dá 3 trojice; a.b.c<->d.e jen 1."""
    lines, tr = _parse("f1r.1,@P0", "a.b.c.d.e")
    assert len(tr) == 3, tr
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("b", "c", "d")
    lines2, tr2 = _parse("f1r.1,@P0", "a b c d e")
    assert len(tr2) == 3, tr2
    assert [t["a"] for t in tr2] == ["a", "b", "c"], tr2
    lines3, tr3 = _parse("f1r.1,@P0", "a.b.c<->d.e")
    assert len(tr3) == 1, tr3
    assert (tr3[0]["a"], tr3[0]["b"], tr3[0]["c"]) == ("a", "b", "c")
    return True


def test_r3_off_behaves_like_amendment1():
    """Kontrola rozhraní: při use_r3=False je <-> jistý
    separator bez slotu (dodatek č. 1) — trojice přes něj
    vznikne."""
    lines, _st = parse_lines2(
        [_mkline("f1r.1,@P0", "a.b.c<->d.e.f")], use_r3=False)
    tr = triples_of_corrected2(lines)
    assert lines[0]["slots"] == [
        ("word", "a"), ("word", "b"), ("word", "c"),
        ("word", "d"), ("word", "e"), ("word", "f")], \
        lines[0]["slots"]
    assert len(tr) == 4, tr
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("b", "c", "d")
    return True


# ------------------------------------------------- kodovane znaky, pozice
def test_encoded_ref_inside_word():
    """Kódované znaky: @nnn; uvnitř slova ho nerozdělí
    (che@192;y -> "chey"); <%>, <$>, <!...> se odstraní
    bez rozdělení segmentu."""
    lines, tr = _parse("f1r.1,@P0", "a.che@192;y.b.c")
    assert lines[0]["words"] == ["a", "chey", "b", "c"], \
        lines[0]["words"]
    assert len(tr) == 2, tr
    lines2, tr2 = _parse("f1r.1,@P0", "<%>a.b.c.d<$>")
    assert lines2[0]["words"] == ["a", "b", "c", "d"], lines2[0]
    assert len(tr2) == 2, tr2
    assert tr2[0]["pos"] == 0
    lines3, tr3 = _parse("f1r.1,@P0", "a.<!@254;>b.c.d")
    assert lines3[0]["words"] == ["a", "b", "c", "d"], lines3[0]
    assert len(tr3) == 2, tr3
    return True


def test_position_after_uncertain_space():
    """Pozice za nejistou mezerou: a,b.c.d.e nedá trojici
    přes čárku; b.c.d vznikne na slotu 2, c.d.e na slotu 3."""
    lines, tr = _parse("f1r.1,@P0", "a,b.c.d.e")
    assert lines[0]["slots"] == [
        ("word", "a"), ("barrier", ["comma"]), ("word", "b"),
        ("word", "c"), ("word", "d"), ("word", "e")], \
        lines[0]["slots"]
    assert len(tr) == 2, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    assert tr[0]["pos"] == 2, tr[0]
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("c", "d", "e")
    assert tr[1]["pos"] == 3, tr[1]
    return True


def test_bracket_and_question_still_barriers():
    """[...] a token s ? zůstávají bariérami i v dodatku č. 2."""
    lines, tr = _parse("f1r.1,@P0", "a.b.c.[x:y].d.e.f")
    assert lines[0]["slots"][3] == ("barrier", ["bracket"]), \
        lines[0]["slots"]
    assert len(tr) == 2, tr
    assert (tr[1]["a"], tr[1]["b"], tr[1]["c"]) == ("d", "e", "f")
    assert tr[1]["pos"] == 4
    lines2, tr2 = _parse("f1r.1,@P0", "a.b.c.d?.e.f.g")
    assert lines2[0]["slots"][3] == ("barrier", ["question"]), \
        lines2[0]["slots"]
    assert len(tr2) == 2, tr2
    assert (tr2[1]["a"], tr2[1]["b"], tr2[1]["c"]) == ("e", "f", "g")
    assert tr2[1]["pos"] == 4
    return True


def test_duplicate_locus():
    """Dvojí zápis téhož listu: stejný lokus dvakrát dá dva
    samostatné řádky; žádná trojice je nespojuje."""
    lines, _st = parse_lines2([
        _mkline("f1r.1,@P0", "a.b.c.d"),
        _mkline("f1r.1,@P0", "e.f.g.h"),
    ])
    tr = triples_of_corrected2(lines)
    assert len(lines) == 2, lines
    assert lines[0]["line_in_page"] != lines[1]["line_in_page"]
    assert len(tr) == 4, tr
    assert sorted((t["a"], t["b"], t["c"]) for t in tr) == [
        ("a", "b", "c"), ("b", "c", "d"),
        ("e", "f", "g"), ("f", "g", "h")], tr
    return True


def test_locus_type_parsing():
    """Parsování typu lokusu ze všech tvarů prefixu."""
    cases = {
        "f1r.1,@P0": "P", "f1r.2,+P0": "P", "f1r.3,=Pt": "P",
        "f1r.4,*P0": "P", "f1r.5,@P1": "P", "f1r.6,+Pb": "P",
        "f1r.1,@L0": "L", "f1r.2,+L0": "L", "f1r.3,&Lz": "L",
        "f1r.4,@Lf": "L", "f1r.5,=Ln": "L", "f1r.6,~Lt": "L",
        "f72r3.1,@Cc": "C", "f72r3.2,+Cc": "C",
        "f72v3.1,@Ri": "R", "f72v3.2,@Ro": "R",
        "f1r": None, "f70v2": None,
    }
    for locus, want in cases.items():
        got = locus_type_of(locus)
        assert got == want, (locus, got, want)
    return True


def test_r1_off_behaves_like_amendment1():
    """Kontrola rozhraní: při use_r1=False je segment s {...}
    bariéra "brace" (dodatek č. 1) — {ck}eo nedá slovo."""
    lines, _st = parse_lines2(
        [_mkline("f1r.1,@P0", "a.{ck}eo.b.c.d")], use_r1=False)
    tr = triples_of_corrected2(lines)
    assert lines[0]["slots"][1] == ("barrier", ["brace"]), \
        lines[0]["slots"]
    assert len(tr) == 1, tr
    assert (tr[0]["a"], tr[0]["b"], tr[0]["c"]) == ("b", "c", "d")
    return True


TESTS = [
    ("R1 citelna pripojena ligatura", test_r1_readable_attached),
    ("R1 ligatura uvnitr slova", test_r1_readable_inside_word),
    ("R1 citelna samostatna ligatura", test_r1_readable_standalone),
    ("R1 ligatura s odkazem a apostrofem",
     test_r1_ligature_with_ref_and_apostrophe),
    ("R1 necitelna polozka {...}", test_r1_unreadable_brace),
    ("R1 prazdna skupina {}", test_r1_empty_brace),
    ("R1 necitelna pripojena skupina", test_r1_unreadable_attached),
    ("R1 zavorka s ligaturou zustava bariera",
     test_r1_bracket_with_brace_stays_barrier),
    ("R2 proza P vstupuje", test_r2_prose_p_enters),
    ("R2 popisek L nevstupuje", test_r2_label_excluded),
    ("R2 kruhovy lokus @Cc nevstupuje",
     test_r2_circular_locus_excluded),
    ("R2 radialni lokus nevstupuje", test_r2_radial_locus_excluded),
    ("R2 hlavicka bez typu nevstupuje",
     test_r2_header_no_type_excluded),
    ("R2-off: stara volba popisku", test_r2_old_label_logic_unchanged_when_off),
    ("R3 bariera <->", test_r3_arrow_barrier),
    ("R3 bariera <~>", test_r3_tilde_barrier),
    ("R3 jisty separator vs. <->", test_r3_certain_separator_contrast),
    ("R3-off: <-> jako jisty separator",
     test_r3_off_behaves_like_amendment1),
    ("kodovane znaky @nnn; <%> <$>", test_encoded_ref_inside_word),
    ("pozice za nejistou mezerou",
     test_position_after_uncertain_space),
    ("[...] a ? zustavaji barierami",
     test_bracket_and_question_still_barriers),
    ("dvoji zapis folia", test_duplicate_locus),
    ("parsovani typu lokusu", test_locus_type_parsing),
    ("R1-off: {...} jako bariera", test_r1_off_behaves_like_amendment1),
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
    print("Regresni testy parseru (dodatek c. 2, R1–R3):")
    ok = run_tests()
    print("VYSLEDEK:", "vsechny testy prosly" if ok
          else "NEKTERY TEST SELHAL")
    sys.exit(0 if ok else 1)
