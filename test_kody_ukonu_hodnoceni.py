#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hodnoticí běh kódů úkonů (#18) — NÁVRH podle Dodatku B.

Stav: NÁVRH K POSOUZENÍ, nikoli zamčená kritéria. Skript NEPOBĚŽÍ,
dokud není Dodatek B zamčen: stráž (d) odmítne běh, jestliže
manifest neuvádí stav Dodatku B „ZAMČENO" s existujícím zamčeným
souborem kritérií a souhlasícím hashem. Do té doby skript pouze
ověří stráže a skončí — bez čtení hodnoticích dat.

Revize 1, 29. 12. 2026: zapracovány čistě technické body z Dášiny
předběžné statické kontroly návrhu Dodatku B (komentář 8190668425,
29. 12. 2026). Prahy, dělení, seedy ani zamčené funkce A–A.3 se
nemění; rozhodovací funkce verdikt_bunky / verdikt_rodiny jsou
beze změny. Co se změnilo proti návrhu z 26. 12. 2026:
  (1) Importy zamčených modulů se nově ověřují hashem a načítají
      explicitně ze souborů z cílového repozitáře (nejprve
      test_karel_rl, poté parser, teprve poté validační skript),
      takže se nemůže přitáhnout jiná kopie z ~/workspace/voynich.
  (2) Zámek (d) se ověřuje jako první stráž, ještě před hashováním
      celých souborů přepisů.
  (3) Nová stráž (f): 9 reprodukčních příznaků ok=True v každé
      buňce validačního JSON a přesná shoda všech zmrazených
      kontrol z manifestu s validačním JSON před startem.
  (4) Poziční diagnostika: kalibrační nefunkčnost poziční kontroly
      (stále False, nelze vyloučit vliv pozice) se nově odlišuje
      od empiricky spočtené degenerace poziční nuly tohoto běhu;
      ukládají se úplné perm_stats a perm_stats_pos a prostý,
      zpětný i poziční kontrast se uvádějí samostatně s nulou
      a nejistotou. Žádný poziční výsledek nerozhoduje o primárním
      verdiktu.
  (5) Cesty přepisů při parsování se berou z manifestu
      (vstupni_data), ne natvrdo. Výstupní JSON nově zaznamenává
      verze Python/NumPy/SciPy a hash manifestu.

Co skript dělá (až po odemčení):
- Trénink pouze na 19 kalibračních foliích, vyhodnocení na všech
  80 hodnoticích foliích; 4 buňky i/e × ZL3b/IT2a; primární veličina
  ΔLL* = ΔLL − střed příslušné permutační nuly (centrování podle
  Dodatku A §2). Zpětný směr, poziční kontrast a citlivosti
  m=1/100 a e1 pouze jako diagnostika, nikoli pro verdikt.
- Zamčené funkce (parser R1–R4, kontrasty, permutační nuly,
  bootstrap, F120) se znovu používají importem ze zamčeného
  validačního skriptu test_kody_ukonu_dodatekA.py. Ten soubor se
  NEMĚNÍ a jeho main_original() se NIKDY nevolá (používal staré
  prahy na necentrovaném ΔLL). Importuje se pouze modul a volají
  se jen run_contrast / parse_lines_r4 / triples_r4 /
  pairs_from_lines / file_sha256 a konstanty.
- Rozhodovací pravidla (Dodatek B §2, konečné znění podle shody
  Adama z 26. 12. 2026):
  - PODPOŘENO buňky: ΔLL* > 0,02 A ΔLL* ≥ dolní 95% bootstrapová
    mez zmrazené silné P+_rep (p=0,8; nikdy se nenahrazuje
    P+_střední ani P+_slabou) A ΔLL* převyšuje každou podepsanou
    N1–N7 ΔLL* ze zmrazeného validačního běhu nejméně o 0,015.
    Všechny N1–N7 jsou povinné; chybí-li některá, buňka nemůže
    být PODPOŘENO. N4/N6 jsou sdílené pro oba přepisy v rámci
    rodiny (jsou ve validačním JSON pod validace.{i,e}.F120).
  - NEPODPOŘENO buňky (konjunkce): |ΔLL*| ≤ 0,01 A zároveň
    ΔLL* uvnitř vlastního vystředěného 95% permutačního
    intervalu tohoto běhu [p2.5*, p97.5*]. Intervalová podmínka
    z původních kritérií §3.5 nebyla Dodatkem A §3.6 zrušena
    („Všechny prahy se počítají na ΔLL* místo na ΔLL; ostatní
    podmínky z původních kritérií §3.5 zůstávají.").
  - Jinak NEROZHODNUTO.
  - Rodinný verdikt: oba přepisy stejný stav i směr, jinak
    NEROZHODNUTO. Opačná znaménka ZL3b vs IT2a v nulovém pásmu
    = neshoda přepisů → NEROZHODNUTO (přísné původní pravidlo
    §3.5 se zachovává). Hodnota přesně 0,0 nemá znaménko
    a s žádným znaménkem nekoliduje.
  - Celkový verdikt konjunktivní: PODPOŘENO jen obě rodiny
    podpořeny, NEPODPOŘENO jen obě nepodpořeny, jinak
    NEROZHODNUTO. Vždy se uvádějí 4 buněčné + 2 rodinné verdikty.
  - Poziční kontrola zůstává nefunkční na kalibraci
    (degenerovaná nula, známé omezení z A.1): její výsledek se
    pouze hlásí, o verdiktu nerozhoduje. Degenerace poziční
    nuly tohoto běhu se počítá zvlášť pro každou buňku
    z perm_stats_pos a je uvedena v její diagnostice.
- Výstup (až po odemčení): nové soubory
  test-kody-ukonu-hodnoceni.json a test-kody-ukonu-hodnoceni.md
  s vlastními názvy; starý běh ani validační JSON se nikdy
  nepřepisují. Při selhání kterékoli stráže se skript zastaví,
  vypíše překážku a neprovede žádný částečný výpočet.

Vstupní stráže PŘED jakýmkoli čtením hodnoticích dat, v pořadí
provedení:
  (d) ZÁMEK: Dodatek B musí být zamčen (viz výše) — ověřuje se
      jako první, ještě před hashováním celých souborů přepisů.
  (a) zmrazený validační JSON: verdikt_validace == VALIDOVÁNO
      a všechny 4 buňky valid;
  (b) SHA-256 všech souborů uvedených v manifestu souhlasí
      (jde o hashování bajtů, ne o čtení obsahu folií), včetně
      nově i importovaných modulů test_karel_rl.py
      a test_parser_oprava2.py;
  (c) seznamy folií v manifestu se přesně rovnají zmrazeným
      seznamům v test-kody-ukonu.json a jsou disjunktní;
  (f) reprodukce a zmrazené kontroly: všech 9 reprodukčních
      příznaků ok=True v každé buňce validačního JSON a přesná
      shoda všech zmrazených kontrol z manifestu s validačním
      JSON (P+_rep, N1–N7 a jejich intervaly);
  (e) výstupní soubory dosud neexistují (žádné přepsání
      starého běhu).
Teprve po všech strážích se parsují data; počty trojic a párů
a množiny folií se pak ověří proti manifestu a při neshodě
se běh zastaví bez verdiktu.
"""

import argparse
import ast
import hashlib
import importlib.util
import json
import os
import sys

# --- cesty: výchozí hodnoty odpovídají místní kopii repozitáře
# a adresáři tohoto návrhu; lze je přepsat argumenty.
VYCHOZI_REPO = os.path.expanduser(
    "~/workspace/goals/voynich-manuscript-deciphering/files/"
    "github-priprava/voynich-vyzkum")
VYCHOZI_MANIFEST = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "test-kody-ukonu-hodnoceni-manifest.json")

# Kódy návratu: 0 = hotovo; 2 = selhala stráž; 3 = zámek (Dodatek B
# není zamčen); 4 = neshoda dat po načtení (bez verdiktu).


def sha256_souboru(cesta):
    """SHA-256 souboru po blocích (čtení bajtů, ne obsahu folií)."""
    h = hashlib.sha256()
    with open(cesta, "rb") as fh:
        for blok in iter(lambda: fh.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def selhani(zprava, kod=2):
    print("STRÁŽ: " + zprava, flush=True)
    sys.exit(kod)


def nacti_json(cesta, popis):
    try:
        with open(cesta, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        selhani("nelze načíst %s (%s): %s" % (popis, cesta, exc))


def zkontroluj_hash(cesta, ocekavano, popis):
    if not os.path.isfile(cesta):
        selhani("chybí soubor %s: %s" % (popis, cesta))
    skutecny = sha256_souboru(cesta)
    if skutecny != ocekavano:
        selhani("nesouhlas SHA-256 u %s: manifest %s, soubor %s"
                % (popis, ocekavano, skutecny))
    print("  hash OK: %s" % popis, flush=True)


def straz_validace(manifest, repo):
    """Stráž (a): zmrazený validační JSON je VALIDOVÁNO, 4 buňky."""
    print("Stráž (a): validační JSON", flush=True)
    cesta = os.path.join(repo, manifest["validacni_json"]["soubor"])
    validace = nacti_json(cesta, "validační JSON")
    if validace.get("verdikt_validace") != "VALIDOVÁNO":
        selhani("verdikt_validace není VALIDOVÁNO: %r"
                % (validace.get("verdikt_validace"),))
    for rodina in ("i", "e"):
        for prepis in ("ZL3b", "IT2a"):
            bunka = validace.get("validace", {}).get(rodina, {}).get(
                prepis, {})
            if bunka.get("valid") is not True:
                selhani("buňka %s/%s není valid"
                        % (rodina, prepis))
    print("  VALIDOVÁNO, všechny 4 buňky valid", flush=True)
    return validace


def straz_hashe(manifest, repo, skript_cesta):
    """Stráž (b): SHA-256 všech souborů v manifestu souhlasí."""
    print("Stráž (b): hashe souborů", flush=True)
    for nazev, zaznam in sorted(
            manifest["kriteria_soubory"].items()):
        if zaznam.get("sha256") is None:
            selhani("manifest nemá hash kritérií %s" % nazev)
        zkontroluj_hash(os.path.join(repo, zaznam["soubor"]),
                        zaznam["sha256"], "kritéria " + nazev)
    vs = manifest["validacni_skript"]
    zkontroluj_hash(os.path.join(repo, vs["soubor"]),
                    vs["sha256"], "validační skript")
    for nazev, zaznam in sorted(
            manifest.get("importovane_moduly", {}).items()):
        if zaznam.get("sha256") is None:
            selhani("manifest nemá hash modulu %s" % nazev)
        zkontroluj_hash(os.path.join(repo, zaznam["soubor"]),
                        zaznam["sha256"], "modul " + nazev)
    hs = manifest["hodnotici_skript"]
    zkontroluj_hash(skript_cesta, hs["sha256"],
                    "hodnoticí skript (tento soubor)")
    vj = manifest["validacni_json"]
    zkontroluj_hash(os.path.join(repo, vj["soubor"]),
                    vj["sha256"], "validační JSON")
    zm = manifest["zmrazeny_manifest"]
    zkontroluj_hash(os.path.join(repo, zm["soubor"]),
                    zm["sha256"], "zmrazený manifest")
    for prepis in ("ZL3b", "IT2a"):
        zaznam = manifest["vstupni_data"][prepis]
        zkontroluj_hash(os.path.join(repo, zaznam["soubor"]),
                        zaznam["sha256"], "data " + prepis)
    f120 = manifest["vstupni_data"]["F120_dipl"]
    zkontroluj_hash(os.path.join(repo, f120["soubor"]),
                    f120["sha256"], "F120_dipl")


def straz_folia(manifest, repo):
    """Stráž (c): seznamy folií = zmrazené seznamy, disjunktní."""
    print("Stráž (c): seznamy folií", flush=True)
    cesta = os.path.join(repo,
                         manifest["zmrazeny_manifest"]["soubor"])
    zmrazeny = nacti_json(cesta, "zmrazený manifest")
    kalib = manifest["kalibracni_folia"]
    hodnot = manifest["hodnotici_folia"]
    if kalib != zmrazeny.get("kalibracni_folia"):
        selhani("kalibrační folia v manifestu se liší od "
                "zmrazených v test-kody-ukonu.json")
    if hodnot != zmrazeny.get("hodnotici_folia"):
        selhani("hodnoticí folia v manifestu se liší od "
                "zmrazených v test-kody-ukonu.json")
    if len(kalib) != 19 or len(hodnot) != 80:
        selhani("počty folií nejsou 19/80: %d/%d"
                % (len(kalib), len(hodnot)))
    if set(kalib) & set(hodnot):
        selhani("kalibrační a hodnoticí folia nejsou disjunktní: "
                "%s" % sorted(set(kalib) & set(hodnot)))
    print("  19 kalibračních + 80 hodnoticích, disjunktní, "
          "shoda se zmrazeným manifestem", flush=True)
    return zmrazeny


def straz_zamek(manifest, repo):
    """Stráž (d): ZÁMEK — Dodatek B musí být zamčen.

    Ověřuje se jako první, ještě před hashováním celých souborů
    přepisů: čte jen manifest a zamčený soubor Dodatku B.
    """
    print("Stráž (d): zámek Dodatku B", flush=True)
    dodatek = manifest.get("dodatek_B", {})
    if dodatek.get("stav") != "ZAMČENO":
        print("ZÁMEK: Dodatek B není zamčen (stav v manifestu: "
              "%r)." % (dodatek.get("stav"),), flush=True)
        print("ZÁMEK: Hodnoticí běh se NESPUSTÍ — nejprve musí "
              "Dáša zkontrolovat tento skript a manifest a Standa "
              "musí samostatně schválit konečné znění Dodatku B "
              "a jeho zamčení. Žádná hodnoticí data nebyla čtena.",
              flush=True)
        sys.exit(3)
    zamcena = dodatek.get("zamcena_verze") or {}
    soubor = zamcena.get("soubor")
    ocekavano = zamcena.get("sha256")
    if not soubor or not ocekavano:
        print("ZÁMEK: manifest uvádí ZAMČENO, ale nemá soubor "
              "ani hash zamčené verze Dodatku B. Běh se nespouští; "
              "žádná hodnoticí data nebyla čtena.", flush=True)
        sys.exit(3)
    cesta = os.path.join(repo, soubor)
    if not os.path.isfile(cesta):
        print("ZÁMEK: zamčený soubor Dodatku B chybí v repozitáři: "
              "%s. Běh se nespouští; žádná hodnoticí data nebyla "
              "čtena." % cesta, flush=True)
        sys.exit(3)
    if sha256_souboru(cesta) != ocekavano:
        print("ZÁMEK: hash zamčeného Dodatku B nesouhlasí "
              "s manifestem. Běh se nespouští; žádná hodnoticí "
              "data nebyla čtena.", flush=True)
        sys.exit(3)
    print("  Dodatek B zamčen: %s" % soubor, flush=True)
    return soubor


def straz_vystupy(vystup_json, vystup_md):
    """Stráž (e): výstupní soubory dosud neexistují."""
    print("Stráž (e): výstupy dosud neexistují", flush=True)
    for cesta in (vystup_json, vystup_md):
        if os.path.exists(cesta):
            selhani("výstupní soubor už existuje, nepřepisuji: "
                    "%s" % cesta)
    print("  OK", flush=True)


REPRODUKCNI_KLICE = ("P+_rep", "P+_rep_pos", "N1", "N2", "N2_pos",
                     "N3", "N3_pos", "N4", "N4_pos")


def straz_reprodukce(manifest, validace):
    """Stráž (f): reprodukce a zmrazené kontroly před startem.

    (1) Všech 9 reprodukčních příznaků ok=True v každé ze 4 buněk
        validačního JSON.
    (2) Přesná shoda všech zmrazených kontrol z manifestu
        s validačním JSON: P+_rep (dll_star, bootstrapové meze,
        interval nuly), N1–N7 (dll_star a intervaly nuly).
        N4/N6 jsou sdílené pro oba přepisy v rámci rodiny
        (validace.{i,e}.F120). Kontroluje se jen příznak valid
        nestačí — porovnávají se přímo hodnoty.
    """
    print("Stráž (f): reprodukce a zmrazené kontroly", flush=True)
    zmrazene = manifest.get("zmrazene_kontroly", {})
    for rodina in ("i", "e"):
        for prepis in ("ZL3b", "IT2a"):
            bunka = validace.get("validace", {}).get(
                rodina, {}).get(prepis, {})
            repro = bunka.get("reprodukce", {})
            for klic in REPRODUKCNI_KLICE:
                polozka = repro.get(klic, {})
                if polozka.get("ok") is not True:
                    selhani("reprodukční příznak %s v buňce "
                            "%s/%s není ok=True: %r"
                            % (klic, rodina, prepis, polozka))
            zmr = zmrazene.get(rodina, {}).get(prepis, {})
            if not zmr:
                selhani("manifest nemá zmrazené kontroly pro "
                        "buňku %s/%s" % (rodina, prepis))
            p_rep = bunka.get("P+_rep", {})
            kontroly = [
                ("P+_rep_dll_star",
                 zmr.get("P+_rep_dll_star"),
                 p_rep.get("dll_star")),
                ("P+_rep_boot_p2.5",
                 zmr.get("P+_rep_boot_p2.5"),
                 p_rep.get("boot_star", {}).get("p2.5")),
                ("P+_rep_boot_p97.5",
                 zmr.get("P+_rep_boot_p97.5"),
                 p_rep.get("boot_star", {}).get("p97.5")),
                ("P+_rep_null_star_validace",
                 zmr.get("P+_rep_null_star_validace"),
                 [p_rep.get("null_star", {}).get("p2.5"),
                  p_rep.get("null_star", {}).get("p97.5")]),
            ]
            for klic in ("N1", "N2", "N3", "N5", "N7"):
                polozka = bunka.get(klic, {})
                kontroly.append(
                    (klic, zmr.get(klic),
                     polozka.get("dll_star")))
                kontroly.append(
                    (klic + "_null_star_validace",
                     zmr.get(klic + "_null_star_validace"),
                     [polozka.get("null_star", {}).get("p2.5"),
                      polozka.get("null_star", {}).get("p97.5")]))
            f120 = validace.get("validace", {}).get(
                rodina, {}).get("F120", {})
            for klic in ("N4", "N6"):
                polozka = f120.get(klic, {})
                kontroly.append(
                    (klic, zmr.get(klic),
                     polozka.get("dll_star")))
                kontroly.append(
                    (klic + "_null_star_validace",
                     zmr.get(klic + "_null_star_validace"),
                     [polozka.get("null_star", {}).get("p2.5"),
                      polozka.get("null_star", {}).get("p97.5")]))
            for nazev, v_manifestu, v_validaci in kontroly:
                if v_manifestu != v_validaci:
                    selhani("zmrazená kontrola %s v buňce %s/%s "
                            "se liší od validačního JSON: "
                            "manifest %r, validace %r"
                            % (nazev, rodina, prepis,
                               v_manifestu, v_validaci))
            print("  buňka %s/%s: 9/9 reprodukčních příznaků "
                  "ok=True, %d zmrazených kontrol souhlasí"
                  % (rodina, prepis, len(kontroly)), flush=True)


def nacti_overeny_modul(jmeno, cesta, ocekavany_hash, popis):
    """Ověří SHA-256 souboru a načte modul explicitně z něj.

    Modul se před provedením zaregistruje do sys.modules, takže
    pozdější `import <jmeno>` uvnitř dalších modulů (např.
    `from test_karel_rl import section_of` v parseru) znovu
    použije tuto ověřenou kopii a nepřitáhne jinou kopii
    z ~/workspace/voynich. Po načtení se ověří skutečný
    realpath(__file__) proti očekávané cestě.
    """
    if not os.path.isfile(cesta):
        selhani("chybí soubor modulu %s: %s" % (popis, cesta))
    skutecny = sha256_souboru(cesta)
    if skutecny != ocekavany_hash:
        selhani("nesouhlas SHA-256 u modulu %s: manifest %s, "
                "soubor %s" % (popis, ocekavany_hash, skutecny))
    spec = importlib.util.spec_from_file_location(jmeno, cesta)
    if spec is None or spec.loader is None:
        selhani("nelze načíst modul %s ze souboru %s"
                % (popis, cesta))
    modul = importlib.util.module_from_spec(spec)
    sys.modules[jmeno] = modul
    spec.loader.exec_module(modul)
    skutecna_cesta = os.path.realpath(
        getattr(modul, "__file__", ""))
    if skutecna_cesta != os.path.realpath(cesta):
        selhani("modul %s načten z jiné cesty, než je "
                "očekávaná: %s vs %s"
                % (popis, skutecna_cesta, cesta))
    print("  modul OK: %s (%s)" % (popis, skutecna_cesta),
          flush=True)
    return modul


def nacti_overene_moduly(manifest, repo):
    """Načte ověřené moduly v pořadí: test_karel_rl, parser, VA.

    Pořadí je záměrné: parser i validační skript při importu
    vkládají ~/workspace/voynich na začátek sys.path a importují
    test_karel_rl — protože je ověřená kopie z repozitáře už
    v sys.modules, znovu se použije ona, ne kopie z voynich.
    Vrací validační modul VA.
    """
    print("Načtení ověřených modulů z repozitáře", flush=True)
    moduly = manifest.get("importovane_moduly", {})
    if "test_karel_rl" not in moduly:
        selhani("manifest nemá záznam modulu test_karel_rl")
    if "test_parser_oprava2" not in moduly:
        selhani("manifest nemá záznam modulu test_parser_oprava2")
    nacti_overeny_modul(
        "test_karel_rl",
        os.path.join(repo, moduly["test_karel_rl"]["soubor"]),
        moduly["test_karel_rl"]["sha256"], "test_karel_rl")
    nacti_overeny_modul(
        "test_parser_oprava2",
        os.path.join(repo,
                     moduly["test_parser_oprava2"]["soubor"]),
        moduly["test_parser_oprava2"]["sha256"],
        "test_parser_oprava2")
    vs = manifest["validacni_skript"]
    va = nacti_overeny_modul(
        "test_kody_ukonu_dodatekA",
        os.path.join(repo, vs["soubor"]),
        vs["sha256"], "validační skript")
    return va


def _znaminko(x):
    """Znaménko: +1 / -1; přesně 0,0 nemá znaménko (None)."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return None


def verdikt_bunky(dll_star, null_star, zmrazene, prahy):
    """Verdikt jedné buňky podle Dodatku B §2.

    zmrazene: dict s klíči P+_rep_boot_p2.5 a N1–N7 (podepsané
    ΔLL* ze zmrazeného validačního běhu). Vrací (verdikt, detail).
    Chybí-li povinná kontrola, buňka je NEROZHODNUTO.
    """
    chybi = [k for k in ("P+_rep_boot_p2.5", "N1", "N2", "N3",
                        "N4", "N5", "N6", "N7")
             if zmrazene.get(k) is None]
    if chybi:
        return ("NEROZHODNUTO",
                {"chybi_kontroly": chybi,
                 "duvod": "chybí povinná zmrazená kontrola"})
    p_mez = zmrazene["P+_rep_boot_p2.5"]
    neg = [zmrazene[k] for k in
           ("N1", "N2", "N3", "N4", "N5", "N6", "N7")]
    marze = dll_star - max(neg)
    pod = (dll_star > prahy["podporeno_dll_star_min"]
           and dll_star >= p_mez
           and marze >= prahy["marze_negativni"])
    rej = (abs(dll_star) <= prahy["nepodporeno_abs_max"]
           and null_star["p2.5"] <= dll_star
           <= null_star["p97.5"])
    detail = {"P+_rep_boot_p2.5": p_mez,
              "neg_max": max(neg),
              "marze_vuci_neg": marze,
              "cond_podporeno": {
                  "dll_star_gt_0.02":
                      dll_star > prahy["podporeno_dll_star_min"],
                  "dll_star_ge_P+_mez": dll_star >= p_mez,
                  "marze_ge_0.015":
                      marze >= prahy["marze_negativni"]},
              "cond_nepodporeno": {
                  "abs_dll_star_le_0.01":
                      abs(dll_star)
                      <= prahy["nepodporeno_abs_max"],
                  "uvnitr_vlastniho_intervalu": bool(
                      null_star["p2.5"] <= dll_star
                      <= null_star["p97.5"])},
              "vlastni_interval_null_star": [
                  null_star["p2.5"], null_star["p97.5"]]}
    if pod:
        return "PODPOŘENO", detail
    if rej:
        return "NEPODPOŘENO", detail
    return "NEROZHODNUTO", detail


def verdikt_rodiny(verdikt_z, dll_z, verdikt_i, dll_i):
    """Rodinný verdikt: oba přepisy stejný stav i směr.

    Opačná znaménka v nulovém pásmu = neshoda → NEROZHODNUTO.
    """
    if verdikt_z != verdikt_i:
        return "NEROZHODNUTO", "přepisy se liší stavem"
    if verdikt_z == "NEROZHODNUTO":
        return "NEROZHODNUTO", "aspoň jeden přepis nerozhodnut"
    zn_z = _znaminko(dll_z)
    zn_i = _znaminko(dll_i)
    if zn_z is not None and zn_i is not None and zn_z != zn_i:
        return "NEROZHODNUTO", ("opačná znaménka přepisů "
                                 "v nulovém pásmu")
    return verdikt_z, "oba přepisy stejný stav i směr"


def zkontroluj_pocet(trojice, ocekavano, popis):
    if trojice != ocekavano:
        print("NESHODA DAT: %s: %s, očekáváno %s — běh se "
              "zastavuje bez verdiktu." % (popis, trojice,
                                           ocekavano), flush=True)
        sys.exit(4)


def vyber_kontrast(vysledek):
    """Vybrané klíče kontrastu pro JSON (bez foldů a delta_pairs)."""
    klice = ("dll", "dll_star", "sens", "null", "null_star",
             "boot", "boot_star", "per_folio", "perm_stats",
             "perm_stats_pos", "n_eval", "n_train")
    return {k: vysledek[k] for k in klice if k in vysledek}


def verze_prostredi():
    """Verze Python/NumPy/SciPy pro výstupní JSON."""
    verze = {"python": sys.version.split()[0],
             "numpy": None, "scipy": None}
    try:
        import numpy
        verze["numpy"] = numpy.__version__
    except ImportError:
        pass
    try:
        import scipy
        verze["scipy"] = scipy.__version__
    except ImportError:
        pass
    return verze


def main():
    parser = argparse.ArgumentParser(
        description="Hodnoticí běh kódů úkonů (#18), návrh "
                    "Dodatku B. Bez zamčeného Dodatku B se "
                    "nespustí.")
    parser.add_argument("--repo", default=VYCHOZI_REPO,
                        help="adresář místní kopie repozitáře")
    parser.add_argument("--manifest", default=VYCHOZI_MANIFEST,
                        help="cesta k manifestu hodnocení")
    parser.add_argument("--outdir", default=None,
                        help="adresář výstupů (výchozí: repozitář)")
    args = parser.parse_args()
    repo = args.repo
    skript_cesta = os.path.abspath(__file__)
    outdir = args.outdir or repo
    vystup_json = os.path.join(
        outdir, "test-kody-ukonu-hodnoceni.json")
    vystup_md = os.path.join(
        outdir, "test-kody-ukonu-hodnoceni.md")

    manifest = nacti_json(args.manifest, "manifest hodnocení")
    if manifest.get("test") != "kody-ukonu-hodnoceni":
        selhani("manifest není manifestem hodnocení kódů úkonů")
    prahy = manifest["prahy"]
    print("== Hodnocení kódů úkonů, návrh Dodatku B ==", flush=True)

    # --- stráže PŘED jakýmkoli čtením hodnoticích dat ---
    # Zámek (d) jako první, ještě před hashováním přepisů.
    zamceny_soubor = straz_zamek(manifest, repo)
    validace = straz_validace(manifest, repo)
    straz_hashe(manifest, repo, skript_cesta)
    zmrazeny = straz_folia(manifest, repo)
    straz_reprodukce(manifest, validace)
    straz_vystupy(vystup_json, vystup_md)
    print("Všechny stráže prošly — teprve nyní se čtou data.",
          flush=True)

    # --- import ověřených modulů v pořadí test_karel_rl,
    # parser, VA (explicitně ze souborů z repozitáře).
    VA = nacti_overene_moduly(manifest, repo)

    # --- parsování a ověření počtů (trénink jen na 19) ---
    # Cesty přepisů se berou z manifestu (vstupni_data) —
    # tytéž cesty, jejichž hashe stráž (b) ověřila.
    kalib = manifest["kalibracni_folia"]
    hodnot = manifest["hodnotici_folia"]
    ocek = manifest["ocekavane_pocty"]
    data = {}
    pary = {}
    for prepis in ("ZL3b", "IT2a"):
        cesta = os.path.join(
            repo, manifest["vstupni_data"][prepis]["soubor"])
        with open(cesta, encoding="utf-8",
                  errors="ignore") as fh:
            radky = VA.parse_lines_r4(fh.readlines())
        n_celkem = VA.triples_r4(radky)
        n_kalib = VA.triples_r4(
            [r for r in radky if r["fnum"] in kalib])
        n_hodnot = VA.triples_r4(
            [r for r in radky if r["fnum"] in hodnot])
        zkontroluj_pocet(
            {"total": n_celkem, "calib": n_kalib,
             "eval": n_hodnot},
            ocek["trojice"][prepis], "trojice " + prepis)
        folia_pars = sorted({r["fnum"] for r in radky
                             if r["fnum"] in hodnot})
        if folia_pars != sorted(hodnot):
            print("NESHODA DAT: parsovaná hodnoticí folia %s "
                  "nejsou %s — běh se zastavuje bez verdiktu."
                  % (prepis, folia_pars), flush=True)
            sys.exit(4)
        data[prepis] = radky
        pary[prepis] = {
            "calib": VA.pairs_from_lines(
                [r for r in radky if r["fnum"] in kalib]),
            "eval": VA.pairs_from_lines(
                [r for r in radky if r["fnum"] in hodnot])}
        print("%s: párů kalibrace %d, hodnocení %d"
              % (prepis, len(pary[prepis]["calib"]),
                 len(pary[prepis]["eval"])), flush=True)
        zkontroluj_pocet(
            {"kalibrace": len(pary[prepis]["calib"]),
             "hodnoceni": len(pary[prepis]["eval"])},
            ocek["pocty_paru"][prepis], "páry " + prepis)

    # --- hodnocení: 4 buňky ---
    hodnoceni = {}
    for rodina in ("i", "e"):
        for prepis in ("ZL3b", "IT2a"):
            print("== hodnocení %s %s ==" % (rodina, prepis),
                  flush=True)
            tren = pary[prepis]["calib"]
            test = pary[prepis]["eval"]
            prim = VA.run_contrast(tren, test, rodina, "fwd",
                                   False)
            poz = VA.run_contrast(tren, test, rodina, "fwd",
                                  True)
            vzad = VA.run_contrast(tren, test, rodina, "bwd",
                                   False)
            # Poziční diagnostika: dvě různé věci se nesmějí
            # zaměňovat —
            # (1) kalibrační poziční kontrola je nefunkční
            #     (funkcni=False ve validačním JSON, A.1 §2):
            #     vliv pozice nelze vyloučit;
            # (2) degenerace poziční nuly TOHOTO běhu se počítá
            #     empiricky z perm_stats_pos (pravidlo A.1 §2:
            #     podíl párů ve skupinách se 2 různými V < 0,05
            #     nebo podíl permutovatelných párů < 0,05).
            # Žádný poziční výsledek nerozhoduje o verdiktu.
            poz_stat = poz.get("perm_stats_pos", {})
            poz_podil = poz_stat.get(
                "podil_paru_permutovatelnych", 0.0)
            poz_podil_v = poz_stat.get(
                "podil_paru_s_2_ruznych_V", 0.0)
            poz_degenerovana = bool(
                poz_podil < 0.05 or poz_podil_v < 0.05)
            kalib_pozicni = validace["validace"][rodina][
                prepis].get("pozicni", {})
            kalib_funkcni = bool(
                kalib_pozicni.get("funkcni", False))
            if poz_degenerovana:
                poz_text = ("Poziční nula tohoto běhu je "
                            "degenerovaná (podíl párů ve "
                            "skupinách se 2 různými V = %.4f); "
                            "kalibrační poziční kontrola zůstává "
                            "nefunkční, takže vliv pozice nelze "
                            "vyloučit." % poz_podil_v)
            else:
                poz_text = ("Poziční nula tohoto běhu "
                            "degenerovaná není (podíl párů ve "
                            "skupinách se 2 různými V = %.4f); "
                            "kalibrační poziční kontrola zůstává "
                            "nefunkční, takže vliv pozice nelze "
                            "vyloučit." % poz_podil_v)
            zmrazene = manifest["zmrazene_kontroly"][rodina][prepis]
            verdikt, detail = verdikt_bunky(
                prim["dll_star"], prim["null_star"], zmrazene,
                prahy)
            hodnoceni.setdefault(rodina, {})[prepis] = {
                "dll": prim["dll"],
                "dll_star": prim["dll_star"],
                "sens": prim["sens"],
                "ll0": prim["ll0"],
                "ll1": prim["ll1"],
                "null": prim["null"],
                "null_star": prim["null_star"],
                "boot": prim["boot"],
                "boot_star": prim["boot_star"],
                "per_folio": prim["per_folio"],
                "perm_stats": prim.get("perm_stats"),
                "n_eval": prim["n_eval"],
                "n_train": prim["n_train"],
                "verdict_detail": detail,
                "verdikt": verdikt,
                "kontrasty": {
                    "bwd": vyber_kontrast(vzad),
                    "fwd_pos": vyber_kontrast(poz),
                },
                "diagnostika": {
                    "pozicni_kalibracni_funkcni": kalib_funkcni,
                    "pozicni_degenerovana_nula": poz_degenerovana,
                    "pozicni_podil_permutovatelnych": poz_podil,
                    "pozicni_podil_paru_s_2_ruznych_V":
                        poz_podil_v,
                    "pozicni_perm_stats": poz.get("perm_stats"),
                    "pozicni_perm_stats_pos": poz_stat,
                    "poznamka": poz_text + " Poziční výsledek "
                                "o verdiktu nerozhoduje."},
            }
            print("  fwd dll*=%.4f (null* [%.4f, %.4f]; boot* "
                  "95%% [%.4f, %.4f]) verdikt=%s; pozicni "
                  "degenerovana=%s; kalibracni pozicni "
                  "funkcni=%s"
                  % (prim["dll_star"], prim["null_star"]["p2.5"],
                     prim["null_star"]["p97.5"],
                     prim["boot_star"]["p2.5"],
                     prim["boot_star"]["p97.5"], verdikt,
                     poz_degenerovana, kalib_funkcni), flush=True)

    # --- rodinné a celkový verdikt ---
    verdikty_rodin = {}
    duvody_rodin = {}
    for rodina in ("i", "e"):
        vz, vi = (hodnoceni[rodina][p]["verdikt"]
                  for p in ("ZL3b", "IT2a"))
        dz, di = (hodnoceni[rodina][p]["dll_star"]
                  for p in ("ZL3b", "IT2a"))
        v, duvod = verdikt_rodiny(vz, dz, vi, di)
        verdikty_rodin[rodina] = v
        duvody_rodin[rodina] = duvod
    if all(v == "PODPOŘENO" for v in verdikty_rodin.values()):
        celkovy = "PODPOŘENO"
    elif all(v == "NEPODPOŘENO" for v in verdikty_rodin.values()):
        celkovy = "NEPODPOŘENO"
    else:
        celkovy = "NEROZHODNUTO"

    vystup = {
        "test": "kody-ukonu-hodnoceni",
        "kriteria": zamceny_soubor,
        "manifest": os.path.basename(args.manifest),
        "manifest_sha256": sha256_souboru(args.manifest),
        "prostredi": verze_prostredi(),
        "validacni_skript_sha256":
            manifest["validacni_skript"]["sha256"],
        "hodnotici_skript_sha256":
            manifest["hodnotici_skript"]["sha256"],
        "importovane_moduly_sha256": {
            nazev: zaznam["sha256"]
            for nazev, zaznam in
            manifest.get("importovane_moduly", {}).items()},
        "kalibracni_folia": kalib,
        "hodnotici_folia": hodnot,
        "prahy": prahy,
        "zmrazene_kontroly_pouzite":
            manifest["zmrazene_kontroly"],
        "pocty_paru": ocek["pocty_paru"],
        "trojice": ocek["trojice"],
        "hodnoceni": hodnoceni,
        "verdikt_rodiny": verdikty_rodin,
        "duvod_rodiny": duvody_rodin,
        "verdikt": celkovy,
        "poznamka": ("Kalibrační poziční kontrola je nefunkční "
                     "(A.1); degenerace poziční nuly hodnoticího "
                     "běhu se počítá zvlášť pro každou buňku "
                     "a je uvedena v její diagnostice. Ani kladný "
                     "primární výsledek neprokazuje konkrétní "
                     "úkon/pojem, překlad, dataci ani původ."),
    }
    with open(vystup_json, "w", encoding="utf-8") as fh:
        json.dump(vystup, fh, ensure_ascii=False, indent=1)
    with open(vystup_md, "w", encoding="utf-8") as fh:
        fh.write(zprava_md(vystup))
    print("verdikt rodiny: %s celkem: %s"
          % (verdikty_rodin, celkovy), flush=True)
    print("zapsáno %s a %s"
          % (vystup_json, vystup_md), flush=True)
    return vystup


def zprava_md(vystup):
    """Krátká zpráva z JSON (ruční přepis se nedělá)."""
    radky = ["# Hodnocení kódů úkonů (#18) — Dodatek B",
             "",
             "Kritéria: %s" % vystup["kriteria"],
             "Manifest: %s (SHA-256 %s)"
             % (vystup["manifest"], vystup["manifest_sha256"]),
             "Prostředí: Python %s, NumPy %s, SciPy %s"
             % (vystup["prostredi"]["python"],
                vystup["prostredi"]["numpy"],
                vystup["prostredi"]["scipy"]),
             "",
             "## Verdikt",
             "",
             "Celkový verdikt: **%s**" % vystup["verdikt"],
             "",
             "Rodiny: i = %s, e = %s"
             % (vystup["verdikt_rodiny"]["i"],
                vystup["verdikt_rodiny"]["e"]),
             ""]
    for rodina in ("i", "e"):
        radky.append("## Rodina %s — %s"
                     % (rodina, vystup["verdikt_rodiny"][rodina]))
        radky.append("")
        for prepis in ("ZL3b", "IT2a"):
            bunka = vystup["hodnoceni"][rodina][prepis]
            radky.append(
                "- %s: ΔLL* = %.4f, 95%% interval nuly "
                "[%.4f, %.4f], verdikt %s"
                % (prepis, bunka["dll_star"],
                   bunka["null_star"]["p2.5"],
                   bunka["null_star"]["p97.5"],
                   bunka["verdikt"]))
            diag = bunka["diagnostika"]
            radky.append(
                "  Poziční diagnostika: kalibrační kontrola "
                "funkční=%s; nula tohoto běhu degenerovaná=%s "
                "(podíl párů ve skupinách se 2 různými V = %.4f)"
                % (diag["pozicni_kalibracni_funkcni"],
                   diag["pozicni_degenerovana_nula"],
                   diag["pozicni_podil_paru_s_2_ruznych_V"]))
            kontr = bunka["kontrasty"]
            radky.append(
                "  Zpětný kontrast: ΔLL* = %.4f, 95%% interval "
                "nuly [%.4f, %.4f]; poziční kontrast: ΔLL* = "
                "%.4f, 95%% interval nuly [%.4f, %.4f]"
                % (kontr["bwd"]["dll_star"],
                   kontr["bwd"]["null_star"]["p2.5"],
                   kontr["bwd"]["null_star"]["p97.5"],
                   kontr["fwd_pos"]["dll_star"],
                   kontr["fwd_pos"]["null_star"]["p2.5"],
                   kontr["fwd_pos"]["null_star"]["p97.5"]))
        radky.append("")
    radky.append("Poznámka: " + vystup["poznamka"])
    radky.append("")
    radky.append("Všechny hodnoty včetně nul, intervalů, úplných "
                 "perm_stats a tabulek po foliích jsou "
                 "v doprovodném JSON.")
    radky.append("")
    return "\n".join(radky)


if __name__ == "__main__":
    main()
