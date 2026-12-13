# Kritéria — srovnávací korpus historických jazyků (úkol #2)

**Napsáno před výpočtem / před sestavením korpusu. Zpětně se nemění.**
**Datum zadání:** 13. 12. 2026
**Zadal:** Dáša (issue #2, repozitář ststastny2-bot/Voynich-v-zkum);
  Stanislav potvrdil 13. 12. 2026, že zadání od Dáši je jím schválené.
**Provádí:** Adam
**Podnět:** Stanislav — různé jazyky mají různou stavbu vět.
**Výchozí pilot:** Dáša, `poznamky-dasa/2026-12-13-statisticky-otisk-slovosledu.md`
  (4 historické texty z chirila/Voynich-public, MI anonymizovaných kategorií).
**Související úkol:** issue #3 (Karel — nezávislá validace metody);
  tento úkol připravuje pouze korpus, klasifikační test neprovádí.
**Soubory:** zpráva `test-korpus.md`, kritéria `test-korpus-kriteria.md`,
  manifest `korpus-manifest.md` + `korpus-manifest.json`.

## 1. Otázka

Jaký srovnávací korpus historických jazyků je potřeba, aby Karel mohl
nezávisle ověřit, zda anonymizované pořadí tokenů rozlišuje známé jazyky
— a teprve poté posoudit, zda lze metodu použít na Voynich?

## 2. Co se považuje za úspěch tohoto úkolu

Úkol je splněn, pokud manifest obsahuje:

- **K1 — pokrytí jazyků:** alespoň 4 jazyky (latina, němčina, italština,
  čeština nebo angličtina) a v každém jazyce alespoň 2 nezávislá díla
  s minimálně 3 000 tokeny použitelného textu na dílo.
  (3 000 tokenů = velikost vzorku v pilotu; menší dílo se eviduje,
  ale do vyváženého vzorku se nepočítá.)
- **K2 — žánrová shoda:** alespoň polovina děl jsou herbáře, lékařské
  nebo naučné texty (stejný okruh jako předpokládaný obsah Voynicha);
  žánr je u každého díla evidován.
- **K3 — hranice:** u každého díla je evidováno, které hranice jsou
  zachovány (věta / řádek / odstavec / folio) a jak jsou v datech
  vyznačeny; moderní interpunkce se nikdy nezaměňuje za původní.
- **K4 — párová transkripce:** alespoň jeden jazyk má párový
  diplomatický + rozvinutý přepis (v tomto korpusu: němčina, ReF).
- **K5 — dělení trénink/test:** pro každý jazyk je určeno dělení podle
  celých děl (nikoli náhodných úseků téhož díla); žádný text
  použitý k tréninku se neobjeví v testu.
- **K6 — licence a zdroj:** u každého díla je evidován zdroj (URL),
  verze/datum stažení, typ transkripce, licence; texty bez oprávnění
  k redistribuci jsou pouze odkazovány, ne kopírovány do repozitáře.

Pokud některé kritérium není splněno, úkol se neuzavírá jako „splněno",
ale jako „částečně splněno" s přesným seznamem, co chybí.

## 3. Kritéria zařazení díla do korpusu

Dílo se zařadí, pouze pokud platí všechno:

- (a) Jazyk je latina, čeština, němčina, italština, angličtina,
  francouzština nebo španělština.
- (b) Text pochází z 13.–15. století (nebo je přepisem textu z tohoto
  období; u edic se eviduje datace předlohy i edice).
- (c) Text je dostupný jako strojově čitelný text (prostý text,
  TEI/XML, nebo PDF s extrahovatelným textem). Pouhé obrázky (IIIF)
  bez transkripce nestačí.
- (d) Rozsah použitelného textu je alespoň 1 000 tokenů
  (do vyváženého vzorku jen díla s ≥ 3 000 tokeny).
- (e) Zdroj je ověřitelný (URL, signatura, edice) a licence je známa
  nebo je text prokazatelně public domain.

## 4. Vyvážené vzorky

- Cílový rozsah na dílo ve vyváženém vzorku: **3 000 tokenů**
  (stejná velikost jako v pilotu, aby byly výsledky srovnatelné).
- Vzorek se bere jako souvislý úsek od začátku použitelného textu
  (stejně jako v pilotu), pokud dílo nemá vnitřní dělení; jinak se
  eviduje, který úsek byl použit.
- Pokud má dílo méně než 3 000 tokenů, eviduje se celý rozsah
  a do vyváženého vzorku se nezařazuje.
- Hranice řádků a folií se při odběru vzorku **neruší**:
  vzorek končí na hranici věty/řádku, nikoli uprostřed slova.
- Počty tokenů se měří po stejné normalizaci jako v pilotu
  (malá písmena, pouze písmena; u Voynicha EVA tokeny `[a-z]+`).

## 5. Dělení trénink / test (pro Karla, issue #3)

- Dělení je **podle celých děl**: dílo je buď celé v tréninku,
  nebo celé v testu.
- Pro každý jazyk s ≥ 3 díly: alespoň 1 dílo v testu, ostatní v tréninku.
- Pro jazyk s přesně 2 díly: 1 dílo trénink, 1 dílo test.
- Pro jazyk s 1 dílem: dílo se eviduje, ale do dělení trénink/test
  se nezařazuje (nelze ověřit přenositelnost).
- Voynich (ZL3b/IT2a) **není** součástí tréninku ani testu
  — je až cílovým textem po validaci metody (issue #3, bod 4).
  ZL3b a IT2a jsou dva přepisy týchž folií, nikoli nezávislá data.

## 6. Co se v tomto úkolu NEDĚLÁ

- Klasifikační test (to je úkol Karla, issue #3).
- Určování jazyka Voynicha ani přiřazování jazyka podle nejbližšího profilu.
- Statistická podobnost se nezaměňuje za důkaz jazyka či syntaxe
  (to platí i pro interpretaci pilotu).
- Nevymýšlejí se chybějící texty, rozsahy ani licence.

## 7. Omezení, která se přiznávají předem

- Historické texty nejsou žánrově, časově ani geograficky vyvážené
  tak, jako by byly navržené pro tento účel; korpus je nejlepší
  dosažitelný, ne ideální.
- Diplomatické přepisy obsahují zkratky; rozvinuté přepisy jsou
  editorskou interpretací. Obě vrstvy se evidují odděleně.
- Moderní edice mohou mít interpunkci a dělení vět, které v rukopisu
  nejsou — to se u každého díla eviduje.
- Latinská párová kontrola (diplomatická + rozvinutá) zatím chybí;
  pokud se nepodaří získat, zůstane v manifestu jako chybějící.
