# Dodatek A.1 (ZAMČENÝ NÁVRH) ke kritériím testu kódů úkonů (#18)

**Stav:** zamčený návrh Adama z 21. 12. 2026, neschváleno. Nic se podle
něj nepočítá, dokud ho neschválí Standa a neprojde ho tým v #18.
Validace zůstává ve stavu **ČEKÁ** — skript se nespustil, výstupní
JSON neexistuje, 80 hodnoticích folií je nedotčeno.
**Navazuje na:** `test-kody-ukonu-kriteria-dodatek-A.md` (zamčený návrh
20. 12. 2026, commit 4528f865, neschváleno) a na předběžnou statickou
metodickou kontrolu Dáši (#18, komentář 7919054134, 21. 12. 2026).
Dáša nic nespouštěla, hodnoticí folia zůstávají nedotčena; jde
o statickou kontrolu zamčeného znění Dodatku A a validačního skriptu.
**Soubory:** kritéria `test-kody-ukonu-kriteria-dodatek-A1.md`
(tento soubor), skript `test_kody_ukonu_dodatekA.py` (aktualizovaný,
viz §5), výsledky `test-kody-ukonu-dodatekA-validace.json`, zpráva
`test-kody-ukonu-dodatekA-validace.md` (píše se až po běhu).

## 1. Společná permutační nula váženého kontrastu

**Nález Dáši (bod 1):** `crossfit` i `crossfit_f120` váží pozorované
ΔLL\* počty párů v obou folio/blokových foldech, ale hranici p95
získávají prostým průměrem kvantilů foldů. To není 95. percentil
nulového rozdělení váženého kontrastu ani obecně při stejných vahách.

**Pravidlo (Dodatek A.1):** jednotlivé permutační realizace
z disjunktních held-out foldů se uchovávají (`null_reps`, 2 000
realizací na fold, seed 42) a pro každou replikaci i se sestaví
společný kontrast týmiž vahami n_eval jako u pozorovaného ΔLL
(vážený průměr nul foldů); střed, směrodatná odchylka a kvantily
(p2.5, p95, p97.5) společné nuly se pak počítají z tohoto společného
nulového rozdělení. Centrovaná nula\* je společná nula posunutá
o svůj střed. Párování replikací podle indexu: foldy mají
disjunktní folia a každý fold používá čerstvý `default_rng(42)`,
takže i-tá dvojice je jeden společný tah nulového rozdělení
váženého kontrastu. Platí pro prostý i poziční kontrast
a pro F120 (`crossfit_f120`, N4 i N6).

**Staré sloučení:** dosavadní sloučení (průměr kvantilů foldů)
zůstává v kódu i ve výstupu jen jako `null_legacy` /
`null_star_legacy`, pro srovnatelnost s původním během.
**Nesmí se prohlašovat za novou korektní kalibraci.**
Necentrované ΔLL se zachovává pro reprodukční bránu (§3.4
Dodatku A) beze změny.

**Dopad na brány:** V1' (§3.1 Dodatku A) a V1b' (§3.2) používají
p95 nové společné nuly\* místo průměru p95 foldů. Prahy 0,02
(V1'/V1b') a 0,01 (V2') se nemění.

## 2. Skutečně měnitelná varianta V a degenerovaná poziční nula

**Nález Dáši (bod 2):** v `permutable_group_stats` není velikost
skupiny ≥ 2 totéž co alespoň dvě odlišné hodnoty V. U čistě poziční
injekce P+_poz je V determinována POS, takže uvnitř (B, folio, POS)
mohou být i početné zcela konstantní skupiny; žádná permutace
v nich nezmění V. Dosud mohlo být `funkcni` True i při
`degenerovana_nula`.

**Pravidlo (Dodatek A.1):** vedle smluveného počtu skupin
velikosti ≥ 2 se pro prostý i poziční klíč eviduje počet skupin
s alespoň dvěma různými hodnotami V (`n_skupin_s_2_ruznych_V`),
počet párů v nich (`n_paru_v_skupinach_s_2_ruznych_V`) a jejich
podíl (`podil_paru_s_2_ruznych_V`). Součty přes foldy se sčítají
stejně jako dosavadní počty (foldy mají disjunktní folia).

**Degenerovaná nula:** poziční nula je degenerovaná, právě když
podíl párů v permutovatelných skupinách pro poziční klíč je
pod 0,05 **nebo** podíl párů ve skupinách s alespoň dvěma různými
V pro poziční klíč je pod 0,05. Degenerovaná nula se jasně označí
jako **slabá (degenerovaná nula)** — kontrola bez rozlišovací
schopnosti — a **není úspěšným vyloučením pozičního vysvětlení (E)**.

**Funkčnost poziční kontroly:** poziční kontrola je funkční,
právě když |ΔLL\*_pos(P+_poz)| ≤ 0,01 **a zároveň** poziční nula
není degenerovaná. Je-li nula degenerovaná, je `funkcni` False
i tehdy, když nerovnost platí. Pravidlo §6 Dodatku A se tímto
zpřesňuje; práh 0,01 se nemění a poziční kontrola nadále není
bránou validace ani budoucího verdiktu.

## 3. Reprodukovatelnost F120 a reprodukční brána

**Nález Dáši (bod 3):** `f120_pairs` používá `hash(ref) % 100000`.
Python hash textu je obvykle mezi procesy solený a ořez může
sloučit různé bloky. Seed NumPy sám o sobě proto nezaručuje
stejnou identitu/pořadí bloků ani shodné bootstrapové replikace.

**Pravidlo (Dodatek A.1):** `fnum` bloku F120 je pořadové číslo
bloku v souboru `F120_dipl.txt` (deterministické pořadí načtení),
ne hash reference. Jedinečnost referencí bloků se kontroluje
předem (opakovaná reference = chyba běhu). Ověří se unikátnost
a reprodukce počtů i bodového ΔLL pro N4/N6 při opakovaném běhu
v jiném procesu (součást reprodukční kontroly §3.4 Dodatku A:
počty párů a bloků F120 se uvádějí ve výstupu).

**Reprodukční brána:** `repro_ok` vyžaduje výslovně přítomnost
všech povinných hodnot s `ok=True`. Chybějící hodnota (`ok=None`)
se **nevynechává** — bránu shodí a verdikt validace je
NEVALIDOVÁNO s důvodem „reprodukce selhala". Povinné hodnoty:
P+_rep, P+_rep_pos, N1, N2, N2_pos, N3, N3_pos, N4, N4_pos
(jako dosud, §3.4 Dodatku A).

## 4. Co se nemění

- Prahy V1' (0,02), V1b' (0,02) a V2' (0,01), seedy (§4 Dodatku A),
  19 kalibračních folií, 2 000 permutací, 1 000 bootstrapových
  převzorkování — beze změny.
- 80 hodnoticích folií se v tomto běhu nepočítá vůbec; jejich
  trojice se ani neověřují (jen celkové a kalibrační počty
  jako kontrola integrity dat, §7/§8 Dodatku A).
- `main_original()` zůstává v souboru pro referenci a nespouští se;
  `main()` je pouze validace na kontrolách.
- Původní verdikt testu kódů úkonů **NEROZHODNUTO** (19.–20. 12. 2026)
  zůstává v platnosti beze změny.
- Validace se spustí výhradně na kontrolách až po kontrole
  tohoto dodatku týmem a po samostatném schválení Standou.

## 5. Soubory a hashe

Skript `test_kody_ukonu_dodatekA.py` byl aktualizován pouze
v bodech §1–§3 tohoto dodatku; ostatní kód je totožný se zamčeným
znením Dodatku A (commit 4528f865). Hashe SHA-256 (spočítáno
21. 12. 2026 před nahráním do repozitáře):

- `test_kody_ukonu_dodatekA.py`: d61c4e1b10ae8adfabd11cf214d937cfef1364d62453327a086b84dab1f01430

Hash tohoto souboru kritérií je uveden v oznamovacím komentáři
v #18 (soubor nemůže obsahovat vlastní hash).

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.
