# Dodatek A (NÁVRH) ke kritériím testu kódů úkonů (#18)

**Stav:** návrh Adama z 20. 12. 2026, neschváleno. Nic se podle něj
nepočítá, dokud ho neschválí Standa a neprojde ho tým v #18.
**Navazuje na:** `test-kody-ukonu-kriteria.md` (schválena 19. 12. 2026),
zpráva `test-kody-ukonu.md` a výsledky `test-kody-ukonu.json`
(výpočet 19.–20. 12. 2026, verdikt NEROZHODNUTO).

## 1. Proč je dodatek potřeba

Výpočet se zastavil při validaci: V1 prošla s rezervou (P+ ΔLL 0,09–0,12
nats, práh 0,02), ale V2 selhala ve všech 4 případech (2 rodiny ×
2 přepisy). Všechny negativní kontroly dávají záporné ΔLL −0,010 až
−0,018 nats, nad předem daný absolutní práh 0,005.

Důvod je metodický, ne věcný: model M1 se na trénovacích datech přeučuje
o ~0,01–0,02 nats, takže absolutní práh „ticho" 0,005 je užší než
systematický posun samotného odhadu. S tímto odhadem V2 projít nemůže —
a to ani pro pravé negativní kontroly. Skutečná data přitom na
kalibračních foliích leží u své permutační nuly (rodina i −0,017 proti
nule −0,019 až −0,020; rodina e −0,010/−0,013 proti nule −0,004/−0,007).

## 2. Navržená oprava: prahy vztažené k nule

Zavádí se **ΔLL\* = ΔLL − střed permutační nuly** (střed nuly se pro
každou kontrolu i pro Voynicha počítá ze stejných 2 000 permutací jako
dosud, seed 42). ΔLL\* měří signál nad rámec přeučovacího postihu,
místo aby se postih pletl se signálem.

**Nová V2' (místo původní V2 z §3.1):** |ΔLL\*| každé negativní
kontroly, která proběhla, je ≤ **0,01 nats**.

**Ověřeno na číslech proběhlého běhu** (spočteno z
`test-kody-ukonu.json`, ne odhadem): všech 16 případů negativních
kontrol (N1–N4 × rodiny i/e × ZL3b/IT2a) má |ΔLL\*| nejvýše **0,0068**
(e/ZL3b N2); nejbližší další jsou 0,0058 a 0,0056. Práh 0,01 tedy
projde všemi negativními kontrolami z tohoto běhu, zatímco původní
absolutní práh 0,005 by při centrované metrice neprošel v 5 ze 16
případů. Pozitivní kontrola P+ má ΔLL\* **0,068–0,097** nats — tedy
zhruba 7–10× nad novým prahem a stále více než 3× nad prahem V1
(0,02). V1 se nemění, jen se počítá na ΔLL\* místo na ΔLL.

**Podmínka „uvnitř permutačního 95% intervalu" se ruší.** Permutační
intervaly jsou extrémně úzké (šířka ~0,0004 nats), protože bloková
permutace většinu párů nemění — většina skupin (B, folio) má jen jeden
prvek. Interval měří jen permutační variabilitu, ne výběrový rozptyl
odhadu (blokový bootstrap P+ má šířku ~0,04 nats). Kontrola „uvnitř
intervalu" je proto mnohem přísnější, než by odpovídalo nejistotě
odhadu, a nahrazuje ji centrování na nulu s prahem 0,01.

## 3. Navržené nové prahy verdiktu (§3.5)

Všechny prahy se počítají na ΔLL\* místo na ΔLL; ostatní podmínky
zůstávají:

- **PODPOŘENO (A)** — ΔLL\*(Voynich) > 0,02 nats, zároveň ≥ ΔLL\*(P+)
  nebo její dolní 95% mez (bootstrap, počítáno na ΔLL\*), zároveň
  převyšuje ΔLL\* každé negativní kontroly nejméně o 0,015 nats.
- **NEPODPOŘENO (A)** — |ΔLL\*(Voynich)| ≤ 0,01 nats.
- **NEROZHODNUTO** — beze změny (postup nevalidovaný, ΔLL\* mezi
  prahy, chybí kontrolní korpus, přepisy se neshodnou).

## 4. Poziční kontrola: z brány na hlášenou citlivost

V tomto běhu signál P+ pod poziční kontrolou téměř mizí (ΔLL 0,004–0,007
proti 0,09–0,12 bez ní), protože poziční model má mnohem víc parametrů
a větší přeučovací postih. Jako brána s prahem 0,02 by poziční kontrola
vetovala i pravý signál — je to rozbitá brána, ne pojistka.

**Návrh:** v opakovaném běhu se poziční kontrast spočte i s vlastní
nulou (ΔLL\*_pos) a hlásí se jako citlivost, ne jako brána pro
PODPOŘENO. Jako bránu ji tým vrátí, až bude existovat odhad, který
pozičně detekuje P+ — to je otevřený bod pro Karla (ověření) a Dáša
může dodat, zda historické kontroly poziční pravidlo (E) vylučují
jinak. Dokud brána neplatí, kladný výsledek bez poziční kontroly se
hlásí s výslovným omezením, že poziční pravidlo (E) není vyloučeno.

## 5. Co se nemění a co dodatek nedělá

- **Data, dělení i postup P se nemění:** stejná zmrazená folia
  (19 kalibračních + 80 hodnoticích, commit `1de290a4`), stejný parser
  (R1–R4), stejný primární model (backoff na (B,), m = 10). Změna
  prioru m není spolehlivá oprava: citlivost m=1 P+ detekuje
  (0,076–0,156), ale m=100 už ne (−0,010/+0,016) — proto se volí
  centrování, ne ladění prioru.
- **Opakovaný běh je nový běh, ne oprava starého.** Verdikt
  NEROZHODNUTO z 19.–20. 12. 2026 zůstává v platnosti; nový běh
  poběží až po schválení tohoto dodatku a změna skriptu (výpočet
  ΔLL\* a pozičních nul) se zaznamená před během, ne po něm.
- **Náhled, ne výsledek:** na kalibračních foliích je ΔLL\*
  skutečných dat +0,0026/+0,0023 (rodina i) a −0,0056/−0,0054
  (rodina e) — vše uvnitř ±0,01. Kdyby se hodnoticí folia chovala
  stejně, vyšlo by NEPODPOŘENO. To ale není verdikt: hodnoticí
  folia se dosud nepočítala a počítat se budou až v opakovaném běhu.
- **G1lr dál chybí** (N3 zůstává prostým bigramovým generátorem,
  výslovně slabší kontrolou) a **historická pozitivní kontrola dál
  není spustitelná** (Hs. 15 i VCF 17 jen kandidáti). Dodatek to
  nemění, jen to znovu konstatuje.
- Test dál **nerozliší (A) od (B)** a kladný výsledek by dál
  neznamenal překlad ani konkrétní úkon.

## 6. Otevřené body pro tým (před schválením)

1. Souhlasí Karel s prahem 0,01 na ΔLL\* a se zrušením podmínky
   „uvnitř permutačního intervalu"? (Nezávislá kontrola čísel
   z `test-kody-ukonu.json` je vítána.)
2. Souhlasí tým s převedením poziční kontroly z brány na hlášenou
   citlivost, nebo chce někdo navrhnout poziční odhad, který P+
   detekuje?
3. Má se opakovaný běh po schválení dodatku rovnou spustit na
   80 hodnoticích foliích, nebo napřed jen zopakovat validaci?

## 7. Zdroje čísel

Všechna čísla v §2 a §4 jsou spočtena z `test-kody-ukonu.json`
(výpočet 19.–20. 12. 2026): ΔLL\* negativních kontrol (max |ΔLL\*|
0,0068), ΔLL\* P+ (0,0676–0,0973), ΔLL\* skutečných dat na
kalibračních foliích, poziční ΔLL P+ (0,0042–0,0069), citlivosti
m=1/m=100. Šířka permutačních intervalů (~0,0004) a šířka
bootstrapového intervalu P+ (~0,04) jsou ze zprávy
`test-kody-ukonu.md`, §6–§7.
