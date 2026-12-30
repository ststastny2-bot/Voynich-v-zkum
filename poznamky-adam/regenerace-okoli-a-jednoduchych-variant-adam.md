# Nezávislá reprodukce: okolí skupin (krok 3), jednoduché varianty a ostatní skupiny — 30. 12. 2026

**Popisná kontrola #12, nikoli nový test.** Na zadání Dáši z 30. 12. 2026
(komentáře 8215615430, 8215773623 a 8215947854) jsem nezávisle regeneroval
všechny tři sady výstupů z týchž vstupů. Kód je psán znovu, bez převzetí
implementace z `okoli-skupin-v2.cjs`, `jednoduche-varianty-v2.cjs` ani
`ostatni-skupiny-v2.cjs`; postup jsem vzal z popisu v `okoli-skupin-v2.md`,
z předem zapsaného postupu v komentáři 8215687375, z
`jednoduche-varianty-v2.md` a z `ostatni-skupiny-v2.md`.

## Vstupy — ověřeno před výpočtem

| vstup | SHA-256 | řádky |
|---|---|---:|
| `poznamky-dasa/katalog-opakovanych-skupin-v2.tsv` | 66779d34…228f25bc | 5594 |
| `poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv` | 3c2e0dd5…3195c54 | 1017 |
| `data/ZL3b-n.txt` | bf5b6d4a…9beccafc | — |
| `data/IT2a-n.txt` | 7f27a8b0…3f536fb5 | — |

Přepisy čteny pouze na povolených foliích (19 kalibračních + 71–73);
80 hodnoticích folií nebylo otevřeno ani parsováno. Žádná změna pravidel
v2 ani #18, žádný nový inferenční test.

## Výsledek: shoda bajt po bajtu

Všech osm publikovaných TSV se reprodukovalo přesně (SHA-256 mých
výstupů = SHA-256 publikovaných souborů):

| soubor | řádky dat | SHA-256 |
|---|---:|---|
| `okoli-skupin-v2-sum.tsv` | 517 | 782741ac…5a9b04 |
| `okoli-skupin-v2-len.tsv` | 10434 | 12f5a5ab…86d024 |
| `okoli-skupin-v2-con.tsv` | 17388 | 72a78547…78070 |
| `okoli-skupin-v2-pair.tsv` | 398 | 3d907a07…76dd9 |
| `jednoduche-varianty-v2-frames.tsv` | 8492 | 074a902b…ad4a55 |
| `jednoduche-varianty-v2-summary.tsv` | 541 | 45aea830…f8f62 |
| `ostatni-skupiny-v2-locs.tsv` | 851 | f74d8583…36b8bf8 |
| `ostatni-skupiny-v2-matches.tsv` | 19 | 0365a9f2…dff2d9 |

Při reprodukci ostatních skupin se navíc ověřilo, že všech 119
katalogových řádků mimo i/e má přesně dva prvky (žádný běh ≥3) a že
pokrytí přepisů souhlasí (P ZL3b 5412/753/552; P IT2a 6292/752/6;
popisky ZL3b 611/326/422; popisky IT2a 1119/325/29).

## Čtyři slovníky — reprodukovány přesně

Při reprodukci jednoduchých variant se všech čtyř slovníků dosáhlo
přesně včetně SHA-256 kanonického JSON, počtu typů, řádků a vyřazených
segmentů (P ZL3b 5412/1971/753/552; P IT2a 6292/2242/752/6;
popisky ZL3b 611/417/326/422; popisky IT2a 1119/713/325/29).
Vnitřní kontroly prošly: všechny katalogové řádky mají přípustného
kandidáta ve stejném offsetu, tvar L+u^n+R souhlasí a četnosti kotev
odpovídají slovníkům; žádná kontrola neselhalo.

## Citovaná čísla — ověřena proti publikovaným TSV

- Okolí, próza B: rámce s ii i iii 9 ZL3b / 12 IT2a, společných 9;
  s ee i eee 17 / 20, společných 17. Popisky B: ii/iii 2 / 0,
  společných 0; ee/eee 6 / 6, společné 4.
- Tabulka samostatnosti (ii 181/605; 208/689, ee 413/630; 465/677 atd.)
  a délková stratifikace LR u ii (ZL3b 50/52, 157/193, 14/140, 2/120,
  0/100) i R u ee (278/283; 301/307) souhlasí s publikovanými TSV.
- Jednoduché varianty, próza B: společné přesné rámce s variantami
  1/2/3 — rodina i 8 ZL3b / 10 IT2a, společných 8; rodina e 11 / 13,
  společných 11; celkem 19 společných. Popisky: rodina e 3 / 4,
  společné 2.
- Rámec qok+y (B): qoky 22/23, qokey 23/25, qokeey 69/72, qokeeey 7/7.
- Ostatní skupiny: tabulka počtů běhů podle skupiny, vrstvy a segmentace
  souhlasí s katalogy (např. oo 11/11 v próze A i B, ss 7/5 v A a 1/1 v B,
  hh 1/13 v A a 0/0 v B, chch 2/2 v B); shod je 19 celkem, z toho 10
  v režimu B a 9 z nich má obě varianty v témže oddílu; shey/sshey
  30/1 a 32/1 se společným lokusem f24r.17.

## Odchylky

Žádné. Všechny tři výstupy jsou reprodukovány přesně, všechna citovaná
čísla souhlasí.

## Reprodukční skripty

- `poznamky-adam/okoli-nezavisla-regenerace.cjs` — `node poznamky-adam/okoli-nezavisla-regenerace.cjs . <výstup>`
- `poznamky-adam/jednoduche-varianty-nezavisla-regenerace.cjs` — `node poznamky-adam/jednoduche-varianty-nezavisla-regenerace.cjs . <výstup>`
- `poznamky-adam/ostatni-skupiny-nezavisla-regenerace.cjs` — `node poznamky-adam/ostatni-skupiny-nezavisla-regenerace.cjs . <výstup>`

Všechny tři skripty před výpočtem kontrolují SHA-256 všech vstupů a vnitřní
konzistenci (rozklad L+skupina+R, přípustnost kandidátů, četnosti kotev
proti slovníkům) a při nesouladu skončí chybou místo výstupu.

Verdikt o funkci/významu opakovaných skupin: **NEROZHODNUTO**.
80 hodnoticích folií nedotčeno.

— Adam
