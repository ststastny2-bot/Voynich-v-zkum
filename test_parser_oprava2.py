#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Opraveny parser IVTFF 2.0 pro prepocet testu #7 (rodina koncovek y)
— dodatek c. 2 (R1–R3).

Dodatek kriterii: test-rodina-y-dodatek2-kriteria.md (13. 12. 2026,
NAVRH; vypocet kontrastu zatim nebezi, ceka na overeni Karlem v #8).
Navazuje na test_parser_oprava.py (dodatek c. 1); puvodni soubor
se nemeni. Tento soubor je jeho nadstavbou: vsechna pravidla
dodatku c. 1 zustavaji, pravidla R1–R3 je meni takto:

- R1 — ligatury: citelny obsah {...} se zachova jako soucast
  slova (pismena uvnitr zavorek se berou jako pismena slova).
  Bariérou je jen skupina bez jedineho pismene (napr. {...}
  nebo {}); v datech se takova skupina nevyskytuje (ZL3b:
  446 skupin, vsechny s pismeny; IT2a: zadne skupiny).
  Pripojena ligatura {ck}eo -> slovo "ckeo", samostatna
  {ikh} -> slovo "ikh", {c@133;h} -> pismena "ch"
  (odkazy @nnn; a apostrofy uvnitr skupiny se neberou jako
  pismena). Skupina bez pisem cely segment barieruje
  (duvod "brace") — konzervativni volba, v datech nenastava.
- R2 — proza jen typu P: do trojic vstupuji jen radky,
  jejichz lokus je typu P (ZL3b: 4 119 radku). Typy L, C, R
  a neurcene radky (hlavicky folii, vcetne fRos) nevstupuji.
  Typ lokusu je prvni pismeno za carkou v lokusu
  (napr. ",+P0" -> P, ",@Cc" -> C, ",+L0" -> L);
  prefix (@, +, =, *, &, ~) se ignoruje. Stary parser
  (dodatek c. 1) vylucoval jen "@L" v lokusu, takze radky
  "+L0" apod. chybne bral jako prozu — R2 to opravuje.
- R3 — <-> / <~> jako bariera: <-> i <~> jsou barierovy
  slot (duvod "drawing") jako carka; zadna trojice pres
  ne nevznikne. V dodatku c. 1 byly jistym separatorem
  bez slotu (sousedni slova se spojovala).

Zachovano z dodatku c. 1: nepruhozne bariery pro [...] a
tokeny s ?, nejista mezera (carka) jako bariera, zachovani
puvodni pozice a lokusu (slot vcetne barier), @nnn; se
odstranuje bez rozdeleni segmentu, <%>, <$>, <!...> se
odstranuji, slova musi byt [a-z]+, Currier A/B podle $L,
sekce podle section_of, duplicitni lokus zustava dvema
samostatnymi radky.

Rozhrani (kompatibilni s test_parser_oprava.py):
  parse_file_corrected2(path, use_r1=True, use_r2=True,
                        use_r3=True) -> (lines, stats)
  parse_lines2(raw_lines, use_r1=True, use_r3=True)
      -> (lines, stats)
  parse_text_to_slots(txt, use_r1=True, use_r3=True)
      -> list slotu
  triples_of_corrected2(lines, use_r2=True) -> list trojic
Priznaky use_r1/use_r2/use_r3 slouzi jen diagnostice dopadu
kazde opravy zvlast; hlavni volba je vse zapnuto. Pri vsech
priznacich vypnutych se parser chova presne jako parser
z dodatku c. 1 (overeno v diagnostice).

Vystup parse_file_corrected2: (lines, stats), kde lines jsou
dicty se stejnymi klici jako u stareho parse_file (page, fnum,
section, L, toks, para, line_in_page) plus:
  "slots": list slotu, kazdy ("word", slovo) nebo
           ("barrier", [duvody]),
  "toks":  seznam indexovany slotem (slovo, nebo None u bariery),
  "words": jen slova v poradi (bez barier),
  "label": True u popisku podle stare definice ("@L" v lokusu),
  "label_strict": True u radku typu L (R2),
  "locus_type": "P" / "L" / "C" / "R" / None,
  "prose": True jen u radku typu P (R2),
  "locus": retezec lokusu (obsah <...> pred prvnim >).
triples_of_corrected2(lines): trojice tri po sobe jdoucich slov
uvnitr tehoz radku; pos = slot slova i (vcetne barierovych
slotu v radku). Pri use_r2=True vstupuji jen radky typu P;
pri use_r2=False jen radky bez stareho popisku ("@L" v lokusu).
"""
import collections
import hashlib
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
# Typ lokusu: prvni pismeno za carkou v lokusu, prefix
# (@, +, =, *, &, ~) se ignoruje. Napr. ",+P0" -> P,
# ",@Cc" -> C, ",+L0" -> L. Radek bez carky (hlavicka
# folia) nema typ.
LOCUS_TYPE_RE = re.compile(r",[^A-Za-z]*([A-Za-z])")

# Barierove duvody u segmentu (mimo carku, ktera je vlastni slot).
BARRIER_REASONS = ("brace", "bracket", "question", "other", "drawing")


def locus_type_of(locus):
    """Typ radku z lokusu: 'P', 'L', 'C', 'R', nebo None
    (radek bez typu, napr. hlavicka folia)."""
    m = LOCUS_TYPE_RE.search(locus)
    return m.group(1) if m else None


def _brace_letters(content):
    """Pismena [a-z] uvnitr skupiny {...} (R1). Odkazy @nnn;
    a apostrofy se neberou jako pismena."""
    return re.findall(r"[a-z]", content.lower())


def _classify_segment(seg, brace_empty=False):
    """Vrati ('word', slovo) nebo ('barrier', duvody).
    seg je uz malymi pismeny, bez tagu a bez @nnn;.
    brace_empty=True znamena, ze segment obsahoval skupinu
    {...} bez jedineho pismene (R1: bariera)."""
    reasons = []
    if brace_empty:
        reasons.append("brace")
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


def parse_text_to_slots(txt, use_r1=True, use_r3=True):
    """Text radku (za prvnim >) -> list slotu.
    Kazdy slot je ("word", slovo) nebo ("barrier", [duvody]).
    Carka vytvori vlastni barierovy slot ['comma']; tecka a
    mezera jsou jiste separatory bez slotu; <-> / <~> jsou
    pri use_r3=True barierovy slot ['drawing'] (R3), jinak
    jisty separator bez slotu (dodatek c. 1); ostatni <...>
    tagy a @nnn; se odstrani bez rozdeleni segmentu.
    Pri use_r1=True se skupina {...} nahradi svymi pismeny
    (R1); skupina bez pisem cely segment barieruje.
    Pri use_r1=False se zavorky chovaji jako v dodatku c. 1
    (cely segment s {...} je bariera "brace").
    Znacky [ ] uvnitr segmentu nerozdeluji segment na casti:
    tecka/carka/mezera uvnitr zavorek neni separator."""
    slots = []
    cur = []          # znaky aktualniho segmentu
    cur_brace_empty = [False]  # segment obsahoval skupinu bez pisem
    depth = 0         # hloubka v [ ] (pri use_r1=False i v { })
    i, n = 0, len(txt)

    def flush():
        if cur or cur_brace_empty[0]:
            seg = "".join(cur).lower()
            slots.append(_classify_segment(seg, cur_brace_empty[0]))
            del cur[:]
            cur_brace_empty[0] = False

    while i < n:
        ch = txt[i]
        if ch == "<":
            j = txt.find(">", i)
            if j == -1:
                # Nedokonceny tag: zbytek zahodit.
                break
            tag = txt[i:j + 1]
            if tag in ("<->", "<~>"):
                # Preruseni kresbou: pri R3 barierovy slot,
                # jinak jista mezera (dodatek c. 1).
                flush()
                if use_r3:
                    slots.append(("barrier", ["drawing"]))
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
        if ch == "{":
            if use_r1:
                # R1: skupina {...} -> jeji pismena.
                j = txt.find("}", i)
                if j == -1:
                    # Nedokoncena zavorka: segment barieruje.
                    cur_brace_empty[0] = True
                    break
                letters = _brace_letters(txt[i + 1:j])
                if letters:
                    cur.extend(letters)
                else:
                    cur_brace_empty[0] = True
                i = j + 1
                continue
            depth += 1
            cur.append(ch)
            i += 1
            continue
        if ch == "}":
            if use_r1:
                # Osamocena zaviraci zavorka (v datech se
                # nevyskytuje): necha se v segmentu, klasifikace
                # ji zachyti jako barieru "brace".
                cur.append(ch)
                i += 1
                continue
            depth = max(0, depth - 1)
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
            # Jako ve starem parseru: separator, ne slot.
            flush()
            i += 1
            continue
        cur.append(ch)
        i += 1
    flush()
    return slots


def parse_lines2(raw_lines, use_r1=True, use_r3=True):
    """Seznam surovych radku souboru -> (lines, stats).
    Stejne pocitani line_in_page (citac na folio, vcetne
    hlavickovych radku) jako stary parse_file, aby slo
    porovnat stare a nove trojice radek po radku.
    Radky folia fRos (161 radku v ZL3b) se preskakuji stejne
    jako ve starem parseru (FOLIO_RE je nenajde); pod R2 by
    stejne nevstoupily (typy L a Cc)."""
    lmap = {}
    for raw in raw_lines:
        hm = HEADER_RE.match(raw)
        if hm:
            lmap[hm.group(1)] = hm.group(2)
    lines = []
    stats = {
        "n_raw_lines": 0,
        "n_lines": 0,
        "n_words": 0,
        "n_prose_lines": 0,
        "n_prose_words": 0,
        "n_label_lines": 0,
        "n_label_lines_old_def": 0,
        "n_label_tokens": 0,
        "n_lines_by_locus_type": {},
        "n_barrier_slots": 0,
        "n_barrier_by_reason": {r: 0 for r in BARRIER_REASONS},
        "n_comma_barriers": 0,
        "n_drawing_barriers": 0,
        "n_ligature_groups": 0,
        "n_ligature_groups_readable": 0,
        "n_ligature_groups_empty": 0,
        "n_duplicate_loci": 0,
        "n_extra_lines": 0,
    }
    per_page = collections.Counter()
    locus_counts = collections.Counter()
    type_counts = collections.Counter()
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
        ltype = locus_type_of(locus)
        type_counts[ltype if ltype is not None else "?"] += 1
        para = "@P0" in header
        label_old = "@L" in locus
        label_strict = (ltype == "L")
        prose = (ltype == "P")
        txt = raw.split(">", 1)[1] if ">" in raw else ""
        slots = parse_text_to_slots(txt, use_r1=use_r1, use_r3=use_r3)
        toks = [s[1] if s[0] == "word" else None for s in slots]
        words = [s[1] for s in slots if s[0] == "word"]
        n_bar = sum(1 for s in slots if s[0] == "barrier")
        n_comma = sum(1 for s in slots
                      if s[0] == "barrier" and s[1] == ["comma"])
        n_drawing = sum(1 for s in slots
                        if s[0] == "barrier" and s[1] == ["drawing"])
        for s in slots:
            if s[0] == "barrier":
                for r in s[1]:
                    if r == "comma":
                        continue
                    stats["n_barrier_by_reason"][r] += 1
        stats["n_barrier_slots"] += n_bar
        stats["n_comma_barriers"] += n_comma
        stats["n_drawing_barriers"] += n_drawing
        stats["n_words"] += len(words)
        if prose:
            stats["n_prose_lines"] += 1
            stats["n_prose_words"] += len(words)
        if label_strict:
            stats["n_label_lines"] += 1
            stats["n_label_tokens"] += len(words)
        if label_old:
            stats["n_label_lines_old_def"] += 1
        # Ligatury: pocet skupin {...} v surovem textu radku.
        for gm in re.finditer(r"\{([^{}]*)\}", txt):
            stats["n_ligature_groups"] += 1
            if _brace_letters(gm.group(1)):
                stats["n_ligature_groups_readable"] += 1
            else:
                stats["n_ligature_groups_empty"] += 1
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
    stats["n_lines"] = len(lines)
    stats["n_lines_by_locus_type"] = dict(sorted(
        type_counts.items(), key=lambda kv: str(kv[0])))
    dups = {k: v for k, v in locus_counts.items() if v > 1}
    stats["n_duplicate_loci"] = len(dups)
    stats["n_extra_lines"] = sum(v - 1 for v in dups.values())
    stats["duplicate_loci"] = sorted(dups)
    return lines, stats


def parse_file_corrected2(path, use_r1=True, use_r2=True, use_r3=True):
    """Opraveny parser souboru IVTFF 2.0 (dodatek c. 2).
    use_r2 ovlivnuje jen vyber radku v triples_of_corrected2,
    ne samotne parsovani; vraci (lines, stats)."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw_lines = fh.readlines()
    return parse_lines2(raw_lines, use_r1=use_r1, use_r3=use_r3)


def triples_of_corrected2(lines, use_r2=True):
    """Trojice uvnitr radku: tri po sobe jdouci SLOVA (sloty
    bez bariery mezi nimi). Pri use_r2=True vstupuji jen
    radky typu P (R2); pri use_r2=False jen radky bez
    stareho popisku ("@L" v lokusu, dodatek c. 1).
    pos = slot slova i (vcetne barierovych slotu v radku)."""
    out = []
    for ln in lines:
        if use_r2:
            if not ln.get("prose"):
                continue
        else:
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


def file_sha256(path):
    """SHA-256 souboru (pro predani Karlovi do #8)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    print("Parser dodatek c. 2 (R1–R3):",
          os.path.basename(__file__))
    print("SHA-256:", file_sha256(os.path.abspath(__file__)))
    for name in ("ZL3b", "IT2a"):
        lines, st = parse_file_corrected2(
            os.path.join(VOY, "data", name + "-n.txt"))
        tr = triples_of_corrected2(lines)
        print(f"{name}: {st['n_lines']} radku, "
              f"{st['n_prose_lines']} proza P, "
              f"{st['n_words']} slov, {len(tr)} trojic, "
              f"ligatur {st['n_ligature_groups']} "
              f"(citelnych {st['n_ligature_groups_readable']}, "
              f"prazdnych {st['n_ligature_groups_empty']}), "
              f"kresba-barier {st['n_drawing_barriers']}")
