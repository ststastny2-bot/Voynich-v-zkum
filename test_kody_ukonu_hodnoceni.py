#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hodnoticí běh kódů úkonů (#18) — NÁVRH podle Dodatku B.

Stav: NÁVRH K POSOUZENÍ, nikoli zamčená kritéria. Skript NEPOBĚŽÍ,
dokud není Dodatek B zamčen: stráž (d) odmítne běh, jestliže
manifest neuvádí stav Dodatku B „ZAMČENO" s existujícím zamčeným
souborem kritérií a souhlasícím hashem. Do té doby skript pouze
ověří stráže a skončí — bez čtení hodnoticích dat.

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
- Rozhodovací pravidla (Dodatek B §2, rozhodnutí Adama
  26. 12. 2026):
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
  - Poziční kontrola zůstává nefunkční (degenerovaná nula,
    známé omezení z A.1): její výsledek se pouze hlásí,
    o verdiktu nerozhoduje.
- Výstup (až po odemčení): nové soubory
  test-kody-ukonu-hodnoceni.json a test-kody-ukonu-hodnoceni.md
  s vlastními názvy; starý běh ani validační JSON se nikdy
  nepřepisují. Při selhání kterékoli stráže se skript zastaví,
  vypíše překážku a neprovede žádný částečný výpočet.

Vstupní stráže PŘED jakýmkoli čtením hodnoticích dat:
  (a) zmrazený validační JSON: verdikt_validace == VALIDOVÁNO
      a všechny 4 buňky valid;
  (b) SHA-256 všech souborů uvedených v manifestu souhlasí
      (jde o hashování bajtů, ne o čtení obsahu folií);
  (c) seznamy folií v manifestu se přesně rovnají zmrazeným
      seznamům v test-kody-ukonu.json a jsou disjunktní;
  (d) ZÁMEK: Dodatek B musí být zamčen (viz výše);
  (e) výstupní soubory dosud neexistují (žádné přepsání
      starého běhu).
Teprve po všech strážích se parsují data; počty trojic a párů
a množiny folií se pak ověří proti manifestu a při neshodě
se běh zastaví bez verdiktu.
"""

import argparse
import ast
import hashlib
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
    """Stráž (d): ZÁMEK — Dodatek B musí být zamčen."""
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
    straz_validace(manifest, repo)
    straz_hashe(manifest, repo, skript_cesta)
    zmrazeny = straz_folia(manifest, repo)
    zamceny_soubor = straz_zamek(manifest, repo)
    straz_vystupy(vystup_json, vystup_md)
    print("Všechny stráže prošly — teprve nyní se čtou data.",
          flush=True)

    # --- import zamčených funkcí (modul se nemění, main_original
    # se nikdy nevolá). Parserové moduly se předem načtou
    # z adresáře repozitáře, aby se nepoužila jiná kopie.
    sys.path.insert(0, repo)
    import test_parser_oprava2  # noqa: F401
    import test_karel_rl  # noqa: F401
    import test_kody_ukonu_dodatekA as VA

    if os.path.abspath(VA.__file__) != os.path.abspath(
            os.path.join(repo, "test_kody_ukonu_dodatekA.py")):
        selhani("načten jiný validační skript než z repozitáře: "
                "%s" % VA.__file__)

    # --- parsování a ověření počtů (trénink jen na 19) ---
    kalib = manifest["kalibracni_folia"]
    hodnot = manifest["hodnotici_folia"]
    ocek = manifest["ocekavane_pocty"]
    data = {}
    pary = {}
    for prepis in ("ZL3b", "IT2a"):
        cesta = os.path.join(repo, "data", prepis + "-n.txt")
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
            # poziční kontrola: pouze diagnostika; funkční jen
            # když není degenerovaná nula (A.1 §2).
            poz_stat = poz.get("perm_stats_pos", {})
            poz_podil = poz_stat.get(
                "podil_paru_permutovatelnych", 0.0)
            poz_podil_v = poz_stat.get(
                "podil_paru_s_2_ruznych_V", 0.0)
            poz_degenerovana = bool(
                poz_podil < 0.05 or poz_podil_v < 0.05)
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
                "n_eval": prim["n_eval"],
                "n_train": prim["n_train"],
                "verdict_detail": detail,
                "verdikt": verdikt,
                "diagnostika": {
                    "bwd_dll": vzad["dll"],
                    "bwd_dll_star": vzad["dll_star"],
                    "bwd_null_star": vzad["null_star"],
                    "fwd_pos_dll": poz["dll"],
                    "fwd_pos_dll_star": poz["dll_star"],
                    "fwd_pos_null_star": poz["null_star"],
                    "pozicni_degenerovana_nula": poz_degenerovana,
                    "pozicni_podil_permutovatelnych": poz_podil,
                    "pozicni_podil_paru_s_2_ruznych_V":
                        poz_podil_v,
                    "pozicni_funkcni": False,
                    "poznamka": "Poziční kontrola je nefunkční "
                                "(degenerovaná nula, známé "
                                "omezení z A.1); její výsledek "
                                "o verdiktu nerozhoduje."},
            }
            print("  fwd dll*=%.4f (null* [%.4f, %.4f]; boot* "
                  "95%% [%.4f, %.4f]) verdikt=%s; pozicni "
                  "degenerovana=%s"
                  % (prim["dll_star"], prim["null_star"]["p2.5"],
                     prim["null_star"]["p97.5"],
                     prim["boot_star"]["p2.5"],
                     prim["boot_star"]["p97.5"], verdikt,
                     poz_degenerovana), flush=True)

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
        "validacni_skript_sha256":
            manifest["validacni_skript"]["sha256"],
        "hodnotici_skript_sha256":
            manifest["hodnotici_skript"]["sha256"],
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
        "poznamka": ("Poziční kontrola je nefunkční "
                     "(degenerovaná nula, A.1); ani kladný "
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
        radky.append("")
    radky.append("Poznámka: " + vystup["poznamka"])
    radky.append("")
    radky.append("Všechny hodnoty včetně nul, intervalů a tabulek "
                 "po foliích jsou v doprovodném JSON.")
    radky.append("")
    return "\n".join(radky)


if __name__ == "__main__":
    main()
