"""Finite mechanical checks; no Voynich input files.
Sources: Catalan parser v2.1.1 blob 51639a9d78e2a0983fa72a860a1dc5b81d9ddb08;
https://cyphersolver.com/stgall1334.html; HAB catalogue Cod. Guelf. 794 Novi f.104v.
"""
from itertools import product, permutations
from collections import Counter, defaultdict
import re, json

P = ("","qo","o","y","d","a")
M = ("","c","s","l")
G = ("","cfh","cph","ckh","cth","ch","sh","f","p","k","t")
C = ("eeo","eol","eor","aiin","ain","ol","or","al","ar","ee","eo","e","a","o")
T = ("","iii","ii","i","r","l")
S = ("","dy","am","y","s","m","n")
d = defaultdict(list)
for tup in product(P,M,G,C,T,S):
    w = "".join(tup)
    if w not in {"s","o","y"}:
        d[w].append(tup)
n = sum(map(len,d.values()))
hist = Counter(map(len,d.values()))
cfg = {"allowed_slot_tuples":n,"distinct_strings":len(d),"parse_count_histogram":dict(sorted(hist.items())),
       "ambiguous_strings":sum(v for k,v in hist.items() if k>=2),
       "examples":{w:d[w] for w in ("ar","ain","aiin")}}
plain = "omnia dat dominus non habet ergo minus"
# Published transcription; digit is an individual group of dots, not a decimal number.
dot_line = "4mn31 d1t d4m3n5s n4n h1b2t 2rg4 m3n5s"
letter_line = "pmnkb dbt dpmknxs npn hbbft frgp mknxs"
dot_map = dict(zip("aeiou","12345"))
letter_map = dict(zip("aeiou","bfkpx"))
def encode(msg,table): return "".join(table.get(x,x) for x in msg)
assert encode(plain,dot_map) == dot_line
assert encode(plain,letter_map) == letter_line
scores = Counter()
for perm in permutations("aeiou"):
    decoded = encode(dot_line,dict(zip("12345",perm)))
    scores[sum(x==y for x,y in zip(decoded.split(),plain.split()))]+=1
historical = {"dot_words_exact":7,"letter_words_exact_forward":7,
              "dot_groups":dict(sorted(Counter(re.findall("[1-5]",dot_line)).items())),
              "exact_word_match_histogram_120_permutations":dict(sorted(scores.items())),
              "note":"Known plaintext replay, not an independent reading of original nor a dictionary test. Reverse letter decoding ambiguous b."}
print(json.dumps({"six_slot_grammar":cfg,"historical_cipher":historical},ensure_ascii=False,indent=2))
