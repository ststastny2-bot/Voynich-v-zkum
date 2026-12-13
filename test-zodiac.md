# Test zvěrokruhu — všech 12 diagramů Marlandovým klíčem

**Datum:** 9. 12. 2026
**Navazuje na:** `test-marland.md` — tam základní klíč nedal crib `alaiiin → leone` ani pokrytí 93,7 %.
**Tento test:** Vezmi všech 12 zvěrokruhových diagramů z f70v–f73v, extrahuj všechny jejich štítky z EVA transkripce a dekóduj je stejným základním klíčem. Pokud je klíč správný, každý diagram by měl obsahovat své italské jméno znamení.

## Co je v transkripci „štítek“? — definice předem

V IVTFF (ZL3b, IT2a) mají zvěrokruhová folia tři typy lokusů:
- **@Cc** — kruhový text v prstencích (dlouhé věty, desítky tokenů na diagram)
- **@Lz / &Lz** — „nymph labels“ — krátké štítky u jednotlivých postaviček nymf v prstencích (1–2 slova na nymfu, ~30 na diagram)
- **@Ri** — radiální texty (krátká slova podél paprsků)

Marland v papíru nikdy neurčuje, který konkrétní lokus je „Leo label“. Píše jen: „The manuscript contains twelve zodiac illustrations, each with an accompanying text label“ a „The EVA transcription of that label is: alaiiin“.

Proto jsem testoval **všechny tři definice najednou** a hlásím všechny:
- A) Pouze @Lz štítky
- B) Všechny tokeny na zvěrokruhových foliích (@Lz + @Cc + @Ri)
- C) Konkrétní token `alaiiin`, který Marland cituje

## Znaky a folia — ověřeno z komentářů v ZL3b

Ruční odečet z komentářů za hlavičkou folia v ZL3b-n.txt:

| Diagram | Folio | Znak | Poznámka |
|---|---|---|---|
| 1 | f70v2 | Pisces (Ryby) | uprostřed dvě ryby, slovo „Mars“ latinkou |
| 2 | f70v1 | Aries (dark) (Beran, tmavý) | uprostřed „Abril“ latinkou |
| 3 | f71r | Aries (light) (Beran, světlý) | |
| 4 | f71v | Taurus (light) (Býk, světlý) | uprostřed „May“ latinkou |
| 5 | f72r1 | Taurus (dark) (Býk, tmavý) | |
| 6 | f72r2 | Gemini (Blíženci) | |
| 7 | f72r3 | Cancer (Rak) | |
| 8 | f72v3 | Leo (Lev) | |
| 9 | f72v2 | Virgo (Panna) | |
| 10 | f72v1 | Libra (Váhy) | |
| 11 | f73r | Scorpius (Štír) | |
| 12 | f73v | Sagittarius (Střelec) | |

**Důležité:** Je to 12 diagramů, ale jen **10 různých znamení**. Aries a Taurus jsou dvakrát (dark/light), Capricorn (Kozoroh) a Aquarius (Vodnář) chybí — folio 74 chybí. Tvrzení „twelve zodiac illustrations, each with a label“ tedy už v premise zjednodušuje realitu: není 12 různých jmen, je jich 10, a dvě z nich se opakují.

## Metodika

Skripty: `~/workspace/voynich/test_zodiac.py`, `~/workspace/voynich/test_zodiac2.py`
Data: ZL3b-n.txt (primární), IT2a-n.txt (replikace)
Dekodér: stejný základní Marlandův dekodér jako v `test_marland.py` (§3.1–3.3: onset `ch/sh→p, qo→qu, ol→lo, ot→to, ok→no, cth→co…`, root `l→e, n→e, ai→o, k→a, y→s, s→l…`, suffix `-dy→le, -y→-a`, `dy→le`, koncové `r→e`).
Seed náhodné kontroly: 11.

**Seznam cílových jmen — předem daný, před dekódováním:**
Moderní italština + latina / středověké varianty, aby Marland nemohl říct, že jsem použil špatnou formu:
`ariete, aries, toro, taurus, gemelli, gemini, cancro, cancer, leone, leo, vergine, virgo, bilancia, libra, scorpione, scorpio, scorpius, sagittario, sagittarius, capricorno, capricornus, acquario, aquarius, pesci, pisces, pesce`

**Očekávané jméno na diagramu:**
Pisces→`pesci/pisces`, Aries→`ariete/aries`, Taurus→`toro/taurus`, Gemini→`gemelli/gemini`, Cancer→`cancro/cancer`, Leo→`leone/leo`, Virgo→`vergine/virgo`, Libra→`bilancia/libra`, Scorpius→`scorpione/scorpio/scorpius`, Sagittarius→`sagittario/sagittarius`.

**Kontroly:**
1. Náhodný klíč: 100 pokusů, onset i root mapování náhodně permutována, stejný dekodér, stejný seznam jmen, stejné @Lz štítky.
2. Celý korpus: dekóduj všechny tokeny (38 817 v ZL3b, 37 759 v IT2a) stejným klíčem a spočítej, kolikrát vůbec vyjde nějaké jméno zvěrokruhu — a na jakém foliu.

**Předem dané kritérium úspěchu:**
Pokud je klíč správný, očekávané jméno by se mělo objevit alespoň na většině z 12 diagramů — minimálně na tom svém. Náhodná kontrola by měla dát ~0.

## Výsledky — ZL3b (primární)

Celkem na 12 diagramech: **347 @Lz štítků, 1 297 tokenů celkem.**

| Diagram | Folio | @Lz n | Všechny tokeny n | @Lz → jakékoli jméno | Všechny → jakékoli jméno | Všechny → OČEKÁVANÉ jméno |
|---|---|---|---|---|---|---|
| Pisces | f70v2 | 34 | 129 | 0 | 0 | 0 |
| Aries (dark) | f70v1 | 25 | 85 | 0 | 0 | 0 |
| Aries (light) | f71r | 17 | 89 | 0 | 0 | 0 |
| Taurus (light) | f71v | 22 | 99 | 0 | 0 | 0 |
| Taurus (dark) | f72r1 | 23 | 104 | 0 | 0 | 0 |
| Gemini | f72r2 | 31 | 113 | 0 | 0 | 0 |
| Cancer | f72r3 | 40 | 162 | 0 | 0 | 0 |
| Leo | f72v3 | 34 | 115 | 0 | 0 | 0 |
| Virgo | f72v2 | 31 | 106 | 0 | 0 | 0 |
| Libra | f72v1 | 30 | 102 | 0 | 0 | 0 |
| Scorpius | f73r | 30 | 95 | 0 | 0 | 0 |
| Sagittarius | f73v | 30 | 98 | 0 | 0 | 0 |
| **Celkem** | | **347** | **1 297** | **0** | **0** | **0 / 12** |

**Náhodná kontrola na @Lz (100 pokusů):** průměr **0,03** hitu, max **2**, reálný výsledek **0**. Reálný klíč je tedy **k nerozeznání od náhodného** na tomto testu.

## Výsledky — IT2a (replikace)

Celkem: **363 @Lz štítků, 1 299 tokenů.**

- @Lz → jakékoli jméno: **1 / 363**
- Všechny tokeny → jakékoli jméno: **1 / 1 299**
- Všechny → OČEKÁVANÉ jméno: **0 / 12 diagramů**

Jediný hit v IT2a: `oeaiin → leone`, lokus **f72r3.24**, tedy na foliu **Cancer**, ne Leo. Je to @Lz štítek nymfy v Cancer diagramu. Dekódování je přitom čisté (`o→l, e→e, ai→o, i→n, n→e = leone`), ale je na špatném foliu — stejně jako `alaiiin` a `dyaiin`.

Náhodná kontrola IT2a: průměr **0,07**, max **2**, reálný **1**. Opět k nerozeznání od náhody.

## Výsledky — celý korpus

Dekódováno všechny tokeny stejným klíčem:
- ZL3b, N = 38 817: tokeny dekódující se na jakékoli jméno zvěrokruhu: **2** — `dyaiin → leone` a `otara → toro`
- IT2a, N = 37 759: **3** — `oeaiin → leone`, `dyaiin → leone`, `otaray → toro`

Lokace těchto „hitů“:
- `dyaiin → leone`: **f105r.11**, sekce Recepty — ne Leo
- `otara → toro`: **f112v.42**, sekce Recepty — ne Taurus
- `oeaiin → leone`: **f72r3.24**, Cancer — ne Leo
- `alaiiin`: **f72r3.1**, Cancer, @Cc kruhový text — ne Leo, a v mém dekodéru navíc dává `oeonne`, ne `leone`

Žádné jiné jméno zvěrokruhu se v celém korpusu nevyskytuje ani jednou: `ariete 0, pesci 0, cancro 0, gemelli 0, vergine 0, bilancia 0, scorpione 0, sagittario 0, capricorno 0, acquario 0`.

## Konkrétně Leo — folio f72v3

Protože crib je o Lvu, uvádím celé f72v3 @Lz štítky s dekódováním (ZL3b):
`ocham → ?`, `orchey → lrcce`, `okam → ?`, `okey → noe`, `otcheody → toccelle`, `okyeeshy → ?`, `ofaiin → ?`, `okaly → noe`, `otly → toe`, `ofalals → ?`, `sheeos → peell`, `daiin → done`, `oteey → toee`, `chealpy → ?`, `okeeol → noeele`, `okaldy → noele`, `okeolyd → noelesd`, `choleey → pleee`, `oky → no`, `chy → pa`, `laly → eoe`, `oeedy → leele`, `odairan → ldoroe`, `okary → nora`, `oeesaiin → leelone`, `oteesed → toeeled`, `opal → ?`, `otaly → toe`, `yty → sta`, …

Ani jeden není `leone`. Nejblíže je `oeesaiin → leelone` — to je `leelone`, ne `leone`, a je to na Virgo foliu f72v2, ne na Leo.

`alaiiin` se na f72v (Leo, ve všech třech sub-foliích f72v3, f72v2, f72v1) **nevyskytuje vůbec**. `dyaiin` se tam také nevyskytuje vůbec.

## Závěr

**Zvěrokruhový test Marlandův klíč nepodporuje — v žádné z testovaných definic štítku.**

- 0 z 12 diagramů obsahuje své očekávané italské jméno (ZL3b).
- 0 z 347 @Lz štítků dekóduje na jakékoli jméno zvěrokruhu (ZL3b).
- 0 z 1 297 tokenů na zvěrokruhových foliích dekóduje na jakékoli jméno zvěrokruhu (ZL3b).
- Replikace IT2a: 1 hit z 363, ale na špatném foliu (Cancer místo Leo), a náhodná kontrola dává průměr 0,07 a max 2 — tedy 1 hit je v rámci náhody.
- V celém korpusu jsou jen 2–3 tokeny, které se dekódují na jméno zvěrokruhu, všechny na špatných foliích (Recepty, Cancer).

To je silnější výsledek než předchozí test pokrytí, protože:
1. Je to **předem daný, nezávislý test** — jména znamení jsou dána obrázky, ne klíčem.
2. Nezávisí na Marlandově vlastním slovníku ani na split pravidlech — stačí základní klíč a jeden token na diagram.
3. Náhodná kontrola je ~0, takže 0 není „těžký test, který náhodný klíč taky nedá“ — je to test, který by správný klíč měl dát snadno, a nedal ho.

**Co to neznamená:**
- Neznamená to, že rukopis není italsky. Znamená to, že **tento konkrétní klíč a tento konkrétní crib zvěrokruh nepotvrzují**.
- Neznamená to, že `alaiiin` nemůže být `leone` v plném Marlandově pipeline s jinými pravidly (např. `a→l` na začátku slova). Ale pak je to pravidlo, které není v §3, a crib není důkazem klíče v §3 — je to dodatečná hypotéza, která potřebuje nezávislé potvrzení na ostatních 11 diagramech. To potvrzení zde chybí.

**Co by klíč zachránilo:**
Kdyby se na 12 diagramech našlo alespoň, řekněme, 8 z 10 očekávaných jmen na správných foliích, s jasným lokusem (např. centrální slovo nebo první @Lz štítek). To se nestalo ani jednou.

## Omezení

1. Dekodér je zjednodušený core dekodér z předchozího testu. Plný pipeline se split pravidly by mohl některé tokeny rozsekat jinak a dát jiné výsledky. Ale split pravidla by musela systematicky vytvořit právě jména znamení na správných foliích — a to je test, který by šel udělat, až bude pipeline zveřejněn.
2. Sign mapping jsem odečetl z komentářů v ZL3b. Pokud by se ukázalo, že např. f72v3 není Leo, ale jiný znak, výsledek 0/12 by se mohl změnit. Ověřil jsem to ale i z nezávislých zdrojů (Takahashi / Adelaide: f72v3 = Leo, f72r3 = Cancer) — shoduje se.
3. Seznam cílových jmen zahrnuje moderní italštinu a latinu. Středověká benátština mohla mít jiné formy (např. `lion` místo `leone`?). Přidal jsem i latinské formy (`leo, taurus, cancer…`) a krátké formy. Ani ty se nevyskytly.
4. @Lz štítky jsou štítky nymf, ne nutně jména znamení. Je možné, že „label“ u Marlanda myslí centrální slovo nebo první slovo kruhového textu. Proto jsem testoval i všechny tokeny na foliu (@Cc + @Ri + @Lz) — výsledek je stejný: 0.
5. Nevymýšlel jsem chybějící data. Capricorn a Aquarius v rukopisu nejsou (folio 74 chybí) — nepočítal jsem je jako „chybějící hity“, jen jako chybějící diagramy. Jmenovatel je 12 diagramů / 10 znaků, výsledek je 0 v obou počítáních.

---
*Skripty: ~/workspace/voynich/test_zodiac.py, test_zodiac2.py; výsledky: ~/workspace/voynich/zodiac2_ZL3b.json, zodiac2_IT2a.json*
