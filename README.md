# Voynichův rukopis — systematický výzkum

Výzkum Voynichova rukopisu (Beinecke MS 408, Yale) s cílem najít vysvětlení,
které obstojí při pokusech o vyvrácení — ne potvrdit oblíbenou teorii za každou cenu.

- **Tým:** Stanislav, Karel, Dáša (asistentka) a Adam (AI asistent)
- **Jazyk zpráv:** čeština. Odborné názvy přepisů a pojmů zůstávají v angličtině
  (ZL3b, IT2a, Currier A/B), protože to jsou jejich jména.
- **Stav k 12. 12. 2026:** žádné obecně přijaté rozluštění neexistuje.
  Otestované hypotézy viz `katalog-hypotez.md`.

## Metodická pravidla

1. Doložená fakta, hypotézy a spekulace se přísně rozlišují.
2. Nepředpokládá se předem konkrétní jazyk ani počet písařů.
3. Kritéria testu (metrika, prahy, dělení dat) se píšou **před** výpočtem
   a zpětně se nemění.
4. Chybějící data se přiznávají otevřeně a nenahrazují se odhady.
5. Ke každému testu patří reprodukovatelný kód, přesné zdroje,
   počty výskytů a omezení.
6. **Žádná hypotéza se nepovažuje za prokázanou bez nezávislého
   ověření** — stejný postup na nezávislých datech (held-out folia),
   posouzení nezávislým odborníkem, ideálně replikace druhým
   výzkumníkem. Do té doby je stav nejvýše „částečně podpořeno".
7. Každý nový test vzniká podle šablony `SABLONA-TESTU.md`
   a zapisuje se i s negativním výsledkem. Rozpracované úkoly
   se evidují v `UKOLY.md`, aby se nedělala stejná práce dvakrát.
8. Všechny relevantní nové poznatky, včetně neověřených stop, negativních
   výsledků a historických souvislostí, se průběžně zaznamenávají do
   [společného výzkumného deníku](VYZKUMNY-DENIK.md) s datem, zdrojem,
   stavem ověření, omezeními a odkazem na podrobnosti.

## Stav výzkumu k 12. 12. 2026

| Téma | Verdikt |
|---|---|
| Zkratky / operátory (vlastní hypotéza) | Částečně podpořeno, ne prokázáno (`experiment-zkratky.md`) |
| Marland: benátská italština, core klíč §3.1–3.3 | Nereprodukováno (`protokol-marland.md`, `test-marland.md`, `test-zodiac.md`, `test-latina.md`, `test-vety.md`) |
| Basra: elu-sinhálština, dodané artefakty | Nepotvrzeno; plný pipeline V7 netestovatelný (`test-basra.md`) |
| Hebrejština / aramejština (Gaona OPT9) | Nepotvrzeno (`test-hebrejstina.md`) |
| Vazba konec slova → začátek dalšího slova | Reálná, nejsilnější v Currier B; po rozvinutí zkratek v Cgm 38 nemizí (`test-karel-rl.md`, `test-dy-qo.md`, `test-zkratky-historicke.md`) |
| Lag-2 reziduum (vazba přes jedno slovo) | Nerozhodnuto — přebytek kladný ve všech buňkách, ale pod prahem potvrzení (`test-lag2.md`, `test-lag2-v2.md`, `test-lag2-heldout.md`) |
| Koncovky nesoucí lag-2 reziduum | Nerozhodnuto — žádná jednotlivá koncovka ho sama nenese; `-dy` vůbec, `-ey`/`-hy` jako rodina y-koncovek (`test-lag2-koncovky.md`) |
| Historická kontrolní skupina | 5 německých korpusů ReF; latinská párová kontrola zatím chybí (`srovnani-rozsirene.md`) |

Aktuální přehled všech hypotéz: `katalog-hypotez.md` (14 karet).

## Struktura repozitáře

| Složka / soubor | Co obsahuje |
|---|---|
| `katalog-hypotez.md` | Živý katalog publikovaných hypotéz rozluštění |
| `SABLONA-TESTU.md` | Šablona nového testu (kritéria před výpočtem) |
| `UKOLY.md` | Evidence rozpracovaných úkolů |
| `VYZKUMNY-DENIK.md` | Společný rozcestník poznatků, hypotéz, výsledků a stop |
| `voynich-projekt.md` | Přehled a statistika rukopisu |
| `test-*.md` | Zprávy o jednotlivých testech (česky) |
| `test-*-kriteria.md` | Předem registrovaná kritéria testů |
| `srovnani-*.md`, `rozsireni-historicke.md`, `zpresneni-statistiky.md`, `hranice-radku.md`, `kontrola-dat.md`, `alternativni-vysvetleni.md` | Historická kontrolní skupina |
| `test_*.py`, `analyze.py`, `experiment_zkratky.py` | Reprodukovatelný kód testů |
| `*.json` | Výsledky výpočtů |
| `data/` | Přepisy EVA ZL3b, IT2a, RF1b (zdroj: voynich.nu/data) |
| `data-historicke/` | Diplomatické a modernizované texty ReF (Cgm 38 aj.) |
| `data-hebrejstina/` | Data k hebrejsko-aramejskému testu |

## Jak test spustit znovu

```bash
python3 test_lag2_v2.py
```

Skripty čtou data ze složky `data/` a výsledky zapisují do souborů `.json`
ve stejném adresáři. Podrobnosti (vstupy, semínka, verze dat) jsou vždy
v hlavičce příslušné zprávy `test-*.md`.

## Zdroje dat

- Přepisy EVA: https://www.voynich.nu/data/ (ZL3b, IT2a, RF1b)
- Historické texty: Referenzkorpus Frühneuhochdeutsch (ReF), Ruhr-Universität Bochum
- Bowern & Lindemann (2021), *Annual Review of Linguistics* 7:285–308
- Jednotlivé hypotézy: citace u každé karty v `katalog-hypotez.md`

## Co v repozitáři není

- Databáze Basra `basra_voynich_v20_corpus.db` (12 MB, dodaná data třetí strany)
  — v případě potřeby ji lze doplnit ze zdroje uvedeného v `test-basra.md`.
- Osobní fotky a videa — ty do výzkumného repozitáře nepatří.

## Licence a poznámka

Zprávy a kód v tomto repozitáři jsou vlastní prací týmu. Přepisy EVA
a historické texty mají své vlastní zdroje a licence — před veřejným
zveřejněním repozitáře je vhodné je zkontrolovat.
