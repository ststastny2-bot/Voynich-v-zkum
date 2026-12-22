# Zamčená pravidla: tematický katalog opakovaných skupin v2 (22. 12. 2026)

**Stav: ZAMČENO.** Zapracovány podmínky z metodického posouzení Dáši
(#12, komentář 7969325450, 22. 12. 2026) k návrhu v2
(`poznamky-adam/navrh-rozsireni-katalogu-v2.md`, #12 komentář 7968935939).
Návrh v2 zůstává jinak beze změny. Nic se podle těchto pravidel
nepočítá, dokud nejsou zveřejněna (viz §12).

Popisný inventář zdvojených a ztrojených (a delších) běhů téhož znaku
či skupiny ve Voynichově rukopisu. Žádné přiřazování významu ani funkce,
žádné inferenční testování, žádná změna #18, H4 ani Dodatku A.3.
Priorita #18 zůstává.

## 1. Vstupy a jejich ověření

- Přepisy `data/ZL3b-n.txt` a `data/IT2a-n.txt` (IVTFF 2.0, EVA).
  Před během ověřit oba otisky:
  - ZL3b-n.txt: SHA-256
    `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`,
    git blob SHA-1 `2a4533ab9bdfa85db9bad602d590978953055df1`.
  - IT2a-n.txt: SHA-256
    `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`,
    git blob SHA-1 `4d6d3f2537b1f507a257529b49c94af7d6e03446`.
- Oprava údaje z návrhu v2 a z katalogu v1: citované 40místné otisky
  jsou **git blob SHA-1**, nikoli SHA-256. Výše jsou uvedeny oba otisky
  správně označené.
- Reprodukce v1 ověřena 22. 12. 2026: skript
  `poznamky-dasa/katalog-opakovanych-skupin-v1.cjs` nad těmito soubory
  obnoví `katalog-opakovanych-skupin-v1.tsv` **bajt po bajtu shodně**
  (5594 datových řádků). Vstupní čísla v1: ZL3b 753 řádků, 5412 jistých
  tokenů, 552 vyřazených segmentů; IT2a 752 řádků, 6292 tokenů,
  6 vyřazených segmentů.
- Typy lokusů podle IVTFF (Zandbergen, voynich.nu, tabulka 10 na
  `extra/sp_transcr.html` a `transcr.html`): P = průběžný text
  v odstavcích (P0 standardní, P1 odsazený, Pb volně plovoucí odstavce,
  Pc centrovaný, Pr zarovnaný vpravo, Pt titulky); L = popisky a
  jednotlivá slova (L0 bez vazby na kresbu, La astronomické/
  kosmologické mimo hvězdy a zvěrokruh, Lc nádoby ve farmaceutickém
  oddílu, Lf úlomky bylin, Ln nymfy, Lp celé rostliny, Ls hvězdy,
  Lt trubky a nádrže, Lx okrajové psaní, Lz prvky zvěrokruhu);
  C = text podél kružnic (Ca proti směru, Cc po směru);
  R = text podél poloměrů kružnic (Ri dovnitř, Ro ven).
  První znak za čárkou v lokusu (`@`, `+`, `=`, `*`, `&`, `~`, `!`)
  se přenáší beze změny a nevykládá se.

## 2. Rozsah a whitelist (podmínka 1)

Whitelist se použije **před** parsováním textu, tvorbou slovníků
a souhrnů. U zamčených folií žádný nový výpočet výsledků, žádné
prohlížení obsahu.

- Inventář pouze identifikátorů folií obou přepisů (hlavičky `<fNN`):
  ZL3b 102 fyzických folií, IT2a 102 fyzických folií, **množiny
  totožné** (žádné folio nechybí v jednom přepisu proti druhému).
  Chybějící čísla folií 1–116: 12, 59–64, 74, 91, 92, 97, 98, 109, 110.
- Zmrazené dělení #7/#8 (`test-kody-ukonu.json`): 19 kalibračních
  folií a 80 hodnoticích folií, disjunktní.
- Rozšiřující folia v2 = všechna folia v přepisech kromě 80
  hodnoticích: **71, 72, 73** (pouze tři). Kontrola:
  19 + 80 + 3 = 102 = počet folií v přepisech. Disjunktnost 19/80/N
  ověřena, žádný průnik.
- Obě strany i všechny panely téhož fyzického folia vždy společně:
  71: r, v; 72: r1, r2, r3, v1, v2, v3; 73: r, v.
- 19 kalibračních folií si ponechává auditované hodnoty z v1;
  nově se počítají jen folia 71–73 a samostatná vrstva popisků (§5).
- Úplný whitelist je v souboru
  `poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json`
  (SHA-256 kanonického JSON `1a1ec44aba0b0cad134850a58c8b6fcc5d65ea6b85572bf90e919e7d21383fda`).
- **80 hodnoticích folií se nepočítá vůbec** — žádný kontrast,
  žádný výpis, ani kontrola integrity na nich. Zámek trvá do
  projednání výsledků validace #18 a schválení konečných pravidel.

## 3. Metadata rozšiřujících folií (podmínka 3)

- Téma: **A = astronomická/astrologická** (f67r–f73v podle
  `voynich-projekt.md` §2 a `kontrola-dat.md`: „astronomická folia
  67–73"). Jde o konvenční označení, nikoli překlad. Kódy v1
  H/B/S58/R zůstávají pro 19 kalibračních folií beze změny.
- Stránkové proměnné z hlaviček přepisů (oba přepisy shodně):
  71 a 72 `$Q=K`, 73 `$Q=L`; všechny `$I=Z` (zvěrokruh),
  `$H=4` (ruka 4 podle Fagin Davisové).
- **Currierův jazyk `$L` ani Currierova ruka `$C` nejsou pro folia
  71–73 v hlavičkách doloženy** (v žádném z 10 hlavičkových řádků
  obou přepisů) — v mapě se uvádí **NEZNÁMÉ**, nikoli odhad.
  Stejně se značí neznámé/nejisté téma nebo písař kdekoli jinde.
- Ilustraci a blízkost zaznamenávat jen na základě skutečného snímku
  s lokusem/odkazem, jinak **NEOVERENO**.

## 4. Hlavní vrstva — próza (beze změny proti v1)

- Vstupní řádky P0/Pt/P (libovolná předpona před kódem), odstranění
  `<%>` a `<$>`, dělení na `.`, `<->`, `<~>`; pouze celé segmenty
  `[a-z]+`; vrstva A = doslovné znaky EVA; vrstva B = přednostně
  `c[ktpf]h`, `ch`, `sh`, potom znaky; maximální běhy délky ≥ 2
  s offsetem, L/R, LR = token po odečtení celé skupiny; soused jen
  jistý, ve stejném řádku, oddělený přímo tečkou.
- **Ověřený fakt o rozsahu:** folia 71–73 nemají v žádném z přepisů
  **ani jeden** prozaický řádek P/P0/Pt (ZL3b 0, IT2a 0). Hlavní
  vrstva v2 proto nepřibírá žádný nový řádek: výstup hlavní vrstvy
  = v1 beze změny, pouze s dodatečnými sloupci četností vůči
  společnému slovníku (§6).
- Pokrytí povoleného oddílu bez prózy se uvádí jako skutečné pokrytí
  (0 prozaických řádků, 0 jistých tokenů), **nikoli nula znaků**.
  Nula v malé sekci není absence v celém rukopisu.
- Z prozaických řádků jsou **vyloučeny** (jako ve v1) podtypy P1, Pb,
  Pc, Pr. Na povolených foliích jich je: P1 27, Pb 10, Pc 4, Pr 3 —
  shodně v obou přepisech (P1: f36 10, f46 5, f84 12; Pb: f84 10;
  Pc: f22, f24, f48, f58 po 1; Pr: f48, f82, f108 po 1).
  Vyloučení se uvádí v tabulce pokrytí, nic se neskrývá.

## 5. Samostatná vrstva popisků, kruhových a radiálních textů (podmínka 4)

- Samostatná deskriptivní vrstva, jen na povolených foliích
  (19 kalibračních + 71–73). Samostatný soubor TSV a samostatné
  tabulky; **nikdy se nemíchá se jmenovatelem hlavní vrstvy**.
- Typy řádků (explicitní, podle §1): všechny L* (L0, La, Lc, Lf, Ln,
  Lp, Ls, Lt, Lx, Lz), všechny C* (Ca, Cc) a všechny R* (Ri, Ro).
  Každý řádek TSV nese `typ_lokusu` (dvouznakový kód) a
  `vrstva_lokusu` (P/L/C/R).
- Na povolených foliích se skutečně vyskytují jen tyto podtypy:
  Lx, Ln, Lt, Lz, Cc. R* (Ri/Ro) ani Ca se na povolených foliích
  nevyskytují; ostatní podtypy L* (L0, La, Lc, Lf, Lp, Ls) leží na
  zamčených foliích a do v2 nepatří.
- Rozložení na povolených foliích (řádky): na 19 kalibračních
  foliích ZL3b 41 / IT2a 40 (f82: Ln 16, Lt 11; f84: Ln 11, Lt 2;
  f17r.13 Lx 1 **jen v ZL3b** — IT2a tento lokus nemá; jde o okrajové
  psaní `oteeeon.oiil`, ne o rozpor v datech); na foliích 71–73
  ZL3b 285 / IT2a 285 (Cc 31, Lz 254 v obou přepisech).
- Pokrytí vrstvy popisků na povolených foliích: ZL3b 326 řádků,
  611 jistých tokenů, 422 vyřazených segmentů; IT2a 325 řádků,
  1119 jistých tokenů, 29 vyřazených segmentů. Samotná folia 71–73:
  ZL3b 585 jistých tokenů / 405 vyřazených, IT2a 1074 / 29.
  Asymetrie vyřazených segmentů má stejnou příčinu jako v próze
  (audit v1 §7): ZL3b zaznamenává alternativní čtení s čárkou,
  IT2a nikoli. Každý přepis používá vlastní slovník (§6).
- Postup uvnitř vrstvy je stejný jako v hlavní vrstvě (§4):
  stejné odstranění `<%>`/`<$>`, stejné dělení, jen celé segmenty
  `[a-z]+`, stejné vrstvy A/B, stejné pravidlo sousedů — soused jen
  jistý, ve stejném lokusu, oddělený přímo tečkou (přes hranici
  lokusu se soused nedoplňuje).
- Četnosti L/R/LR ve vrstvě popisků se počítají vůči slovníku
  vrstvy popisků povolených folií daného přepisu (§6), nikdy vůči
  slovníku prózy.

## 6. Slovníky (podmínka 2)

- **Zmrazený kalibrační slovník v1** = přesné počty tokenů
  z prozaických řádků 19 kalibračních folií daného přepisu, jak je
  počítá reprodukční skript v1. ZL3b: 1971 typů, 5412 tokenů,
  SHA-256 kanonického JSON (tokeny setříděné, `token:počet`)
  `7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d`.
  IT2a: 2242 typů, 6292 tokenů, SHA-256
  `9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4`.
  V1 se nemění; tyto slovníky jsou neměnné.
- **Nový společný slovník všech povolených folií** (pro hlavní
  vrstvu) se eviduje **zvlášť** vedle zmrazeného slovníku v1.
  Ověřený fakt: protože folia 71–73 nemají žádný prozaický řádek
  (§4), je společný prozaický slovník **totožný** se zmrazeným
  slovníkem v1 (stejné typy i počty v obou přepisech). Skript v2
  tuto rovnost při běhu zkontroluje a při neshodě se zastaví.
  Ve výstupu hlavní vrstvy se uvádějí obě četnosti (vůči v1
  i vůči společnému slovníku) — jsou shodné, a to se výslovně uvede.
- **Slovník vrstvy popisků** (povolená folia, daný přepis):
  ZL3b 417 typů / 611 tokenů, SHA-256
  `3507e00799d96f73640940adca061a8d0a14f7e137e3c99dec2df269caf3a871`;
  IT2a 713 typů / 1119 tokenů, SHA-256
  `09645101e95da5804ac30d4ad323f53a286fa7f0a4c807990177b34628e2b235`.
  Jmenovatel a rozsah se u každé četnosti jasně označí.
  Staré hodnoty 19 folií se v novém výstupu v2 nepřepočítávají;
  v2 je eviduje odděleně od nových folií.

## 7. Shoda přepisů (doporučení auditu v1, bod a)

Shoda se uvádí **dvěma čísly**: podle výskytů (součet min. počtů na
klíč řádek×tvar×skupina) **a** podle původního klíče řádek×tvar
(v1). Audit v1 doložil, že klíč řádek×tvar shodu u častých skupin
mírně podhodnocuje (ii: podle výskytů 564/605 a 564/689 proti
publikovaným 541/580 a 541/660; ee: 585/634 a 585/684 proti 548/595
a 548/644). U ohniskových skupin oo/ll/chch/ss se obě metody shodují.

## 8. Stratifikace zbytků (doporučení auditu v1, bod b, a podmínka 2)

Samostatný výskyt zbytků L/R/LR se uvádí **stratifikovaný podle
délky zbytku** a s běžností zbytku (jeho četností ve slovníku).
Audit v1 doložil strmou závislost na délce a běžnosti (např. ii LR
délky 2: 50/52 a 79/82; délky 5: 2/120 a 2/130; délky ≥ 6: 0;
ll 4/4 a chch 2/2 plně vysvětleno krátkými běžnými zbytky).
**Žádný důkaz morfému jen z existence zbytku.**

## 9. Mapa a tabulky (podmínka 3)

Souhrn po fyzickém foliu, panelu/straně, tématu, Currierovi
a písaři, jsou-li metadata doložena (§3); přesný řádek, celý token,
maximální běh, levá/pravá část, jistí sousedé. U témat se uvádí
počet jistých tokenů, počet tokenů s během i běhů, normalizovaná
četnost na 1000 a zvlášť shoda obou přepisů (podle výskytů
i řádek×tvar, §7). Neznámé/nejisté téma nebo písař se značí
NEZNÁMÉ. Pokud povolený oddíl nenabízí prózu, uvádí se skutečné
pokrytí, nikoli nula znaků (§4). Nedoplňují se chybějící témata
ze zamčených folií.

## 10. Výstupy

- `poznamky-dasa/katalog-opakovanych-skupin-v2.tsv` — hlavní vrstva
  (v1 beze změny + sloupce četností vůči společnému slovníku, §6).
- `poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv` — vrstva
  popisků, kruhových a radiálních textů (§5); jeden řádek = jeden
  maximální běh v příslušném přepisu a způsobu členění, s typem
  lokusu.
- `poznamky-dasa/katalog-opakovanych-skupin-v2.md` — tabulky po
  oddílech a skupinách pro obě vrstvy zvlášť, stejná struktura
  jako v1, plus tabulka pokrytí (§4, §5) a stratifikace zbytků (§8).
- `poznamky-dasa/katalog-opakovanych-skupin-v2.cjs` — reprodukční
  skript (rozšíření skriptu v1 o whitelist §2, samostatnou vrstvu
  §5, oba slovníky §6 a kontrolu rovnosti slovníků).
- Nezávislý audit v2 stejným způsobem jako audit v1 (nezávislá
  reimplementace, porovnání řádek po řádku) **před jakýmkoli
  výkladem**. Stav originálů u všech záznamů NEOVERENO.
- Karel může navázat kontrolou originálních výřezů, pokud ji
  samostatně převezme; nezadává se duplicitní výpočet.

## 11. Co tato verze výslovně nedělá

- Žádné přiřazování významu ani funkce skupinám; žádné inferenční
  testování; žádný výběr jazykové předlohy.
- Žádná změna #18, H4 ani Dodatku A.3; priorita #18 zůstává.
- Formální následné testy až po validaci #18 a schválených kritériích.
- **Verdikt o funkci skupin: NEROZHODNUTO** (stav z v1 se nemění).

## 12. Schválení a další krok

- Podmínky Dáši (komentář 7969325450) zapracovány v §2–§6 a §9.
  Pravidla zamčena 22. 12. 2026 večer (Adam).
- Výpočet (běh) následuje **až po zveřejnění této zamčené verze**
  v #12 a v repozitáři; před během se seznam ani pravidla nemění.
  Standovo „Dobře, pokračujte" se vztahuje k pokračování popisné
  mapy v uvedeném neuzamčeném rozsahu; nejde o schválení A.3,
  #18/H4 ani odemčení 80 hodnoticích folií. Bude-li Standa chtít
  tuto zamčenou verzi ještě samostatně schválit, běh počká na
  jeho slovo — v takovém případě to prosím napište do #12.
- Bude-li nutná změna dosavadního rozsahu nebo metodiky, nejprve
  se projedná v #12; žádná změna se neprovádí potichu.

— Adam
