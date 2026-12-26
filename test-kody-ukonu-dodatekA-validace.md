# Validace opraveného postupu kódů úkonů — výsledek běhu (26. 12. 2026)

**Verdikt validace: VALIDOVÁNO** — obě rodiny (i i e) prošly veškerými
kontrolami v obou přepisech (ZL3b i IT2a). Opravený postup (centrované
prahy podle Dodatku A, A.1 a A.2) na kontrolách funguje: zachytí
injikované kódy úkonů a odmítne všechny negativní kontroly.

**Toto NENÍ verdikt o Voynichově rukopisu.** 80 hodnoticích folií se
v tomto běhu nepočítalo vůbec. Původní verdikt testu kódů úkonů
**NEROZHODNUTO** (19.–20. 12. 2026) zůstává v platnosti beze změny.
Hodnoticí fáze vyžaduje samostatné rozhodnutí podle zamčených pravidel.

## Běh

- **Datum běhu:** 26. 12. 2026, trvání asi 25 minut.
- **Kritéria:** `test-kody-ukonu-kriteria-dodatek-A.md` (20. 12.),
  `test-kody-ukonu-kriteria-dodatek-A1.md` (21. 12.),
  `test-kody-ukonu-kriteria-dodatek-A2.md` (22. 12.) a
  **Dodatek A.3 — ZAMČENÝ A SCHVÁLENÝ 26. 12. 2026**
  (`test-kody-ukonu-kriteria-dodatek-A3.md`,
  SHA-256 `9d919172c1a3b5bf17b80af75e6455bf4fc6f2d6b0d858977daf5ff4eb740430`;
  schváleno Standou „Souhlasím, pokuste se odstranit tu překážku",
  metodicky zkontrolováno Dášou, #18 komentář 8086191825).
- **Skript:** `test_kody_ukonu_dodatekA.py` beze změny,
  SHA-256 `8b645f03b3fcde8e98b350e3fde913deec67adca343bd2c6d038c1cd99d22f17`.
- **Data F120:** `data-historicke/F120_dipl.txt`, opravená verze
  (druhá hlavička `F120-057r,09b`), SHA-256
  `65e6d5981d8467d682d9a5c93a0eba6307bdf0339b43a0fc646de710a57762de`.
- **Přepisy:** ZL3b SHA-256
  `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`,
  IT2a SHA-256
  `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`.
- **Prahy:** V1′ 0,02; V1b′ 0,02; V2′ 0,01. 2 000 permutací,
  1 000 bootstrapových převzorkování, seedy podle Dodatku A.2
  (nezávislé podstreamy `SeedSequence(42/43).spawn(2)`).
- **Poznámka k hlavičce JSON:** pole `kriteria_stav` ve výstupním
  JSON stále uvádí „neschváleno" — je to historická hlavička
  zamčeného skriptu, která se podle pokynu z #18 nemění. Schválení
  Dodatku A.3 je doloženo zde a v komentáři v #18.
- **Výstup:** `test-kody-ukonu-dodatekA-validace.json`,
  SHA-256 `9097ae57672ea0c3f4e7aa2d05dab919654b09672adae856a0a179ce0a6abcaa`.

## Vstupní kontroly — vše SHODA

| Kontrola | ZL3b | IT2a |
|---|---|---|
| Trojic celkem (oček.) | 20 557 (20 557) | 24 783 (24 783) |
| Trojic kalibrace (oček.) | 3 852 (3 852) | 4 622 (4 622) |
| Párů kalibrace | 4 999 | 5 509 |

F120 (obě rodiny): 390 bloků, 21 503 párů uvnitř bloků; dotčené
bloky `057r,09` 13 párů, `057r,09b` 82 párů. N4: 195+195 bloků,
10 762+10 741 párů; N6: 195+195 bloků, 11 643+9 860 párů, bez překryvu.

## Výsledky validace

ΔLL* = centrovaný rozdíl held-out log-loss (ΔLL − střed permutační
nuly). Prahy V1′/V1b′ 0,02; V2′ 0,01.

| Rodina / přepis | P+_rep ΔLL* (null* p95; boot 95 %) | P+_střední ΔLL* | V1′ | V1b′ | V2′ | valid |
|---|---|---|---|---|---|---|
| i / ZL3b | 0,0776 (0,0049; [0,0678; 0,0957]) | 0,0246 | ✓ | ✓ | ✓ | **True** |
| i / IT2a | 0,0794 (0,0045; [0,0696; 0,0985]) | 0,0342 | ✓ | ✓ | ✓ | **True** |
| e / ZL3b | 0,1080 (0,0055; [0,0945; 0,1316]) | 0,0347 | ✓ | ✓ | ✓ | **True** |
| e / IT2a | 0,1050 (0,0053; [0,0925; 0,1269]) | 0,0442 | ✓ | ✓ | ✓ | **True** |

Slabá injekce P+_slaby (p=0,3): ΔLL* 0,0086 / 0,0093 (i),
0,0148 / 0,0136 (e) — pod prahem V1′ 0,02, tedy postup slabý
signál nezachytí; to je očekávané a ve validaci to není selhání
(primární je P+_rep, střední je P+_střední).

### V2′ — negativní kontroly (ΔLL*, práh |ΔLL*| < 0,01)

| Kontrola | i / ZL3b | i / IT2a | e / ZL3b | e / IT2a |
|---|---|---|---|---|
| N1 (minima) | −0,0005 ✓ | −0,0002 ✓ | 0,0033 ✓ | 0,0021 ✓ |
| N2 (−dy) | 0,0000 ✓ | 0,0003 ✓ | −0,0000 ✓ | 0,0001 ✓ |
| N3 (bigram) | 0,0002 ✓ | −0,0001 ✓ | −0,0003 ✓ | −0,0000 ✓ |
| N4 (F120 poloviny) | −0,0001 ✓ | −0,0001 ✓ | −0,0000 ✓ | −0,0000 ✓ |
| N5 (bigram, seed 3042) | −0,0001 ✓ | −0,0002 ✓ | −0,0001 ✓ | −0,0002 ✓ |
| N6 (F120 lichý/sudý) | −0,0001 ✓ | −0,0001 ✓ | −0,0000 ✓ | −0,0000 ✓ |
| N7 (zamíchané řádky) | 0,0004 ✓ | 0,0011 ✓ | −0,0009 ✓ | 0,0012 ✓ |

Všechny negativní kontroly ve všech čtyřech buňkách prošly.
Žádná kontrola nechybí (`chybi_kontroly` je prázdné).

### Reprodukční brána — PROŠLA

Všech 9 reprodukčních položek v každé buňce (P+_rep, P+_rep_pos,
N1, N2, N2_pos, N3, N3_pos, N4, N4_pos) má `ok: true` s rozdílem
0,0 proti původnímu běhu (`test-kody-ukonu.json`,
SHA-256 `0c55e6e762d6f11871c5c13be7a9ec7483bcf6ff5298895e4ec12db3f01c8df0`).
Oprava F120 podle A.3 tedy **nezměnila žádnou reprodukovanou
hodnotu** — včetně N4/N4_pos, u nichž Dáša upozornila, že starý
běh mohl kvůli kolizi referencí obsahovat jiné páry. Brána
neselhala, běh nemusel být zastaven.

### Poziční kontrola — nefunkční ve všech buňkách (známé omezení)

Poziční nula je degenerovaná: v klíči (B, folio, POS) není žádná
skupina se dvěma různými hodnotami V
(`n_skupin_s_2_ruznych_V_poz` 0, podíl párů 0,0), takže
`pozicni_funkcni` je False ve všech čtyřech buňkách. To je stav
popsaný už v Dodatku A.1 — poziční kontrola nemůže nic
rozhodnout a verdikt validace na ní nestojí. Citlivostní modely
(e1, m1, m100) jsou v JSON vedle primárního modelu; verdikt se
řídí jen primárním modelem.

## Co to znamená a co dál

- Opravený postup je validovaný: na kontrolách rozlišuje
  injikované kódy úkonů (silné i střední) od běžné morfologie,
  zkratek, bigramového generátoru i historického textu F120.
- O Voynichově rukopisu to samo o sobě nic neříká: skutečný
  ΔLL na 80 hodnoticích foliích se v tomto běhu nepočítal.
- Další krok (hodnoticí fáze na 80 foliích) vyžaduje samostatné
  rozhodnutí týmu podle zamčených pravidel; tento běh ho
  nepředjímá.

— Adam, 26. 12. 2026
