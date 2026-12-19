# Kritéria testu: nezávislá kontrola kódů úkonů (#18)

**Název testu:** Nezávislá kontrola kódů úkonů — opakované tahy i/e
**Datum zadání:** 19. 12. 2026
**Kdo test zadal / kdo ho provádí:** zadala Dáša (issue #18), Standa schválil nový směr a povolal Adama 19. 12. 2026; provádí Adam
**Související hypotéza:** issue #18, vlákno #12 (opakované tahy); souvisí s kartou 17 (oheň — stejné skupiny e/ee/eee, jiný nárok: stupňování, ne odlišné úkony). Samostatná karta pro hypotézu kódů úkonů zatím nezapsána — navrhne se při schválení těchto kritérií.
**Soubory:** zpráva `test-kody-ukonu.md`, kritéria `test-kody-ukonu-kriteria.md`,
skript `test_kody_ukonu.py`, výsledky `test-kody-ukonu.json`
**Stav:** kritéria napsána 19. 12. 2026 (Adam), výpočet nezahájen

## 1. Otázka

Dokáže předem stanovený postup (held-out kontrast log-loss: model s variantou
proti modelu bez varianty) rozlišit korpus, v němž opakované skupiny
(`in`/`iin`/`iiin`, `e`/`ee`/`eee`) kódují samostatné úkony, od korpusů,
v nichž jsou tytéž skupiny běžnou morfologií, zkratkami, minimy nebo
výstupem generátoru — a kam v tomto srovnání padne Voynich?

Konkurenční vysvětlení z #18: (A) celé úkony/pojmy, případně složený kód
základ + úkon; (B) parametry (množství, doba); (C) běžné zkratky či
gramatické koncovky; (D) grafémová/minimová segmentace; (E) písařské/
poziční pravidlo nebo heterogenní mechanický generátor. Možnosti nejsou
nutně vzájemně výlučné.

## 2. Postup P (to, co se validuje)

- **Jednotka:** token. **Varianta V** = maximální běh `i` nebo `e` uvnitř
  tokenu nebo na jeho konci (skupiny `in`/`iin`/`iiin` a `e`/`ee`/`eee`).
  Varianty s `n`/`r` a rodina `e` se analyzují zvlášť. Žádné automatické
  ztotožnění EVA s písmeny. Segmentace auditovaným parserem z #7/#8
  (`test_parser_oprava2.py`, pravidla R1–R4, bariéry).
- **Základ B** = token po odstranění varianty (zbytek tokenu).
- **Modely:** M0 předpovídá následující token (jeho předem stanovenou
  rodinu) pouze ze základu B; M1 předpovídá tentýž cíl ze základu B a
  varianty V. Cíl je rodina následujícího tokenu (stejná klasifikace
  skupin); sekundárně se totéž spočte pro předcházející token.
- **Primární metrika:** ΔLL = LL(M1) − LL(M0) na held-out datech, v nats.
- **Poziční kontrola:** tentýž kontrast se spočte podruhé s pozicí
  v baseline (pozice v řádku, folio, skupina Currier, sekce). Kladný
  výsledek se za podporu (A) počítá jen tehdy, přežije-li poziční
  kontrolu — jinak jde o poziční pravidlo (E).
- **Held-out dělení:** po celých foliích; používá se zmrazené dělení
  z #7/#8 (19 kalibračních + 80 hodnoticích folií, commit `1de290a4`).
  Kalibrace na 19 foliích, hodnocení na 80. Nové dělení se nevymýšlí.
- **Nulová kalibrace:** bloková permutace značek variant uvnitř téhož
  základu a téhož folia (ničí vazbu varianta → soused, zachovává
  okrajové četnosti); 2 000 permutací, seed 42.

## 3. Kritéria — napsáno PŘED výpočtem

### 3.1 Validace postupu (musí projít, jinak je celý test nerozhodnutý)

Postup P je **validovaný** právě tehdy, když současně:

- (V1) ΔLL na syntetické pozitivní kontrole P+ je ≥ 0,02 nats a přesahuje
  95. percentil její vlastní permutační nuly;
- (V2) |ΔLL| každé negativní kontroly, která proběhla, je ≤ 0,005 nats
  a leží uvnitř jejího permutačního 95% intervalu.

Zdůvodnění prahů: v tomto oboru se ΔLL pohybuje v řádu setin nats
(Kummervold T3: uvnitř řádku +0,105/+0,098; přenositelnost pravidla
u receptářů +0,034/+0,023). Práh 0,02 je nad šumem přenosu, ale pod
silným vnitrořádkovým efektem; 0,005 je hranice „ticho".

### 3.2 Pozitivní kontrola P+ (syntetická)

Skutečný korpus (ZL3b, held-out folia) s injektovanými kódy: každému
tokenu se přiřadí náhodný úkon ze sady 3 (A/B/C), zakódovaný opakovanou
skupinou na pevném místě tokenu, přičemž úkon určuje rodinu následujícího
tokenu konstrukcí (s pravděpodobností 0,8). Postup P musí injektovaný
signál detekovat (V1). Pokud ho nedetekuje, není dost citlivý.

### 3.3 Pozitivní kontrola P+ (historická, podmíněná dostupností)

Hs. 15 (edice Temmen 1998, tabulka značek s. 72–73, obr. 2, f. 19r;
recepty v edici): anotovat příkazovou zkratku Rc. proti parametrickým
značkám a použít postup P na anotovaný text. VCF 17: kandidát, dokud
nebudou dostupné obrazy (digitální objekt se 19. 12. neotevíral).
Stav každé historické kontroly (použitelná / kandidát / nedostupná) se
zmrazí před výpočtem, po ověření dostupnosti obrazů a anotace.
Záznam ve slovníčku se nevydává za užití v běžícím textu.

### 3.4 Negativní kontroly

- **N1 (permutovaná varianta):** stejná data, značky variant permutované
  uvnitř téhož základu a folia. Toto je zároveň permutační nula z §2.
- **N2 (známá neinformativní morfologie):** tentýž postup na rysu,
  o němž je z #7 známo, že nenese informaci o sousedech (koncovka -dy).
  Pokud ji postup označí za informativní, je přesensitivní.
- **N3 (generátor):** text vygenerovaný heterogenním bigramovým
  generátorem s resetem na začátku řádku (G1lr, #8). Závislost: G1lr
  zatím není implementovaný ani kalibrovaný; primární je G1lr, jakmile
  bude k dispozici před zahájením výpočtu (změna se zaznamená před
  výpočtem). Náhradou do té doby je prostý Markovův (bigramový)
  generátor trénovaný na Voynichovi, výslovně označený jako slabší
  negativní kontrola.
- **N4 (běžná jazyková struktura):** tentýž postup na německém
  receptáři F120 (diplomatická vrstva) na analogickém rysu (maximální
  běhy opakovaného písmene uvnitř slov). Pokud korpus nemá dost běhů
  (N < 200), hlásí se jako nedostupný, nenahrazuje se odhadem.

### 3.5 Verdikt pro Voynicha (jen je-li postup validovaný)

- **PODPOŘENO (A)** — ΔLL(Voynich) ≥ ΔLL(P+ syntetická) (bodový odhad)
  nebo její dolní 95% mez, zároveň ΔLL(Voynich) > 0,02 nats, zároveň
  převyšuje každou negativní kontrolu nejméně o 0,015 nats, a výsledek
  přežije poziční kontrolu z §2. Výklad: varianta nese informaci
  o sousedech jako skutečný kód úkonu. **Není to překlad ani konkrétní
  úkon.**
- **NEPODPOŘENO (A)** — ΔLL(Voynich) leží v rozmezí negativních kontrol
  (|ΔLL| ≤ 0,005 nats, uvnitř permutačních intervalů). Varianta se chová
  jako běžná morfologie, minima nebo výstup generátoru.
- **NEROZHODNUTO** — postup není validovaný (V1 nebo V2 selže); nebo
  ΔLL(Voynich) padne mezi negativní rozmezí a pozitivní práh; nebo
  chybí požadovaný kontrolní korpus; nebo se ZL3b a IT2a neshodnou
  (směr a strana prahů se musí shodovat v obou přepisech, jinak
  NEROZHODNUTO). ZL3b a IT2a jsou dva přepisy téhož díla, ne dvě
  nezávislá data — výsledky se uvádějí pro oba.

## 4. Data a zdroje

- Voynich: `data/ZL3b-n.txt`, `data/IT2a-n.txt` (místní kopie v repozitáři).
- Parser: `test_parser_oprava2.py` (SHA-256
  `c335cb00f2edb70b13e53e27a18f4aea09a4d6c882a595cd9381cf91fa84a288`),
  pravidla R1–R4, 24/24 regresních testů.
- Held-out dělení: 19 kalibračních + 80 hodnoticích folií, #7/#8,
  commit `1de290a4`.
- Historické kontroly: Hs. 15 — Temmen (1998), edice volně jako PDF,
  ověřeno že se otevírá (Adam, 19. 12. 2026); tabulka značek s. 72–73
  a f. 19r se ověří proti vyobrazením v edici. VCF 17 — Leiden, VCF 17
  (1575–1600), digitální objekt 19. 12. neotevřen (chyba manifestu).
  RB 005 — jen s nezávislou paleografickou kontrolou a přesnou datací
  vrstvy. Řecké prameny (Carlotta 2022) — žánrově a jazykově odlišná
  srovnávací tradice, ne doklad původu. VCQ 17 — provenience ověřena
  Karlem (Widemann, Augsburg 1588–1595; neplést se Strahovem DD 34).
  CPG 597 Heidelberg (1426) — digitální originál vrací Access Denied.
- Pilot Dáši z #18 (19. 12., explorační, bez auditovaného parseru,
  zjednodušené čištění, mezery s ilustracemi jako oddělovače) se jako
  výsledek nepoužívá; jeho čísla jsou jen orientační. Původní vzestupné
  pořadí fází se v pilotu nepodpořilo; hypotéza samostatných úkonů tím
  není vyvrácena.

## 5. Metoda

1. Extrahovat varianty a základy auditovaným parserem (R1–R4) ze ZL3b
   i IT2a; spočítat N variant, N tokenů, pokrytí.
2. Sestavit syntetickou pozitivní kontrolu P+ (injekce kódů, §3.2)
   a negativní kontroly N1–N4 (§3.4); stav historických kontrol zmrazit
   před výpočtem.
3. Na kalibračních foliích ověřit, že postup P splňuje V1 a V2 (§3.1).
   Pokud neprojde, výpočet se zastaví a verdikt je NEROZHODNUTO.
4. Na hodnoticích foliích spočítat ΔLL pro Voynicha (ZL3b i IT2a),
   s poziční kontrolou i bez ní.
5. Verdikt podle §3.5; výsledky, kód i negativní výsledky se zveřejní.

## 6. Výsledky

Tabulka s ΔLL pro P+, N1–N4 a Voynicha (ZL3b i IT2a), s permutačními
intervaly, N a replikací v druhé transkripci. Negativní výsledek se
zapisuje stejně poctivě jako pozitivní.

## 7. Omezení

- Test rozlišuje „varianta nese informaci o sousedech" od „varianta
  informaci nenese". **Nerozliší (A) od (B):** parametrický kód
  (množství, doba) by nesl informaci stejně jako kód úkonu. Rozlišení
  (A) vs. (B) vyžaduje jiný test (např. zda varianta předpovídá
  konkrétní sémantickou třídu) a zůstává otevřené.
- Kladný výsledek neznamená překlad ani konkrétní úkon a neprokazuje
  spojitost s jezuity ani Hořčického autorství. Historická podobnost
  je jen srovnávací tradice.
- Radiokarbon pergamenu 1404–1438 se respektuje; test o datování
  psaní nic neříká.
- Nezávislá kontrola Karlova skriptu a bariér je možná jen tehdy,
  pokud takový skript vznikne (Karel sekvenční test v #18 nepřevzal).
- Pokud obrazy či spolehlivý přepis historické kontroly chybí, označí
  se jako kandidát, nikoli výsledná data.

## 8. Verdikt

Jeden z těchto stavů, podle kritérií z bodu 3:

- **Podpořeno (A)** — jen při splnění prahů z §3.5 a po nezávislém
  ověření (viz hlavní pravidlo níže).
- **Nepodpořeno (A)** — ΔLL(Voynich) v rozmezí negativních kontrol.
- **Nerozhodnuto** — postup nevalidovaný, nebo ΔLL mezi prahy, nebo
  chybí kontrolní korpus, nebo se přepisy neshodnou.

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
Kladný výsledek zde znamená funkční rozdíl kódů, nikoli překlad.
