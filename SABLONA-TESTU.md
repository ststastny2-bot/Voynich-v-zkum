# Šablona nového testu

Každý nový test v tomto repozitáři vzniká podle této šablony.
Kritéria se píšou **před** výpočtem a zpětně se nemění.
Výsledek se zapisuje celý — včetně negativního.

## 1. Základní údaje

- **Název testu:**
- **Datum zadání:**
- **Kdo test zadal / kdo ho provádí:**
- **Související hypotéza (karta v `katalog-hypotez.md`):**
- **Soubory:** zpráva `test-<tema>.md`, kritéria `test-<tema>-kriteria.md`,
  skript `test_<tema>.py`, výsledky `test_<tema>.json` (názvy uvádět přesně)

## 2. Otázka

Jedna věta: co přesně testujeme a co by výsledek znamenal?

## 3. Kritéria — napsat PŘED výpočtem

- **Metrika:** (např. MI v nats, ΔLL, pokrytí slovníkem)
- **Kontrolní vzorek:** (zamíchání, náhodný klíč, cizí jazyk, simulace)
- **Dělení dat:** trénink / test, held-out folia (která přesně)
- **Práh „potvrzeno":**
- **Práh „nepotvrzeno":**
- **Co znamená „nerozhodnuto":**
- **Semínko / počet permutací:**

## 4. Data a zdroje

- Přesné zdroje, verze, datum stažení, odkaz.
- Počty výskytů (N) u každého měření.
- Co chybí a proč se to nenahrazuje odhadem.

## 5. Metoda

Postup krok za krokem tak, aby ho šel zopakovat ze skriptu.
Jakékoli zjednodušení oproti publikovanému postupu uvést výslovně.

## 6. Výsledky

Tabulka s čísly, kontrolami a replikací v druhé transkripci
(ZL3b i IT2a), pokud je to možné. Negativní výsledek se zapisuje
stejně poctivě jako pozitivní.

## 7. Omezení

Co test neumí rozhodnout, kde je slabý, co zůstává otevřené.

## 8. Verdikt

Jeden z těchto stavů, podle kritérií z bodu 3:

- **Potvrzeno** — jen při splnění prahu a po nezávislém ověření
  (viz hlavní pravidlo níže).
- **Nepotvrzeno** — práh „nepotvrzeno" splněn.
- **Nerozhodnuto** — ani jeden práh splněn není, nebo test nebyl
  dost citlivý (kalibrace to musí ukázat).
- **Nereprodukováno** — publikovaný postup nedal publikované výsledky.

## Hlavní pravidlo

**Žádná hypotéza se nepovažuje za prokázanou bez nezávislého ověření.**
Prokázáno znamená: stejný postup na nezávislých datech (held-out folia)
dá stejný výsledek a posoudí ho nezávislý odborník; ideálně ho zopakuje
druhý výzkumník. Do té doby je stav nejvýše „částečně podpořeno".
