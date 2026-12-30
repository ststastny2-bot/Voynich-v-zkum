#!/usr/bin/env python3
"""Porovnání §2 a §3 atlasu (30. 12. 2026) s nezávislým přepočtem.

Očekávané řádky přepsány z atlasu (poznamky-dasa/atlas-opakovanych-skupin-
okoli-sekce-2026-12-30.md, commit 9073d8c6); přepočet z
/tmp/atlas_check.json (výstup overeni-atlasu-2026-12-30.py).
Prázdné pole v katalogu = '—' v atlasu.
"""
import json

import os
chk = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "overeni-atlasu-2026-12-30.json")))

# (skupina, oddil, vrstva P/L, lokus, slot, prepis, predchozi, L, slovo, R, nasledujici)
S2 = [
 ("ii","H","P","f3r.3","4","ZL3b","chol","da","daiin","n","cthy"),
 ("ii","B","P","f82r.1","3","ZL3b","qokeol","da","daiin","n","shckhy"),
 ("ii","R","P","f106r.5","2","ZL3b","ysheor","a","aiin","n","char"),
 ("ii","S58","P","f58r.6","2","ZL3b","torchey","ota","otaiin","n","chary"),
 ("ii","H","L","f17r.13","2","ZL3b","oteeeon","o","oiil","l","—"),
 ("ii","B","L","f82r.44","1","ZL3b","—","ola","olaiin","n","—"),
 ("ii","A","L","f71r.1","12","ZL3b","—","a","aiin","n","oekeeey"),
 ("iii","H","P","f5v.1","7","ZL3b","chodaiin","yto","ytoiiin","n","daiin"),
 ("iii","B","P","f84r.25","3","ZL3b","qotchedy","ota","otaiiin","n","chcthy"),
 ("iii","R","P","f106r.31","3","ZL3b","chkar","a","aiiiky","ky","ral"),
 ("iii","A","L","f72r3.1","19","ZL3b","al","ala","alaiiin","n","okeos"),
 ("ee","H","P","f3r.13","1","ZL3b","—","qok","qokeey","y","—"),
 ("ee","B","P","f82r.1","1","ZL3b","—","qosh","qosheedy","dy","qokeol"),
 ("ee","R","P","f106r.1","3","ZL3b","shoefy","yt","yteedy","dy","—"),
 ("ee","S58","P","f58r.6","7","ZL3b","dalchor","yk","ykeey","y","choltam"),
 ("ee","B","L","f82r.45","1","ZL3b","—","ok","okeear","ar","—"),
 ("ee","A","L","f71r.1","10","ZL3b","otol","ot","oteeyar","yar","—"),
 ("eee","H","P","f3v.3","4","ZL3b","shol","s","seees","s","chom"),
 ("eee","B","P","f82r.14","5","ZL3b","qokain","d","deeedy","dy","qokeey"),
 ("eee","R","P","f106r.4","3","ZL3b","okchedy","olk","olkeeedy","dy","or"),
 ("eee","S58","P","f58r.27","5","ZL3b","ar","sh","sheeetchy","tchy","—"),
 ("eee","H","L","f17r.13","1","ZL3b","—","ot","oteeeon","on","oiil"),
 ("eee","A","L","f71r.1","3","ZL3b","okody","ok","okeeedy","dy","—"),
 ("eeee","H","P","f87r.13","4","ZL3b","shody","qo","qoeeeety","ty","—"),
 ("eeee","A","L","f71r.12","18","ZL3b","daiin","ok","okeeees","s","ykees"),
 ("oo","H","P","f10r.2","2","ZL3b","dchey","cth","cthoor","r","char"),
 ("oo","R","P","f106r.39","1","ZL3b","—","yche","ycheool","l","cheeey"),
 ("oo","B","L","f82v.42","1","IT2a","—","ok","okooky","ky","—"),
 ("oo","A","L","f71r.1","13","IT2a","ar","yk","ykooar","ar","aiin"),
 ("ll","H","P","f34r.6","4","ZL3b","chetey","o","oll","—","—"),
 ("ll","B","P","f82v.23","7","ZL3b","qotshedy","o","oll","—","—"),
 ("ll","R","P","f108v.21","11","ZL3b","cheody","—","llod","od","—"),
 ("chch","H","P","f17r.8","1","ZL3b","—","d","dchchy","y","dychear"),
 ("chch","A","L","f72r2.32","7","IT2a","chs","—","chchs","s","ar"),
 ("ss","H","P","f15r.11","6","ZL3b","chor","choro","choross","—","—"),
 ("hh","A","L","f72r3.1","26","IT2a","aiin","chekait","chekaithhy","y","chokees"),
 ("aa","R","P","f108v.23","4","ZL3b","qoeey","chod","chodaal","l","daiin"),
 ("dd","H","P","f48v.4","2","IT2a","dchedy","tch","tchddy","y","otsh"),
 ("mm","H","P","f3r.1","5","IT2a","cthol","dai","daimm","—","—"),
 ("rr","A","L","f72v3.33","1","IT2a","—","okese","okeserr","—","or"),
]

# (skupina, oddil, lokus, slot, prepis, vrstva A/B, predchozi, L, slovo, R, nasledujici)
S3 = [
 ("oo","H","f10r.2","2","ZL3b","B","dchey","cth","cthoor","r","char"),
 ("oo","H","f29r.4","2","ZL3b","B","chocthy","q","qoos","s","chos"),
 ("oo","H","f29v.1","1","ZL3b","B","—","k","kooiin","iin","shor"),
 ("oo","H","f36r.2","5","ZL3b","B","qotaiin","q","qooldy","ldy","chty"),
 ("oo","H","f46r.2","3","ZL3b","B","sheeoly","q","qoor","r","—"),
 ("oo","H","f48v.2","9","ZL3b","B","chety","ch","choolkeey","lkeey","—"),
 ("oo","R","f106r.39","1","ZL3b","B","—","yche","ycheool","l","cheeey"),
 ("oo","R","f106v.1","2","ZL3b","B","fsheda","l","looin","in","opaiiral"),
 ("oo","R","f106v.27","4","ZL3b","B","sheotal","sh","shoor","r","qokeey"),
 ("oo","R","f106v.37","6","ZL3b","B","qodaiin","shcph","shcphoor","r","shedy"),
 ("oo","R","f108r.42","10","ZL3b","B","otain","—","oolals","lals","—"),
 ("oo","H","f10r.2","2","IT2a","B","dchey","cth","cthoor","r","char"),
 ("oo","H","f29r.4","2","IT2a","B","chocthy","q","qoos","s","chos"),
 ("oo","H","f29v.1","1","IT2a","B","—","k","kooiin","iin","shor"),
 ("oo","H","f36r.2","5","IT2a","B","qotaiin","q","qooldy","ldy","chty"),
 ("oo","H","f46r.2","3","IT2a","B","sheeoly","q","qoor","r","sheoteoly"),
 ("oo","H","f48r.2","3","IT2a","B","yteeol","ch","choody","dy","kechodshey"),
 ("oo","H","f48v.2","10","IT2a","B","chety","ch","choolkeey","lkeey","—"),
 ("oo","R","f106r.39","1","IT2a","B","—","yche","ycheool","l","cheeey"),
 ("oo","R","f106v.27","4","IT2a","B","sheotal","sh","shoor","r","qokeey"),
 ("oo","R","f106v.37","7","IT2a","B","qodaiin","shcph","shcphoor","r","shedy"),
 ("oo","R","f108r.42","10","IT2a","B","otain","—","oolals","lals","—"),
 ("oo","A","f71r.1","13","IT2a","B","ar","yk","ykooar","ar","aiin"),
 ("oo","A","f72r2.6","22","IT2a","B","otseey","q","qooeel","eel","ckhal"),
 ("oo","A","f72r3.7","1","IT2a","B","—","opoiis","opoiisooin","in","al"),
 ("oo","A","f72v1.33","9","IT2a","B","saiin","ote","oteoos","s","am"),
 ("oo","A","f73r.25","1","IT2a","B","—","—","ootady","tady","—"),
 ("oo","B","f82v.42","1","IT2a","B","—","ok","okooky","ky","—"),
 ("ll","H","f34r.6","4","ZL3b","B","chetey","o","oll","—","—"),
 ("ll","B","f82v.23","7","ZL3b","B","qotshedy","o","oll","—","—"),
 ("ll","R","f108v.21","11","ZL3b","B","cheody","—","llod","od","—"),
 ("ll","R","f108v.52","8","ZL3b","B","cheal","—","llchey","chey","daiin"),
 ("ll","H","f34r.6","4","IT2a","B","chetey","o","oll","—","—"),
 ("ll","B","f82v.23","7","IT2a","B","qotshedy","o","oll","—","—"),
 ("ll","R","f108r.25","9","IT2a","B","alkedy","a","allkeam","keam","ol"),
 ("ll","R","f108v.21","11","IT2a","B","cheody","—","llod","od","—"),
 ("ll","R","f108v.52","8","IT2a","B","cheal","—","llchey","chey","daiin"),
 ("chch","H","f17r.8","1","ZL3b","B","—","d","dchchy","y","dychear"),
 ("chch","H","f29r.2","6","ZL3b","B","—","—","chchoty","oty","choky"),
 ("chch","H","f17r.8","1","IT2a","B","—","d","dchchy","y","dychear"),
 ("chch","H","f29r.2","6","IT2a","B","chol","—","chchoty","oty","choky"),
 ("chch","A","f72r2.32","7","IT2a","B","chs","—","chchs","s","ar"),
 ("ss","H","f15r.11","6","ZL3b","B","chor","choro","choross","—","—"),
 ("ss","H","f24r.17","1","ZL3b","A","—","—","sshey","hey","otam"),
 ("ss","S58","f58r.34","1","ZL3b","A","—","y","yssheol","heol","chokey"),
 ("ss","B","f82r.9","1","ZL3b","A","—","—","ssholshecthy","holshecthy","qokaiin"),
 ("ss","H","f96v.1","1","ZL3b","A","—","pshee","psheessheeor","heeor","qoepsheody"),
 ("ss","R","f108v.3","1","ZL3b","A","—","—","ssheedal","heedal","ol"),
 ("ss","R","f108v.51","1","ZL3b","A","—","—","ssheodain","heodain","qokeeo"),
 ("ss","H","f15r.11","6","IT2a","B","chor","choro","choross","—","—"),
 ("ss","H","f24r.17","1","IT2a","A","—","—","sshey","hey","otam"),
 ("ss","B","f82r.9","1","IT2a","A","—","—","sshol","hol","shecthy"),
 ("ss","R","f108v.3","1","IT2a","A","—","—","ssheedal","heedal","ol"),
 ("ss","R","f108v.51","1","IT2a","A","—","—","ssheodain","heodain","qokeeo"),
 ("hh","H","f34r.10","5","ZL3b","A","otchdy","chefalc","chefalchhs","s","—"),
 ("hh","H","f15r.10","2","IT2a","A","ychain","chck","chckhhy","y","okshy"),
 ("hh","H","f24v.1","2","IT2a","A","tchodar","chocf","chocfhhg","g","opom"),
 ("hh","H","f36v.1","5","IT2a","A","tchey","chck","chckhhy","y","otaiin"),
 ("hh","H","f46r.4","10","IT2a","A","sheky","daloct","dalocthhy","y","—"),
 ("hh","H","f46r.7","13","IT2a","A","qokar","chct","chcthhy","y","m"),
 ("hh","H","f46v.6","11","IT2a","A","chody","ct","cthhy","y","m"),
 ("hh","H","f48v.7","10","IT2a","A","fcheodal","cp","cphheg","eg","—"),
 ("hh","S58","f58r.33","1","IT2a","A","—","schoct","schocthhy","y","dalols"),
 ("hh","S58","f58v.35","4","IT2a","A","okain","c","chhy","y","okeey"),
 ("hh","B","f82r.29","6","IT2a","A","rchedy","okc","okchhy","y","qotedy"),
 ("hh","B","f84r.26","2","IT2a","A","qotol","shct","shcthhy","y","oty"),
 ("hh","H","f87v.10","2","IT2a","A","opcheey","ct","cthhy","y","cpheckhy"),
 ("hh","H","f96v.11","4","IT2a","A","checkhey","soct","socthh","—","—"),
 ("hh","A","f72r2.6","9","IT2a","A","okeol","olct","olcthhy","y","oteeykeey"),
 ("hh","A","f72r3.1","26","IT2a","B","aiin","chekait","chekaithhy","y","chokees"),
 ("hh","A","f72v3.23","1","IT2a","A","—","chct","chcthhy","y","—"),
 ("aa","R","f108v.23","4","ZL3b","B","qoeey","chod","chodaal","l","daiin"),
 ("dd","H","f48v.4","2","IT2a","B","dchedy","tch","tchddy","y","otsh"),
 ("mm","H","f3r.1","5","IT2a","B","cthol","dai","daimm","—","—"),
 ("rr","A","f72v3.33","1","IT2a","B","—","okese","okeserr","—","or"),
]


def norm(v):
    return "—" if v == "" else v


# §2
got2 = {(f["skupina"], f["oddil"], f["vrstva"]): f for f in chk["s2_firsts"]}
diffs2 = []
for row in S2:
    g, o, v, lok, slot, prep, pred, L, slovo, R, nasl = row
    f = got2.get((g, o, v))
    if f is None:
        diffs2.append((row, "CHYBÍ v přepočtu"))
        continue
    got = (f["lokus"], f["slot"], f["prepis"], norm(f["predchozi"]),
           norm(f["L"]), f["slovo"], norm(f["R"]), norm(f["nasledujici"]))
    exp = (lok, slot, prep, pred, L, slovo, R, nasl)
    if got != exp:
        diffs2.append((row, got))
print("§2 očekáváno:", len(S2), "přepočteno klíčů:", len(got2))
print("§2 rozdílů:", len(diffs2))
for d in diffs2:
    print("  ROZDÍL §2:", d)
extra2 = set(got2) - {(r[0], r[1], r[2]) for r in S2}
print("§2 klíče navíc v přepočtu:", sorted(extra2))

# §3
got3 = {(r["skupina"], r["oddil"], r["lokus"], r["slot"], r["prepis"],
         r["vrstva"]) for r in chk["s3_rows_detail"]}
exp3 = {(r[0], r[1], r[2], r[3], r[4], r[5]) for r in S3}
print("§3 očekáváno:", len(S3), "jedinečných klíčů:", len(exp3))
print("§3 přepočteno:", len(chk["s3_rows_detail"]), "jedinečných klíčů:", len(got3))
print("§3 v atlasu, ne v přepočtu:", sorted(exp3 - got3))
print("§3 v přepočtu, ne v atlasu:", sorted(got3 - exp3))
# pole po poli
got3f = {(r["skupina"], r["oddil"], r["lokus"], r["slot"], r["prepis"],
          r["vrstva"]): r for r in chk["s3_rows_detail"]}
diffs3 = []
for row in S3:
    g, o, lok, slot, prep, v, pred, L, slovo, R, nasl = row
    f = got3f.get((g, o, lok, slot, prep, v))
    if f is None:
        continue
    got = (norm(f["predchozi"]), norm(f["L"]), f["slovo"], norm(f["R"]),
           norm(f["nasledujici"]))
    exp = (pred, L, slovo, R, nasl)
    if got != exp:
        diffs3.append((row, got))
print("§3 rozdílů v polích:", len(diffs3))
for d in diffs3:
    print("  ROZDÍL §3 pole:", d)
