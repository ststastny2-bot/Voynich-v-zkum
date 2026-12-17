# Kritéria testu hypotézy padělku Voynichova rukopisu

- Datum: 17. 12. 2026, před jakýmkoli výpočtem.
- Stav: NÁVRH — ke schválení Standou a k připomínkám týmu;
  výpočet neběží.
- Podnět: Stanislav, 17. 12. 2026 — paralela se Zelenohorským
  rukopisem: padělek z 19. století napsaný na starém pergamenu.
  Radiokarbon datuje pergamen, ne psaní.
- Navazuje na: kartu 15 katalogu (O'Neil: rukopis je podle autora
  padělek z 20. století), kritéria O'Neilova testu
  (`test-oneil-kriteria.md`, bod 2 — padělek se netestoval),
  protokol testu české větve v issue #11 (H0/H1/H2 — vymezení
  v § 1).

## 1. Znění hypotézy

„Padělek" není jedna hypotéza. Test rozlišuje tři varianty:

- **Varianta (a) — padělek 20. století:** Celý rukopis vyrobil
  ve 20. století (podle O'Neila Wilfrid Voynich, 1908–1912)
  na starém pergamenu, aby ho prodal jako středověký rukopis.
  Zdroj tvrzení: T. E. O'Neil, „A logical explanation of the
  Voynich Manuscript" (též „The Forger and the Star"), Zenodo
  21711172, 30. 7. 2026, v3. Status: **neprokázané tvrzení
  jednoho autora, ne doložený fakt.**
- **Varianta (b) — dobový padělek 15.–16. století:** Rukopis
  vyrobil někdo v 15. nebo 16. století jako podvrh staršího
  nebo vzácného díla (například pro prodej sběrateli).
  Konkrétní osoba (například Hořčický) je jen dílčí případ
  této varianty, ne varianta sama.
- **Varianta (c) — částečný padělek:** Rukopis je z větší části
  pravý, ale některé části (jednotlivá folia, přípisy, část
  textu) byly připsány nebo podvrženy později.

**H0 (nulová hypotéza):** Rukopis vznikl v době, do které se
hlásí jeho materiál a obsah (počátek 15. století), jako pravý
rukopis — ať už v neznámém jazyce, v šifře, nebo jako jiný
dobový text. Text nebyl vyroben generovací procedurou bez
jazykového obsahu.

**Co tento test může řešit a co ne:**

- Z transkripcí lze testovat, zda text nese stopy generování
  bez jazykového obsahu (§ 3, větev A). To je **nutná, nikoli
  postačující** podmínka padělku: generovaně vypadající text
  může být i pravá šifra, glossolalie nebo umělý jazyk.
  Samotná statistika proto padělek nikdy nedokazuje (§ 7).
- Datování psaní (proti datování pergamenu) lze rozhodnout jen
  fyzickým zkoumáním (§ 5, větev B). Tým tato data dnes nemá.
- Test **nepředpokládá žádný jazyk ani počet písařů** a
  **neurčuje autora**. Autorství není padělek: i kdyby text
  napsal Hořčický, mohl to být pravý šifrovaný text, ne podvrh.

**Vymezení proti protokolu #11 (česká větev):** Protokol #11
testuje, zda je hlavní text staročeština z počátku 15. století
(H0), pozdější dopisování (H1), nebo zda hlavní text vytvořil
Hořčický (H2) — a to klasifikací období podle českých korpusů.
Tento test nic z toho nepřepisuje a neopakuje: (1) varianta (a)
je zcela mimo rozsah #11; (2) generovanost textu (§ 3) je jiná
otázka než období jazyka — text může být dobově český a přitom
generovaný, nebo generovaný a přitom nedatovatelný; (3) varianta
(c) se tu testuje skenem odlehlých folií (§ 3, P4), ne
klasifikací; (4) fyzická větev (§ 5) v #11 není. Výsledky obou
testů se vyhodnocují nezávisle: podpora H2 v #11 by byla
v souladu s variantou (b), ale sama o sobě by padělek
nedokazovala; podpora generovanosti zde by H2 v #11 ani
nepodporovala, ani nevyvracela.

## 2. Co je už známo (doložená fakta, ne hypotézy)

- **Radiokarbon pergamenu: 1404–1438** (University of Arizona,
  2009). Datuje kůži, ne inkoust. Padělek na starém pergamenu
  radiokarbon **nevylučuje ani nepotvrzuje**.
- **Dokumentovaná provenience:** Existence rukopisu je doložena
  v 17. století — dopis Jana Marka Marciho Athanasiu Kircherovi
  z roku 1666; podle téhož dopisu rukopis dříve patřil
  Rudolfu II. Varianta (a) — výroba 1908–1912 — je proto
  v rozporu s doloženou proveniencí a vyžadovala by dodatečné
  tvrzení, že se dopisy ze 17. století týkají jiného předmětu.
  Důkazní břemeno tohoto dodatečného tvrzení nese ten, kdo
  variantu (a) zastává.
- **Inkousty (McCrone):** Chemická identita inkoustů v rukopisu
  je doložený fakt. Není to důkaz pro ani proti padělku:
  shodný inkoust je slučitelný jak s jedním středověkým písařem,
  tak s jedním padělatelem. Žádná čísla ani výsledky moderních
  analýz inkoustu tým nemá — co není doložené, je v tomto
  dokumentu vedeno jako nezjištěné (§ 5).
- **Generátor G1lr reprodukuje voynichovský otisk:** Slovní
  bigram s resetem na začátku řádku reprodukuje celý statistický
  otisk voynichovského textu (souhrn pěti korpusů, 17. 12. 2026).
  To je doložený fakt o statistikách, ne důkaz generování:
  stejný otisk může mít i přirozený jazyk s rozepsanými
  zkratkami (Cgm 38).
- **Anomálie folia 51:** Folio 51 je jediné folio, kde markery
  Currier A/B ukazují opačně než oba literární zdroje
  (`kontrola-dat.md`). Je to doložená anomálie, ne nový objev —
  při skenu odlehlých folií (§ 3, P4) se s ní počítá jako
  s předem známou.
- **Zelenohorský rukopis (poučení, ne důkaz):** Text z 19.
  století na starém pergamenu. Poučení pro tento test: datování
  materiálu nedatuje psaní; padělek se odhaluje kombinací
  materiálového zkoumání a textové kritiky, ne jedním z nich.
- **O'Neilův test (17. 12. 2026, verdikt Nerozhodnuto)**
  o hypotéze padělku nerozhodl — dekodér Glossolalia o ní
  nerozhoduje a padělek byl v kritériích výslovně veden jako
  netestovaný bod.

## 3. Testovatelné předpovědi (větev A — z transkripcí)

Primární vstup: řádky typu P, vyčištěné podle pravidel R1–R4
z testu rodiny koncovek y (stejná pravidla jako v testu hypotézy
ohně, § 4). Obě transkripce ZL3b i IT2a.

- **P1 (hlavní — generovanost):** Voynichovský text je
  statisticky blíže textům vygenerovaným jednoduchou procedurou
  než přirozeným historickým textům. Měří se otiskovým vektorem
  (§ 4, § 7): podíl typů (type-token ratio na vzorcích pevné
  délky), podíl hapax legomen, podmíněná entropie slovních
  bigramů H(w2|w1), průměrná délka slova a její směrodatná
  odchylka, podíl deseti nejčastějších tokenů, míra vazby
  konec řádku → začátek dalšího řádku. Předpověď H1: vzdálenost
  Voynicha od generovaných kontrol je menší než vzdálenost od
  přirozených kontrol. Předpověď H0: naopak.
- **P2 (rovnoměrnost napříč rukopisem):** Padělatel generující
  text nemá tématickou variaci přirozeného textu. Podíl rozptylu
  statistik mezi sekcemi na celkovém rozptylu (napříč folii) je
  u Voynicha nižší než u přirozených kontrol. Sekundární
  předpověď — verdikt neblokuje, ale musí být hlášena.
- **P3 (opakování celých frází):** Ruční generování často
  recykluje celé kusy textu. Počet přesně se opakujících
  n-gramů (n ≥ 4 tokeny) na 10 000 tokenů je u Voynicha vyšší
  než u přirozených kontrol. Sekundární předpověď.
- **P4 (odlehhlá folia — varianta (c)):** Slepý sken všech folií
  podle předem daného pravidla (§ 4): folia, která jsou odlehlá
  na složeném markeru (četnost qo-, četnost -dy, průměrná délka
  slova), se hlásí i s příslušností ke složkám (quire).
  Předpověď varianty (c): odlehlá folia tvoří souvislou skupinu
  (tatáž složka nebo sousední folia). Rozptýlené jednotlivé
  odlehlé folia variantu (c) nepodporují. Folio 51 se hlásí
  zvlášť jako předem známá anomálie (§ 2), ne jako nový nález.
- **P5 (anachronismy):** Kandidáti na anachronismus se sestaví
  PŘED výpočtem výhradně z publikované literatury, každý
  s přesnou citací (dílo, strana) a datem, od kterého je prvek
  doložen. Anachronismem se rozumí jen prvek doloženě pozdější
  než 1438 (pro varianty (a) a (b)). Kandidát bez přesné citace
  se nepočítá. Nalezení potvrzeného anachronismu je druhou
  nezávislou linií pro verdikt o padělku (§ 7); nenalezení
  žádného anachronismu není důkazem pravosti.

## 4. Pravidla počítání

- **Vstup (primární):** jen řádky typu P, vyčištěné podle R1–R4
  (viz test hypotézy ohně, § 4). Citlivostní varianta: všechny
  řádky bez ohledu na typ.
- **Přirozené kontroly:** šest historických korpusů
  (`data-historicke/`: F001, F002, F008, F019, F120, F292),
  diplomatická vrstva jako primární, modernizovaná vrstva jako
  citlivostní varianta. Každý korpus se bere jako jeden celek;
  jeho vnitřní členění na folia/strany se použije pro P2.
- **Generované kontroly:** (1) G1lr — slovní bigram s resetem na
  začátku řádku, recept podle `srovnani-rozsirene.md`;
  (2) zamíchaná kontrola — slova Voynicha náhodně přeuspořádaná
  uvnitř řádků (zachovává slovník a délky řádků, ruší pořadí).
  Recept generátoru se před výpočtem zmrazí a zveřejní (stejný
  postup jako uzamčení nulové procedury v dodatku č. 5 testu
  rodiny y); parametry generátoru se nesmí ladit podle výsledku.
- **Otiskový vektor (§ 3, P1):** šest složek uvedených v P1,
  každá standardizovaná průměrem a směrodatnou odchylkou
  přes přirozené kontroly. Vzdálenost je euklidovská
  v tomto standardizovaném prostoru.
- **Sken odlehlých folií (P4):** pro každé folio se spočítá
  složený marker ze tří složek (četnost qo-, četnost -dy,
  průměrná délka slova), standardizovaných mediánem a MAD
  přes všechna folia. Odlehlé je folio s |marker| > 3.
  Pravidlo je pevné před výpočtem; seznam odlehlých folií
  se hlásí pro obě transkripce zvlášť.
- **Held-out folia:** folia se předem rozdělí na poloviny A/B
  (sudá/lichá čísla folií). Směr primární metriky (§ 7) se
  ověří na polovině B.
- **Obě transkripce:** ZL3b i IT2a. Neshoda verdiktů mezi
  přepisy znamená NEROZHODNUTO (§ 7).

## 5. Fyzická větev (větev B — vyžaduje data, která tým nemá)

Tato větev se z transkripcí spočítat nedá. Je zapsána proto, aby
bylo předem jasné, co by padělek rozhodlo, a aby se statistický
výsledek větve A nezaměňoval za důkaz padělku.

- **Co by bylo potřeba získat:** (1) moderní analýza inkoustu
  (např. XRF, Raman, FTIR) na více foliích z různých sekcí;
  (2) multispektrální snímkování celého rukopisu;
  (3) analýza pergamenu (druh kůže, úprava, stopy moderního
  ošetření); (4) kodikologické přezkoumání (struktura složek,
  linkování, stopy po odstraněných foliích).
- **Kdo by to musel udělat:** držitel rukopisu (Beinecke Library,
  Yale) ve spolupráci se specializovanou laboratoří. Tým k těmto
  datům dnes nemá přístup a nic z nich si nevymýšlí.
- **Co by podpořilo variantu (a):** moderní syntetický pigment
  nebo pojivo, stopy umělého stárnutí, moderní úprava pergamenu.
- **Co by vyvrátilo variantu (a):** dobově odpovídající železo-
  gallový inkoust a pergamen bez stop moderního zásahu na všech
  zkoumaných foliích.
- **Co by podpořilo variantu (b):** inkoust dobově odpovídající
  15.–16. století, ale prokazatelně mladší než pergamen —
  fyzikálně obtížně prokazatelné; dokumentuje se jako omezení,
  ne jako slib.
- **Co by podpořilo variantu (c):** odlišný inkoust nebo pergamen
  mezi částmi rukopisu, shodný s odlehlými folii z P4.
- **Současný stav větve B:** nezjištěno. Jediný doložený fakt je
  chemická identita inkoustů (McCrone, § 2) — ta sama o sobě
  nerozhoduje nic.

## 6. Kontrolní srovnání

- **Přirozené kontroly:** šest historických korpusů (§ 4).
  Stejný otiskový vektor a stejná pravidla počítání jako
  pro Voynicha.
- **Generované kontroly:** G1lr a zamíchaná kontrola (§ 4).
- **Held-out poloviny:** A/B podle sudých/lichých folií (§ 4).
- **Kalibrace postupu:** před verdiktem se ověří, že postup
  správně zařadí čerstvě vygenerované texty G1lr jako
  generované a held-out přirozené korpusy jako přirozené.
  Není-li úspěšnost na těchto známých případech aspoň 80 %,
  je verdikt **NEROZHODNUTO bez ohledu na naměřené D**
  (postup neumí rozlišit to, co má testovat).

## 7. Primární metrika, nulová procedura, kalibrace, prahy

- **Primární metrika (větev A):** D = d(Voynich, generované
  kontroly) − d(Voynich, přirozené kontroly), kde d je
  euklidovská vzdálenost na standardizovaném otiskovém vektoru
  (§ 4). D < 0 znamená blíže generovaným textům, D > 0 blíže
  přirozeným textům. Standardizovaná podoba D_z = D / SD_perm,
  kde SD_perm je směrodatná odchylka D při permutaci.
- **Nulová procedura (primární):** permutace označení kontrol
  (generovaná / přirozená) mezi kontrolními texty; 2 000
  permutací, seed 42. p = podíl permutací s |D| ≥ pozorované |D|.
- **95% interval D:** bootstrap po foliích (1 000 převzorkování,
  seed 42), zvlášť pro každý přepis.
- **Prahy verdiktu, úroveň A (text):**
  - **GENEROVÁNO** vyžaduje VŠECHNY podmínky: (a) D_z < −2,5
    v obou přepisech; (b) permutační p < 0,01 v obou přepisech;
    (c) stejný směr D na held-out polovině B v obou přepisech;
    (d) kalibrace z § 6: úspěšnost na známých případech ≥ 80 %.
  - **PŘIROZENÝ JAZYK** vyžaduje VŠECHNY podmínky: (a) D_z > +2,5
    v obou přepisech; (b) permutační p < 0,01 v obou přepisech;
    (c) stejný směr D na held-out polovině B v obou přepisech;
    (d) kalibrace z § 6: úspěšnost ≥ 80 %.
  - **Jinak NEROZHODNUTO.** Neshoda verdiktů mezi přepisy
    znamená NEROZHODNUTO.
- **Prahy verdiktu, úroveň B (padělek):**
  - **PODPOŘENO** vyžaduje úroveň A = GENEROVÁNO **a zároveň**
    aspoň jednu nezávislou linii: potvrzený anachronismus (P5),
    nebo fyzický nález ve prospěch padělku (§ 5), nebo
    doložený dokument o výrobě podvrhu. Samotná úroveň A
    k PODPOŘENO nestačí.
  - **NEPODPOŘENO** (jako generovaný padělek, varianty (a) a (b)):
    úroveň A = PŘIROZENÝ JAZYK, žádný potvrzený anachronismus
    a fyzická data — pokud byla získána — dobově odpovídající.
    Varianta (c) a padělek v pravém jazyce nebo šifře tím
    zůstávají NEROZHODNUTO.
  - **Jinak NEROZHODNUTO.** Zejména: úroveň A = GENEROVÁNO bez
    druhé linie znamená pro padělek NEROZHODNUTO (nutná
    podmínka splněna, důkaz chybí).
- **Varianty zvlášť:** (a) je navíc v rozporu s doloženou
  proveniencí ze 17. století (§ 2) — i při úrovni A =
  GENEROVÁNO by varianta (a) vyžadovala vysvětlení provenience,
  než by mohla být označena za podpořenou. (c) se hodnotí
  podle P4 a větve B, ne podle primární metriky D.

## 8. Omezení

- **Statistika padělek nedokazuje.** I při úrovni A = GENEROVÁNO
  a verdiktu PODPOŘENO na úrovni B zůstává možnost, že text je
  pravá šifra, glossolalie nebo umělý jazyk — test rozlišuje
  „generovaný text" od „přirozeného jazyka", ne „padělek" od
  „pravého rukopisu". Verdikt PODPOŘENO znamená „data jsou
  v souladu s předpověďmi padělku", ne „padělek je prokázán".
- **Radiokarbon padělek na starém pergamenu nevylučuje ani
  nepotvrzuje** (§ 2). Stejně tak chemická identita inkoustů
  (McCrone) nerozhoduje nic.
- **G1lr je jen jeden generátor.** Skutečný padělatel mohl
  generovat jinak (opisování ze seznamu slov, ruční variace).
  Proto je druhou generovanou kontrolou zamíchaný text a proto
  je kalibrace v § 6 podmínkou verdiktu.
- **Anachronismy závisejí na literatuře.** Nenalezení
  anachronismu není důkazem pravosti; nalezení jednoho
  anachronismu samo o sobě nedokazuje, že celý rukopis je
  padělek (může jít o pozdější přípis — varianta (c)).
- **Fyzická větev je dnes nedostupná** (§ 5). Dokud se nezískají
  fyzická data, je nejsilnější dosažitelný verdikt o padělku
  NEROZHODNUTO s případně splněnou nutnou podmínkou (úroveň A).
- **Podskupiny, které nebyly předem stanovené, se označují jako
  průzkumné.** Žádná dodatečná úprava prahů po zjištění výsledku.

## 9. Stav a další kroky

- Návrh zapsán 17. 12. 2026; výpočet neběží.
- Další kroky v pořadí: (1) schválení těchto kritérií Standou
  a připomínky týmu; (2) zmrazení receptu generátoru G1lr a
  seznamu kandidátů na anachronismy (P5) před výpočtem;
  (3) nezávislá kontrola zmrazených podkladů; (4) teprve pak
  výpočet větve A podle těchto kritérií. Větev B (fyzická data)
  je samostatná a na výpočtu větve A nezávislá.
- Výstup: skript, výsledky s n/intervaly, zpráva s verdikty
  úrovně A i úrovně B podle § 7.
