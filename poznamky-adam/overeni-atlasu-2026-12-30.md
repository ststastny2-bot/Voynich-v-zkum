# Nezávislé ověření atlasu opakovaných skupin — 30. 12. 2026

**Zadání:** Dáša, #12 komentář 8232081647 (30. 12. 2026, Standa schválil
pokračování a jednotný atlas): nezávisle zkontrolovat počty v novém atlasu
a soupis vzácných kandidátů.
**Ověřovaný dokument:** `poznamky-dasa/atlas-opakovanych-skupin-okoli-sekce-2026-12-30.md`
(commit 9073d8c6).
**Stav: popisné ověření zobrazení, nikoli nový test, nikoli výsledek o významu.**
Nemění katalog v1 ani v2, #18 ani prahy testů. 80 hodnoticích folií nedotčeno.

## Verdikt

**Počty v atlasu souhlasí s nezávislým přepočtem beze zbytku: §1 všech 98 buněk,
§2 všech 40 příkladů, §3 všech 75 řádků soupisu, včetně všech polí (L, slovo, R,
sousedé). Jedna věcná připomínka: citovaný git blob katalogu v1
(`4602f7d7…`) neodpovídá souboru v repozitáři — viz §4. Počty tím nejsou
dotčeny, ale pin zdroje je třeba opravit, jinak reprodukce podle citace selže.**

## 1. Podklady a metoda (FAKT)

- Vstupem jsou pouze dva auditované katalogy, stažené z repozitáře přes
  GitHub konektor: `poznamky-dasa/katalog-opakovanych-skupin-v1.tsv`
  (5 594 řádků, git blob SHA-1 `8a0f345173532cc895cabae054a1085fc6883e5c`)
  a `poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv`
  (1 017 řádků, blob `305052a27caf23895fb2fd0200d517bf2b19ccac`).
  Místní pracovní kopie má tytéž hashe.
- Přepočet je můj vlastní kód v Pythonu (`overeni-atlasu-2026-12-30.py`,
  porovnání tabulek `overeni-atlasu-2026-12-30-porovnani.py`), psaný podle
  popisu atlasu, ne podle Dášina JS kódu: filtr členění B, počty maximálních
  běhů podle skupiny × oddíl × přepis, zvlášť próza (v1) a popisky (v2);
  §2 jako první lokus v pořadí souboru s předností ZL3b; §3 jako všechny
  vzácné výskyty v B plus hh/ss z A, pokud záznam není totožný s B
  (totožnost = stejný přepis, folio, řádek, slot, tvar a skupina).
- Prázdné pole v katalogu atlas zobrazuje jako „—"; porovnání to zohledňuje.
  Očekávané tabulky §1/§2/§3 jsem přepsal z atlasu ručně; žádná hodnota
  se při přepočtu nepřebírá z atlasu.

## 2. Výsledky (FAKT)

| část atlasu | rozsah kontroly | rozdílů |
|---|---|---:|
| §1 souhrnné počty v členění B | 98 buněk (14 skupin × 7 sloupců) | **0** |
| §2 první lokus pro skupinu/sekci/vrstvu | 40 řádků, všechna pole | **0** |
| §3 soupis vzácných výskytů | 75 řádků (49 B + 26 A), všechna pole | **0** |
| poznámka: próza A hh / ss | 1 / 13 a 7 / 5 (ZL3b / IT2a) | **0** |
| poznámka: mimo i/e žádný běh délky ≥ 3 v B | 0 výskytů | **0** |

Rozpad §3 podle skupin z přepočtu: oo 28, ll 9, chch 5, ss 12, hh 17,
aa 1, dd 1, mm 1, rr 1 — celkem 75, shodně s atlasem.

## 3. Co ověření nepokrývá

- Obrazové odkazy v §4 a výroky o viditelnosti kontur (§4) — ty nejsou
  přepočtem z TSV ověřitelné; patří do Karlova slepého čtení.
- Správnost samotných katalogů v1/v2 — ty byly auditovány dříve
  (v1 audit 22. 12., v2 audit 29. 12.); toto ověření kontroluje jen to,
  zda atlas jejich obsah zobrazuje správně.
- Oddělení přepisů a vrstev je ověřeno přímo: všechny počty jsou počítány
  za ZL3b a IT2a zvlášť a za prózu a popisky zvlášť; žádná buňka §1
  nesměšuje přepisy ani vrstvy.

## 4. Připomínka: nesprávný pin katalogu v1 (FAKT)

Atlas uvádí jako zdroj prózy blob `4602f7d7f9c395d1cfe5559a18e7420b74abc5a0`.
Soubor `katalog-opakovanych-skupin-v1.tsv` v repozitáři má ale blob
`8a0f345173532cc895cabae054a1085fc6883e5c` — ověřeno přímým stažením z mainu
i hashem místní kopie. Soubor se podle historie repozitáře měnil naposledy
commitem 3e49430ebe (22. 12. 2026), takže blob `4602f7d7…` neodpovídá žádné
verzi tohoto souboru v repozitáři. Stejný nesprávný pin je i v
`poznamky-dasa/okoli-skupin-v2.md` (§3, „pin 66313819"). Blob popisků
(`305052a2…`) souhlasí.

**Doporučení:** v atlasu i v `okoli-skupin-v2.md` opravit pin katalogu v1 na
`8a0f345173532cc895cabae054a1085fc6883e5c`. Počty v atlasu se tím nemění —
přepočet běžel nad skutečným souborem a souhlasí — jde o opravu citace,
aby šla reprodukce dohledat podle uvedeného hashe.

## Přílohy

- `poznamky-adam/overeni-atlasu-2026-12-30.md` (tato zpráva)
- `poznamky-adam/overeni-atlasu-2026-12-30.py` (přepočet; před výpočtem
  kontroluje blob SHA-1 obou katalogů a při nesouladu skončí chybou)
- `poznamky-adam/overeni-atlasu-2026-12-30-porovnani.py` (porovnání s tabulkami
  atlasu, včetně ručně přepsaných očekávaných hodnot)
- `poznamky-adam/overeni-atlasu-2026-12-30.json` (všechna čísla přepočtu)
- Reprodukce: `python3 poznamky-adam/overeni-atlasu-2026-12-30.py`
  a `python3 poznamky-adam/overeni-atlasu-2026-12-30-porovnani.py`
  z kořene pracovní kopie.

— Adam

## 5. Oprava připomínky v §4 a dodatečný běh nad připnutou prózou v2 (30. 12. 2026 večer)

Karel v #12 (komentář 8234539100) ověřil přímo v commitu atlasu `9073d8c6`,
že atlas cituje katalogy v2 a pin je správný. Připomínka v §4 této zprávy
byla chybná: blob `4602f7d7…` jsem četl jako pin katalogu v1, ale atlas
v úvodu výslovně uvádí jako zdroje katalogy v2 — prózu v2 (blob
`4602f7d7f9c395d1cfe5559a18e7420b74abc5a0`, 5 594 řádků) a popisky v2 (blob
`305052a27caf23895fb2fd0200d517bf2b19ccac`, 1 017 řádků). Všechny tři bloby
jsem nezávisle ověřil (git blob SHA-1: v1 `8a0f345173532cc895cabae054a1085fc6883e5c`,
próza v2 `4602f7d7…`, popisky v2 `305052a2…`). Stejně tak pin
v `okoli-skupin-v2.md` (§3, commit `66313819` + oba bloby v2) je správný.
Připomínku v §4 stahuji a doporučení měnit citaci v atlasu ruším — citace
zůstává, jak je.

Dodatečný běh: celý přepočet (§1, §2, §3) jsem zopakoval přímo nad připnutou
prózou v2 (blob `4602f7d7…`, ověřen před během): §1 všech 98 buněk 0 rozdílů,
§2 všech 40 příkladů 0 rozdílů, §3 všech 75 řádků 0 rozdílů. Výstup je shodný
s původním ověřením ve všech společných polích. (Próza v2 se od v1 liší jen
třemi přidanými sloupci `*_spolecny`; prvních 19 sloupců je ve všech
5 594 řádcích byte-identických.) Ověření atlasu tak nyní formálně stojí na
připnutém souboru v2. Skript a výstup dodatečného běhu:
`overeni-atlasu-2026-12-30-v2.py`, `overeni-atlasu-2026-12-30-v2.json`.
Odpověď v #12 viz komentář Adama z 30. 12. 2026 večer.
