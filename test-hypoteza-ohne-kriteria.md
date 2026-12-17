# Kritéria testu hypotézy ohně (e/ee/eee po „ch")

- Datum: 17. 12. 2026, před jakýmkoli výpočtem.
- Stav: NÁVRH — ke schválení Standou a k připomínkám týmu v issue #12;
  výpočet neběží.
- Podnět: blog Ancient Oracles, 16. 12. 2026; do issue #12 přidal Adam
  jako komentář 7794947704 (17. 12. 2026).
- Navazuje na: přepočet čísel z blogu na ZL3b/IT2a (17. 12. 2026) — jen
  kontrola čísel, ne verdikt o hypotéze.

## 1. Znění hypotézy

**H1 (hypotéza ohně):** Ve voynichovském textu značí počet po sobě
jdoucích „e" bezprostředně po „ch" sílu ohně: jedno „e" = nízký oheň,
dvojité „ee" = střední oheň, trojité „eee" = vysoký oheň. Zdroj:
blog Ancient Oracles (16. 12. 2026) s odkazem na Rosettiho (1555).
Status: **neprokázaná blogová hypotéza, ne doložený fakt.**

**H0 (nulová hypotéza):** Počet „e" po „ch" nenese informaci o ohni
ani o žádném jiném kontextu; je to pravopisná nebo fonetická varianta,
nezávislá na kontextu při daném slovním tvaru.

**Co test neřeší:**

- Zda Rosetti (1555) skutečně popisuje opakování písmen pro sílu ohně.
  To je ověření zdroje (§ 8), ne test na voynichovských datech.
- Zda je rukopis psán konkrétním jazykem; test předpokládá žádný jazyk.
- Poměr četností sám o sobě není důkazem významu (§ 2, § 8).

## 2. Co je už známo (přepočet čísel z blogu — jen kontrola, ne verdikt)

Blog tvrdí, že po „ch" je jedno „e" asi šestkrát častější než dvojité
(3 669 proti 621) a trojité je vzácné (21). Přepočet na obou
transkripcích (prosté pravidlo podřetězce na surovém textu):

| Přepis | che | chee | cheee | poměr e/ee |
|---|---|---|---|---|
| blog | 3 669 | 621 | 21 | 5,91 |
| ZL3b | 4 316 | 738 | 24 | 5,85 |
| IT2a | 4 262 | 733 | 22 | 5,81 |

- Absolutní čísla blogu se **nereprodukují** (blog má čísla nižší,
  nejspíš počítal na jiné verzi transkripce).
- Poměr jednoduché/dvojité zhruba **sedí** (~5,8 proti blogovým 5,91),
  takže „asi šestkrát častější" v datech platí.
- Tento přepočet není verdiktem o hypotéze ohně: poměr četností nic
  o ohni neříká. Test níže proto nestojí na poměru, ale na předpovědích
  o kontextech (§ 3).
- Přepočet používal prosté pravidlo podřetězce na surovém textu; test
  níže používá vyčištěné řádky typu P podle pravidel R1–R4 (§ 4),
  takže se jeho přesné počty mohou od přepočtu mírně lišit. To není
  rozpor — přepočet byl jen kontrolou blogových čísel.

## 3. Testovatelné předpovědi

Kontexty „ohně" se definují PŘEDEM a nezávisle na počtech v textu
(§ 5). Předpovědi H1:

- **P1 (hlavní):** Na foliích, jejichž ilustrace zobrazují oheň nebo
  vytápění, je podíl dlouhých tvarů (ee+eee) mezi výskyty ch+e vyšší
  než na foliích bez takového vyobrazení.
- **P2 (pořadí intenzity):** Podíl trojitého „eee" je na foliích
  s ohněm vyšší než na foliích bez ohně. Hodnotí se jen popisně —
  „eee" je vzácné (§ 8), takže z něj samotného silný závěr neplyne.
- **P3 (sekce):** Stejný směr rozdílu jako v P1 při dělení podle sekcí:
  farmaceutická a receptová část (kde je zahřívání a příprava tématem)
  proti ostatním sekcím. Sekundární, objektivnější kontext než
  klasifikace podle ilustrací.
- **P4 (falzifikovatelnost):** Délka „e" není plně určena slovním
  kmenem — tentýž kmen se vyskytuje s různými délkami „e" po „ch".
  Kdyby měl každý kmen právě jednu délku, byla by délka jen součástí
  slovního tvaru a „oheň" by se od lexikální identity nedal odlišit;
  test by pak nemohl H1 ani podpořit, ani vyvrátit (brána v § 7).
- **P5 (specificita):** Stejný rozdíl podle kontextu ohně se neobjeví
  po jiných souhláskách (sh, k, t). Objeví-li se, je jev obecnou
  vlastností opakovaného „e", ne kódem ohně po „ch".

## 4. Pravidla počítání

- **Vstup (primární):** jen řádky typu P (próza), vyčištěné podle
  pravidel R1–R4 z testu rodiny koncovek y: čitelný obsah ligatur
  `{...}` se zachová jako písmena slova (R1), řádky jiných typů než P
  nevstupují (R2), `<->` a `<~>` jsou bariéra (R3), token obsahující
  kód `@nnn;` je bariérový slot (R4). Citlivostní varianta: všechny
  řádky bez ohledu na typ.
- **Výskyt (primární):** maximální běh „e" bezprostředně po „ch"
  kdekoli uvnitř tokenu; kategorie 1, 2, 3 a 4+ (běh 4 a více „e" se
  eviduje zvlášť a do primárního testu nevstupuje). Citlivostní
  varianta: jen „ch" na začátku tokenu.
- **Hranice řádků:** žádný výskyt přes hranici řádku — „ch" na konci
  řádku a „e" na začátku dalšího se nepočítá. Tokeny se určují až po
  vyčištění podle R1–R4.
- **Kmen (pro P4):** token, v němž se maximální běh „e" po „ch"
  nahradí zástupným znakem E (např. „cheedy" i „cheeedy" mají kmen
  „chEdy"). Dva výskyty patří témuž kmeni, právě když se jejich kmeny
  shodují.
- **Obě transkripce:** ZL3b i IT2a (`data/ZL3b-n.txt`,
  `data/IT2a-n.txt`). Primární výsledek musí platit v obou; neshoda
  verdiktů mezi přepisy znamená NEROZHODNUTO (§ 7).

## 5. Kontexty „ohně" — klasifikace předem

- Seznam folií s vyobrazením ohně se sestaví **pouze z ilustrací**
  (otevřený plamen, nádoba nad ohněm, pec nebo výheň, topné zařízení)
  — bez pohledu na počty v textu — a **před výpočtem se zmrazí**
  (zapíše se do repozitáře a jako dodatek k tomuto dokumentu).
- Tři kategorie: „oheň jasný", „oheň nejasný" (z primárního testu
  vyřazeno, jen citlivostní varianta), „bez ohně".
- Seznam před výpočtem nezávisle zkontroluje Karel nebo Dáša;
  případné rozpory se vyřeší přesunem sporného folia do kategorie
  „oheň nejasný".
- Sekce pro P3 a pro stratifikaci permutace (§ 7): rozdělení podle
  sekcí používané v projektu, stejné jako v testu rodiny koncovek y.

## 6. Kontrolní srovnání

- **Jiné souhlásky:** sh, k, t — stejná pravidla počítání (§ 4) a
  stejné kontexty ohně (§ 5), stejná metrika Δ (§ 7). Slouží
  specificitě (P5).
- **Held-out poloviny:** folia se předem rozdělí na poloviny A/B
  (sudá/lichá čísla folií uvnitř každé skupiny „oheň jasný" a
  „bez ohně"). Směr efektu naměřený na všech foliích se ověří na
  polovině B. Rozdělení se zapíše před výpočtem spolu se seznamem
  folií (§ 5).
- **Brána falzifikovatelnosti (P4):** viz podmínka (e) v § 7.

## 7. Primární metrika, nulová procedura, kalibrace, prahy

- **Primární metrika:** Δ = p_oheň(ee+eee) − p_bez(ee+eee), kde p je
  podíl dlouhých tvarů (ee+eee) mezi všemi výskyty ch+e na řádcích
  typu P. Sekundární: Δ_eee (jen pro eee) a poměr šancí.
- **Nulová procedura (primární):** permutace označení folií
  („oheň jasný" / „bez ohně") **uvnitř sekcí** (stratifikováno podle
  sekce — vyobrazení ohně se totiž soustřeďuje v některých sekcích
  a nestratifikovaná permutace by míchala sekci s ohněm). Jednotkou
  permutace je folio (řádky uvnitř folia nejsou nezávislé).
  2 000 permutací, seed 42. p = podíl permutací s |Δ| ≥ pozorované
  |Δ|.
- **95% interval Δ:** bootstrap po foliích (1 000 převzorkování,
  seed 42), zvlášť pro každý přepis.
- **Kalibrace (MDE):** před verdiktem se simulací se známým vloženým
  Δ a stejnou nulovou procedurou spočítá minimální detekovatelný
  efekt při cílové síle 80 %. Je-li MDE > 0,05, je verdikt
  **NEROZHODNUTO bez ohledu na pozorované Δ** (test je pro práh 0,05
  nedostatečně citlivý).
- **Prahy verdiktu** (platí pro rozlišení e vs. ee; o „eee" viz § 8):

  - **PODPOŘENO** vyžaduje VŠECHNY podmínky: (a) Δ > 0,05 v obou
    přepisech; (b) permutační p < 0,01 v obou přepisech; (c) stejný
    směr Δ na held-out polovině B v obou přepisech; (d) specificita:
    Δ_ch je větší než Δ u každé kontrolní souhlásky (sh, k, t)
    a žádná kontrola nemá p < 0,01 ve stejném směru; (e) brána P4:
    aspoň 100 výskytů ch+e patří kmenům vyskytujícím se s aspoň
    dvěma různými délkami „e" v obou přepisech; (f) MDE ≤ 0,05.
  - **NEPODPOŘENO:** celý 95% interval Δ leží v ±0,02 v obou
    přepisech a MDE ≤ 0,05.
  - **Jinak NEROZHODNUTO.** Neshoda verdiktů mezi přepisy znamená
    NEROZHODNUTO. Podmínka P2 (eee) je jen popisná a verdikt
    neblokuje.
- **Podskupiny, které nebyly předem stanovené, se označují jako
  průzkumné.** Žádná dodatečná úprava prahů po zjištění výsledku.

## 8. Omezení

- **Trojité „eee" je vzácné** (ZL3b 24, IT2a 22 výskytů). Test ve
  skutečnosti testuje rozlišení e vs. ee, ne tři stupně. I při
  verdiktu PODPOŘENO zůstává tvrzení „eee = vysoký oheň"
  neověřené — k němu by bylo potřeba mnohem více výskytů, než
  rukopis obsahuje.
- **Odkaz na Rosettiho není testem.** Před výpočtem se jako kontrola
  zdroje ověří, co Rosetti (1555) skutečně říká: které dílo, která
  strana, zda popisuje opakování písmen pro sílu ohně. Výsledek se
  zapíše do zprávy o testu; test na datech na něm nezávisí. Kdyby se
  ukázalo, že Rosetti nic takového netvrdí, oslabí to motivaci
  hypotézy, ne platnost testu.
- **Poměr četností (~5,8×) není důkazem významu** — říká jen, že
  jednoduché „e" je častější než dvojité.
- **Klasifikace folií podle ilustrací je zčásti subjektivní.**
  Řeší se třemi kategoriemi, vyřazením nejasných folií z primárního
  testu a nezávislou kontrolou seznamu (§ 5).
- **Korelace s kontextem ohně by sama o sobě nedokazovala, že „e"
  kóduje oheň.** Mohla by odrážet jinou vlastnost textu na těchto
  foliích (délku slov, písaře, téma). PODPOŘENO znamená „data jsou
  v souladu s předpovědí H1", ne „hypotéza je prokázaná".
- **Neexistuje vhodný historický kontrolní korpus** s vyznačenou
  silou ohně, proto se historická kontrola nepředepisuje; kontrolou
  jsou jiné souhlásky a folia bez ohně (§ 6).
- Seznam folií s ohněm a rozdělení A/B se sestavují až po schválení
  těchto kritérií — v tomto dokumentu zatím nejsou, aby nevznikly
  pod vlivem počtů v textu.

## 9. Stav a další kroky

- Návrh zapsán 17. 12. 2026; výpočet neběží.
- Další kroky v pořadí: (1) schválení těchto kritérií Standou
  a připomínky týmu v #12; (2) ověření Rosettiho odkazu (§ 8);
  (3) sestavení a zmrazení seznamu folií s ohněm a rozdělení A/B
  bez pohledu na text (§ 5, § 6); (4) nezávislá kontrola seznamu;
  (5) teprve pak výpočet podle těchto kritérií.
- Výstup: skript, výsledky s n/intervaly, zpráva s verdiktem
  PODPOŘENO / NEPODPOŘENO / NEROZHODNUTO podle § 7.
