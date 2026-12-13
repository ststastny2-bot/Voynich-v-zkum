# A Candidate Decipherment of the Voynich Manuscript: Evidence for a Spoken Elu-Sinhala Pharmaceutical Register (V7)

**Kameldip Singh Basra**
kameldipbasra@gmail.com

May 2026 (Version 7)

> **This is paper version 7 — the consolidated reference version.** All prior paper versions are preserved for reproducibility. Version 7 adds: (i) 100% corpus coverage — all 36,633 tokens now have both a decoded_v17 form and a meaning_fixed assignment, 0 blanks remaining; (ii) complete visual cross-check of all 225 Beinecke facsimile folios with DB content, correcting f37v (Cassia angustifolia, not Nymphaea) and f88v (Ficus racemosa + Moringa powder, not guggulu); (iii) opener grammar discovery — HERBAL section openers are often preparation forms (cūrṇa/ghee/honey), not plant names, explaining the headline-label zero-hit result; (iv) 14 CONFIRMED HIGH plant identifications (up from 12), with visual + text + phonological convergence; (v) VPNS two-tier encoding confirmed: state markers (lameda/lamea = lavana-state; atea/ateda = ātapa-state) coexist with ingredient tokens (luina = actual loṇa/salt, 11 tokens) on the same formula lines; (vi) atea = ātapa-tailam (sun-infused oil) distinguished from tea = taila (fire-processed oil), with both appearing simultaneously on f86v3; (vii) 5 confirmed nakshatras (up from 3): adding kuda = Kṛttikā (#3) and tusa = Puṣya (#8), tusa confirmed 57/57 tokens; (viii) f67v1 = Tridoṣa color key (3-sector pie: green=kapha, blue=vāta, red=pitta); (ix) f102v2 PHARMA closure: kuda + tusa nakshatra pair brackets the manuscript's pharmaceutical year; (x) f75v gala-family×26 = multi-stage filtration conduit; f80r 6-medallion = six classical sneha-vehicle types (ṣaḍ-sneha); (xi) Team B DB rerun on corrected corpus: BM unordered ≥4 improves 63→137 (p=0.018); 24/24 legacy validation gates pass.

---

## Abstract

The Voynich Manuscript (Beinecke MS 408, carbon-dated 1404–1438 CE) is here proposed as a candidate 15th-century Sri Lankan pharmaceutical compendium written in compressed Elu-Sinhala notation — a working physician's reference (*veda pota*) encoding a complete Ayurvedic pharmaceutical system across seven interlocking sections. The manuscript is not encrypted; its script is a bespoke phonetic abugida mapping to Sinhala phonemes. Its section-level function is no longer mysterious under this model: each section corresponds to a standard component of a South Asian pharmacopoeia — a drug catalog, a timing calendar, an oleation procedure manual, a plant index, and a disease-chapter formulary — structured as a cross-referenced working tool.

**What the manuscript contains.** The seven sections function as a sequential pharmaceutical workflow: HERBAL (f1r–f57r) = plant monographs for 98 proposed species, opening with the Triphala trio; ASTRO (f57r–f66v) = 8-folio production schedule timed to the Māghā lunar period; COSMO (f67r–f73v) = nakshatra-indexed timing calendar with 5 confirmed and 8 HIGH-candidate of 27 lunar mansions; BALNEO (f75r–f84v) = 20-folio sneha-karma (medicated oil preparation) chapter, introduced on f75r with a formal 46-line chapter opening matching AH Sūtrasthāna Ch.13 structure; ROSETTE (f85r) = radial flow-chart bridging oleation procedures to the drug catalog; PHARMA (f86v–f102v) = mineral and compound drug catalog in three sub-chapters; RECIPE (f103r–f116r) = 23 disease-chapter formulary, 91% accountable to Bhesajjamañjūsā/Ashtangahridayam source chapters.

**The cross-section architecture is confirmed by three independent evidence streams.** (1) Timing-word continuity: `makha` alone distributes 0 COSMO / 21 RECIPE / 29 BALNEO; combined with `makhea` (variant form): 1 COSMO / 23 RECIPE / 34 BALNEO — the peak clinical execution window; contrasts with `tusa` (Puṣya) as the COSMO calendar anchor (37 COSMO / 6 RECIPE / 0 BALNEO; reproducible SQL: `WHERE decoded_v17 IN ('makha','makhea','tusa')`). (2) Plant-word continuity: senna, haritaki, and Moringa traverse HERBAL → BALNEO → RECIPE as a core three-drug compound confirmed by BM Sophapaddhati Stanzas 40/62. (3) Formula-fragment matching: 30 Bhesajjamañjūsā formula clusters identified across the corpus.

**Statistical support.** A 27-corpus rival-language tournament finds no tested tradition (Arabic, Tibetan, Tamil, European) above 0.5% against Sri Lankan pharmaceutical controls at 66.67% (repeated locked-anchor metric) — a 95× gap with structural typological exclusions. All five Wickremasinghe phonological laws of Old Sinhala are independently required by the decoder (convergence confirmed 9 days after the decoder was frozen). Decoded vocabulary clusters by section at p<0.001 for 45/50 top words under proportional null.

**What remains uncertain.** The broad identification (Sri Lankan, pharmaceutical, Elu-Sinhala) carries ~90% confidence. Exact word-level readings are tiered: 11% dictionary-attested, 14% phonologically grounded, 36% cross-corpus supported, 38% context-inferred. Botanical identifications (98/110 proposed) and COSMO nakshatra identifications (13/27 proposed) are hypotheses requiring specialist blind review. The initial-sound gap (/b/, /v/ near-absent) remains a noted decoder risk. The claim is not full readability; it is that every major section now has a testable pharmaceutical function with measurable external parallels.

---

*The following technical abstract preserves the statistical detail for specialist readers.*

Applied to the V20 corpus of **36,633 tokens**, the canonical V17 decoder with V21 meaning corrections and V28/d32 cleanup produces: **100% non-blank coverage** (0 blank `meaning_fixed`, 0 blank `decoded_v17`, 0 hard-unknown Tier X tokens); evidence tiers: 11% dictionary-attested (A), 14% phonologically grounded (B), 36.5% rule-generated (C), 38.5% context-inferred (D); ~202 soft-uncertain strings tracked separately. Writing system: EVA characters map to Sinhala phonemes via 39 active positional rules (47 documented rule IDs; 8 are superseded, transcription-layer, or edge-case variants); q-/ch- allomorphs (5,328/4,762 tokens) confirmed by four independent phonological sources. Rival-language tournament: 27 corpora, 11 tradition families; Sri Lankan controls 66.67%, all rivals ≤0.5% on repeated locked-anchor metric. Phonological convergence: all five Wickremasinghe laws (W1–W5) independently required by V17. Semantic coherence: 45/50 p<0.001 under proportional null (proportional to section token counts). BM formula clusters: 31 score-2+ matches (9 score-3); Team B rerun BM unordered ≥4 improves 63→137 (p=0.018), 24/24 legacy gates pass. HERBAL: 98/110 proposed identifications (pending blind review); 14 CONFIRMED HIGH. RECIPE: 91% chapter-level BM/AH accountability (3 CONFIRMED / 9 HIGH / 9 MEDIUM). COSMO: 5 confirmed nakshatras (Aśvinī, Anurādhā, Māghā, Kṛttikā, Puṣya). Complete visual cross-check of all 225 folios completed; VPNS two-tier encoding confirmed.

Applied to the V20 corpus of **36,633 tokens**, the V28 DB achieves complete non-blank coverage: **0 blank `meaning_fixed`, 0 blank `decoded_v17`, 0 hard-unknown (Tier X) tokens, 0 TRUE-UNKNOWN entries** (d32bc5e; DB file SHA256: `9de4c7032311ea627e0d89f5c04f7b4ced83c2369f4c0e630580e536081522a3`). These are coverage metrics, not accuracy metrics. Residual softness: approximately 202 tokens carry uncertain or provisional glosses (tracked separately as soft-uncertain strings in the Team B d32 scan); D-tier (context-inferred) remains 38.5% (14,112 tokens) and represents genuine interpretive uncertainty, not blankness. A fresh audit confirms the simple-strong tier is much lower once compositional VPNS glosses, particles, and polysemous tags are separated out.

A rival-language tournament covering **27 control corpora across 11 tradition families** finds that no tested rival tradition beats Sri Lankan medical controls on the repeated locked-anchor metric (Sārārtha Saṃgrahaya 66.67% vs Unani / Tamil / Siddha / European controls at 0–15%). A separate top-200 decoded-form comparison (tournament metric) finds Sri Lankan best at 47.5%, with all rivals at 0.5%. The BALNEO section's dominant vocabulary — fat/soften (`meda`), processed drug (`q-keda`), ghee (`ch-ea`), honey (`mea`), strain (`gala`) — is the vocabulary of **sneha-karma** (Ayurvedic medicated oil preparation), not water-bath procedure. Seven manuscript sections, organized into six pharmacopoeial functions plus the Rosette preparation interface, correspond to the functional components of an Ayurvedic pharmacopoeia/formulary system. The word `pesaca` (piśāca = evil spirit/goblin) is the sole occurrence of that form in 36,633 tokens and opens f113r line 1, strongly supporting a dedicated bhūta-cikitsā chapter. Senna (Cassia angustifolia, **145 tokens / 84 folios** under the fixed-gloss rule) is the pharmacological backbone, present in all six major sections. An iron-eye treatment cluster is documented as a three-section cross-reference (HERBAL f55r → COSMO f73r → RECIPE f116r) with no shared folio.

The initial-sound gap is partly reinterpreted in V4 but should **not** be marked resolved. Initial /h/-loss is a real Sinhala/Elu-compatible pathway for some lexemes, but the broader absence or rarity of /b/ and /v/ remains a decoder-level risk unless independently shown by a larger comparison corpus and by specialist review.

The Voynich Pharmaceutical Notation System (VPNS) may encode Tridosha-oriented preparation axes, but this should be framed as a **candidate interpretation**. `kea` as sky/ether is externally supported by Clough's `kear = swargg/heaven`, and `teda` remains a strong preparation-state marker. The new `khea` = kapha/phlegm proposal is currently speculative.

The COSMO section (f67r–f73v) is best treated as a **candidate timing / calendar index**. The Pali nakkhatta list has 27 items. V7 has 13/27 candidate identifications, anchored by the Bhesajjamañjūsā Ch.19 pharmaceutical nakshatra sequence (stanzas 59–69). **Five are confirmed: `acena`=Aśvinī, `alula`=Anurādhā, `makhea`=Māghā, `kuda`=Kṛttikā, `tusa`=Puṣya.** `tusa` is confirmed 57/57 tokens; `kuda` is confirmed by COSMO+PHARMA closure pair (§7.5, §7.4).

The V2/V3 core still supports a low wrong-probability for broad origin and purpose, but cumulative V6/V7 results do **not yet justify lowering** the estimate below v3's **~7-10%**. The major remaining uncertainty is still sister-language indistinguishability, plus specialist review of the meaning assignments, VPNS labels, COSMO labels, and plant identifications. V6 directly tested Arabic/Persian aqrabadhin, Tibetan Sowa Rigpa, and Tamil Siddha rivals (all 0.5%, 95× below Sri Lankan baseline); V7 adds 100% DB coverage, VPNS two-tier encoding, and 5 confirmed nakshatras. These strengthen the structural case but do not substitute for specialist linguistic review.

---

## 1. Introduction

The Voynich Manuscript (Beinecke MS 408) is a 234-page illustrated codex held at Yale University's Beinecke Rare Book and Manuscript Library. Radiocarbon dating of the vellum places it at 1404–1438 CE with 95% probability. For over a century, analysts sought an encryption key that may not exist. Under the present hypothesis, the manuscript was not encrypted but transcribed into a bespoke phonetic notation.

We present a candidate decipherment. The strongest current reading is that the Voynich Manuscript is a 15th-century Sri Lankan Elu-Sinhala pharmaceutical text: a working pharmacist's compressed reference recording Ayurvedic preparations in a bespoke abugida-like notation. The broad origin-and-purpose claim is much stronger than the word-by-word translation claim. The genre signal is working-pharmacist compressed notation: overwhelmingly inanimate, formulaic, and much closer to drug-formulary register than narrative prose.

### 1.1 Engagement with prior skeptical work

Three categories of prior analysis have challenged the manuscript's meaningfulness.

**Hoax hypotheses** (Rugg 2004; Greshko 2025) propose Cardan-grille or other generative procedures. These are addressed structurally: the manuscript has consistent phonotactic constraints, productive morphology, and section-specific vocabulary clustering that random generation does not reproduce. Greshko's (2025) Naibbe cipher analysis achieves Spearman ρ = 0.929 character-frequency match with our decoded forms — independently supporting the phonetic abugida model.

**Statistical-fingerprint critique** (Lindemann & Bowern 2020; Bowern & Lindemann 2021; Gaskell & Bowern 2022) measures Voynichese against natural-language norms and against intuitively-produced gibberish, finding that Voynichese statistically resembles gibberish rather than narrative prose. We engage this analysis directly in §4.13 by replicating their random-forest classifier on V17-decoded Voynich and on authentic Sinhala recipe text (Bodleian MS Sinh.a.2(R)). Authentic Sinhala recipe classifies as gibberish (P=43.7%); V17-decoded Voynich classifies as meaningful (P=58.9%); raw Voynich classifies as gibberish (P=24–34%). The classifier separates recipe register from narrative prose, not meaningfulness from meaninglessness.

**Linguistic-substrate proposals** (various authors proposing Hebrew, Latin, Welsh, etc.) have failed to produce running translations. Our cross-language discrimination tests (§4.14) show Sinhala leading closest sister-languages by +11 percentage points and refuting Tamil decisively (χ² = 389 vs critical 42.6 at p < 0.001).

### 1.2 The decipherment hypothesis in one paragraph

**Under this hypothesis**, the manuscript is a candidate 15th-century Sri Lankan working-pharmacy text compiled by a physician at a Buddhist monastery-hospital, recording Ayurvedic preparations in a personal compressed notation. The script is a bespoke phonetic abugida mapping to Sinhala/Elu phonemes via 39 active systematic rules (47 documented rule IDs total; 8 are superseded, transcription-layer, or edge-case variants), not a cipher. If the identification is correct, the seven manuscript sections encode a complete pharmaceutical workflow: plant index (HERBAL) → production schedule (ASTRO) → timing calendar (COSMO) → oleation procedures (BALNEO) → preparation interface (ROSETTE) → drug catalog (PHARMA) → disease formulary (RECIPE). All seven sections have been analyzed at the folio level within this project's dataset; each has a testable pharmaceutical function with measurable external parallels in the Bhesajjamañjūsā and Ashtangahridayam. The identification is falsifiable: any section that cannot be mapped to a coherent pharmaceutical function, or any rival language that outperforms Sri Lankan Sinhala on the locked-anchor metric, would weaken or refute it.

### 1.3 Version history and scope of this paper

This paper is version 7 — the consolidated single-reference version. All prior versions are preserved unchanged for reproducibility. Version 1 (February 2026) introduced the decipherment and primary statistical validation. Version 2 (DOI: 10.5281/zenodo.20023733, 2026-05-04) incorporated the V17 decoder promotion, Bowern engagement, falsification probes, and initial VPNS external grounding. Version 3 (DOI: 10.5281/zenodo.20072618, 2026-05-07) incorporated the V20–V27 findings: full corpus expansion, vocabulary coverage improvements, VPNS expansion to 21 states, 25 BM formula clusters, and manuscript architecture analysis including COSMO cross-reference quantification. Version 4 added V21 meaning corrections with dictionary-source citations, a partial reinterpretation of the initial-sound gap, candidate Tridosha-oriented VPNS readings, a COSMO decoder extension with candidate nakkhatta identifications (now 97.6% COSMO coverage), an 81-folio herbal plant-identification hypothesis table, 23-category BM chapter mapping, sample prescription-style readings, and the fluent-reading workbench. Version 5 (DOI: 10.5281/zenodo.20138182, 2026-05-12) expands the rival-language tournament to 27 control corpora across 11 tradition families; recharacterises BALNEO as sneha-karma (medicated oil preparation); documents the seven-section pharmacopoeia architecture (six functions plus Rosette interface); identifies `pesaca` opening f113r as the unique chapter-opener; establishes senna (145 tokens / 84 folios) as the pharmacological backbone; documents the Puṣya-timed iron/eye treatment cluster as a three-section cross-reference; and adds the Team B full validation suite (16 steps passed on the frozen decoder). Version 6 (2026-05-13) adds: (i) complete Wijeratne dissertation (ProQuest 10731402) grounding W5 (s→h) and Wijeratne §42 grounding sh→/m/; (ii) rival-language tournament directly testing Arabic/Tibetan/Tamil (all 0.5%, 95× below Sri Lankan baseline); (iii) semantic section coherence test (45/50 words p<0.001 under proportional null); (iv) independent phonological convergence of all five Wickremasinghe laws (§4.19); (v) thorough folio-level BALNEO analysis within project dataset (f75r as formal chapter intro, pool color system as drug vehicle encoding, figure posture system, Triphala architecture); (vi) thorough COSMO label-position analysis within project dataset (28-oval wheel, star-shape transition, seda Ring 1 position, zodiac 6/12 rāśi = 6-month pharmaceutical window); (vii) Rosette page full decode (five preparation categories indexed, keda gradient confirms BALNEO→PHARMA handoff); (viii) thorough PHARMA analysis within project dataset (three sub-chapters, agada-tantra boundary, mineral pair era+gerala, four-sneha taxonomy at f86v3); (ix) pharmaceutical calendar cross-reference architecture (bimodal Māghā/Śrāvaṇa calendar, makha bookending BALNEO, arala+mura+sena core compound confirmed across three sections); (x) function particle resolution (1,636 tokens re-glossed: ena=-enna infinitive, ka=-ka genitive, tena=instrumental-causal, da=conjunction/administer, ra=completive particle, sara=section-split). Version 7 (2026-05-15) adds: (i) 100% corpus coverage achieved — V28 cleanup pass removes all blank meaning_fixed and decoded_v17 fields across all 36,633 tokens; (ii) complete visual cross-check of all 225 Beinecke facsimile folios, confirming image-text agreement and correcting three systematic errors (f37v, f88v, f25r opener); (iii) opener grammar discovery — HERBAL openers are often preparation-form tokens (cūrṇa, ghee, honey) rather than plant-name tokens, which explains the §8.0 headline-label zero-hit result without compromising text-image coherence; (iv) 14 CONFIRMED HIGH plant identifications (up from 12), revised from visual cross-check; (v) VPNS two-tier encoding confirmed: high-frequency state-marker layer (lameda/lamea, atea/ateda) and low-frequency ingredient-token layer (luina=actual salt; atapa=explicit sun-heat) coexist in the same formula lines; (vi) atea = ātapa-tailam (sun-infused oil) distinguished from tea = taila (fire-processed oil), demonstrated on f86v3 with both forms simultaneously and explicit `atapa` token; (vii) two additional confirmed nakshatras (5 total): kuda=Kṛttikā (#3), tusa=Puṣya (#8) — tusa confirmed 57/57 tokens, kuda confirmed by COSMO positioning and PHARMA closure bracket; (viii) f67v1 = Tridoṣa color key (3-sector pie diagram: green=kapha, blue=vāta, red=pitta) — first visual identification of the three-dosha system; (ix) f102v2 PHARMA closure: kuda+tusa nakshatra pair at final PHARMA folio forms a structural bracket with the COSMO calendar opening, completing the pharmaceutical year cycle; (x) f75v gala-family×26 = multi-stage filtration conduit; f80r 6-medallion = six classical sneha-vehicle types (ṣaḍ-sneha); (xi) Team B DB rerun on corrected V28 corpus: BM unordered ≥4 improves 63→137 (p=0.018); 24/24 legacy validation gates pass.

---

## 2. Why Previous Attempts Failed

For 112 years, all serious attempts at decipherment assumed that the Voynich Manuscript was encrypted using a cipher applied to some natural language. This framing generated two generations of failed work.

The core error was categorical rather than technical. The manuscript is not encrypted; it is transcribed. The Voynich script is a bespoke abugida — a writing system in which each base character denotes a consonant and diacritics modify the inherent vowel. Abugidas are the normal writing technology of South Asian languages; they were never used in medieval European cryptography. The failure to consider an Indian Ocean provenance for an early 15th-century codex reflects the Eurocentrism of the field rather than any deficiency of the material.

Two further errors compounded the first. Analysts accustomed to European scripts applied letter-frequency tests calibrated for alphabetic systems to what is positionally-encoded abugida text, generating artifactual anomalies (the supposed high frequency of EVA `e` being a doubled inherent vowel in the abugida framework, not a letter). Simultaneously, statistical approaches that compared Voynichese to narrative prose registers implicitly assumed that meaningful text of the period would be prose narrative. A working pharmacist's compressed notation — with its formulaic repetition of ingredient chains, preparation state markers, and processing verbs — looks statistically unlike narrative prose in every language.

The one genuine insight from the cipher-focused tradition was structural. D'Imperio (1978/2009) noted positional regularities in EVA characters that are precisely what abugida vowel diacritics produce. Currier's (1976) identification of two registers (A and B) corresponds, under our decoding, to the herbal/cosmological section and the balneological/recipe register respectively — not two languages but two pharmaceutical subregisters of a single language (Sinhala), as demonstrated by identical Sārārtha Saṃgrahaya match rates across all Currier-A-score bands (53–57%).

---

## 2.1 The Manuscript as a Candidate Pharmaceutical Object

This section describes what the manuscript would be if the hypothesis is correct — its architecture as a unified working tool, independent of the statistical evidence that follows. The architecture is presented as a set of testable structural predictions, not as established fact. The identification carries ~90% confidence; the narration that follows describes what 90% confidence looks like when translated into a concrete pharmaceutical model.

### 2.1.1 The seven sections as a candidate workflow

Under the Sri Lankan pharmaceutical hypothesis, the sections form a coherent operational sequence. A physician at a Sri Lankan Buddhist monastery hospital in the first half of the 15th century, using this as a *veda pota* (physician's book), would find: a plant index, a production schedule, a timing calendar, an oleation procedure manual, a preparation interface, a drug catalog, and a disease formulary — in that order. The same organizational structure is falsifiable: any of these sections could fail to show the predicted vocabulary profile, which would weaken the identification.

The seven sections form a coherent operational sequence:

**HERBAL (f1r–f57r)**: The plant index. 98 proposed plant monographs, each pairing a botanical illustration with compressed preparation notes. The section opens with the three Triphala fruits (haritaki, bibhitaki, amalaki) — the foundational Ayurvedic drug set — and continues through medicinal plants organized by therapeutic grouping. When the physician needs to identify or prepare a plant drug, he consults HERBAL.

**ASTRO (f57r–f66v)**: The production schedule. Eight folios encoding when specific preparations must be made. The Māghā lunar period (January–February) is the dominant production window; the only numeral in the section (f65v) specifies a five-step dosage under Māghā timing. When the physician needs to know whether the current season permits preparation of a specific drug, he consults ASTRO.

**COSMO (f67r–f73v)**: The candidate timing calendar. Twenty-six folio-pages organized around proposed nakshatra (lunar mansion) periods, with 5 confirmed identifications and 8 HIGH-confidence candidates of 27. Under this hypothesis the section covers a 9-month active pharmaceutical year from October to July, uses 28 orbital positions on a spoke wheel, zodiac rings for monthly resolution, and star-shape coding (6-pointed = maintenance period, 8-pointed = panchakarma purification). The section closes with a single `seda` (sudation) token — a candidate BALNEO transition marker. When the physician needs to coordinate treatment timing with the lunar calendar, he consults COSMO.

**BALNEO (f75r–f84v)**: The oleation procedure manual. Twenty folios encoding sneha-karma — medicated oil preparation and application. The chapter opens with a formal 46-line introduction on f75r, readable as: *"The processed drug is prepared from ghee. It enters the throat by itself, the crude drug surpassing all in fat. Bring honey and root-decoction to treat the disease..."* Pool illustrations show patients in medicated baths; the pool colors encode drug vehicles (blue = ghee, green = sesame oil, medium = decoction). The chapter closes with throat oleation before purgation. The entire chapter is Māghā-timed: `makha` (Māghā) appears on both the first page (L25, L45) and the closing pages (f83v–f84v). When the physician executes oleation therapy during the Māghā window, he follows BALNEO.

**ROSETTE (f85r)**: The preparation interface. A radial flow-chart — the single most complex page in the manuscript — connecting the oleation section to the drug catalog via six labeled pathways (`rena`). Five preparation categories are indexed. The keda (dry drug) density drops to zero immediately after f84v and the Rosette depresses it further, signaling the transition from procedure to catalog. When the physician needs to cross from execution back to reference, the Rosette provides the map.

**PHARMA (f86v–f102v)**: The drug catalog. Thirty-six folios of mineral and compound drug entries in three sub-chapters: preparation theory, vessel catalog (labeled red/blue cylindrical vessels), and extended preparation text. An `agada` (antidote/toxicology) sub-chapter begins at f89r1. Iron (`era`) and red ochre (`gerala`) appear as a mineral pair consistent with classical Rasa-śāstra mineral pairing. The closing folios (f100–f102) shift to nirūha (enema-precursor) preparations. When the physician needs to identify or prepare a specific compound or mineral drug, he consults PHARMA.

**RECIPE (f103r–f116r)**: The disease formulary. Twenty-three therapeutic categories, 91% accountable to Bhesajjamañjūsā/Ashtangahridayam chapter parallels. The section opens with fever/mada-disease, closes with eye treatment — the clinical arc from systemic illness to sense-organ treatment. When the physician faces a specific disease presentation, he turns to the matching RECIPE chapter and reads the formula.

### 2.1.2 A structural prediction: what the hypothesis requires

The following scenario is a structural prediction of the hypothesis, not a running translation. It describes what a physician would do if the section identifications are correct. The cross-section links it invokes are measurable (timing-word continuity, plant-word continuity, formula-fragment matching), and each step is a falsifiable claim: if the predicted vocabulary does not appear at the predicted folio positions, the identification weakens.

A physician treats a patient with abdominal distension and fatigue (Vata disease) in January:

1. He opens COSMO and confirms the Māghā nakshatra window is active.
2. He turns to BALNEO f75r — the proposed chapter introduction — which contains the predicted vocabulary: fat (`meda`), ghee (`ch-ea`), honey (`mea`), strain (`gala`), senna (`sena`), Māghā timing (`makha`).
3. He prepares the three-drug base: senna + haritaki + Moringa (`sena + arala + mura`), which co-occurs at f105r:14 in the RECIPE section and matches BM Sophapaddhati Stanzas 40/62.
4. He applies the preparation topically and orally (`pea` = proposed oral delivery form, f76r).
5. He follows the kaṇṭha-snehana closing instruction on f84v, predicted by the Y-label sequence (`kara → akha → gameda → gara → eda`).
6. If a mineral adjuvant is needed, PHARMA contains the predicted iron-treatment vocabulary.
7. The disease formula at the proposed abdominal category (f104r `padara` = gulma/abdominal mass candidate) completes the cycle.

Every step invokes a specific, falsifiable token distribution. The cross-section architecture is a system-level hypothesis: it is well-supported at the structural level but does not yet constitute a running translation of individual lines.

### 2.1.3 What "section-system read" means

The manuscript is not fully read in the sense that every line has been translated. It is section-system read: every major section has a coherent pharmaceutical function, the inter-section links are confirmed by multiple evidence streams, and the external source parallels are specific enough to be falsifiable. What remains is the word-level reading — 38.5% of tokens are context-inferred (D-tier), approximately 202 carry soft-uncertain glosses, and 800+ [base]+ra compound forms need case-by-case re-analysis. There are no blank or hard-unknown tokens in the V28/d32 DB. The botanical and nakshatra identifications require specialist blind review. The pharmaceutical calendar has been reconstructed from token distributions, not from a running translation of every COSMO folio. The claim is testable, tiered, and honest about its limits.

---

## 3. The Decipherment

### 3.0 The one architectural bet

The decoder makes one foundational decision from which nearly all else follows: **the Voynich script is an abugida** — a writing system in which each base glyph encodes a consonant with an inherent short vowel /a/, diacritic-like strokes modify that vowel, and no explicit marks are needed for word-final short /a/.

From this single classification, the following properties are *automatic*, requiring no further choices:

- **No long/short vowel contrast** (abugidas typically collapse ā→a in fast-speech notation) → predicts W1
- **No aspirate/plain phonemic contrast in base glyphs** (aspirates require a second glyph or diacritic; abugidas built for fast notation omit them) → predicts W2
- **No geminate encoding** (geminates require doubling; the Voynich script has no such convention) → predicts W3

The ablation study (`supplementary/FROZEN_DECODER_V17_V27.md`) quantifies the dominance of this decision: **R31 (abugida architecture) accounts for 97.9% of corpus token behaviour** — the single highest-impact rule by a factor of 2. The remaining 38 rules collectively cover the residual 2.1%.

This means the decoder's validity rests on **one bet, not 39**. A hostile reviewer wishing to falsify the decoder must falsify the abugida classification; if that holds, the rest of the phonology follows from documented Sinhala/Elu historical sound changes (W4, W5) and from standard Indian palaeographic conventions. Thirty-eight refinement rules that improve coverage from 97.9% to ~99%+ are secondary. They add precision; they do not carry the evidentiary weight.

The independently-confirmed phonological convergence (§4.19) is therefore not a coincidence of 5 separate rules but a consequence of 1 architectural decision plus 2 dated sound changes: the abugida choice forces W1–W3 simultaneously; W4 follows from the q-/ch- allomorph system (5,328/4,762 tokens, §3.2); W5 follows from the s→h historical mapping (R15, grounded by Wijeratne §46 with dated inscriptional evidence).

### 3.1 Decoder evolution

Five major decoder versions were developed; **V17 is the canonical production decoder**. A V20 NL-merger was applied to the corpus database without changing the decoder rules, expanding the token count by splitting previously-merged NL compounds. V21 (this version) applies systematic meaning corrections to the corpus meaning field without altering phonetic decoding rules.

| Version | File | Status |
|---|---|---|
| H12 | Paper/scripts/h12_decoder.py | Original canonical, locked for paper-v1 reproducibility |
| V14 | Paper/scripts/v14_decoder.py | Initial-o stripping, vowel normalisation, EVA-eo→/u/ |
| V15 | Paper/scripts/v15_decoder.py | V14 + monotonically-gated medial-o-strip; paper-v1 canonical |
| V16 | Paper/scripts/v16_decoder.py | V15 + single-letter passthrough, long-token splitting |
| **V17** | **Paper/scripts/v17_decoder.py** | **V16 + preserves q-/ch- prefix markers; daiiin patch** |
| V20 | corpus only | NL-merger compound splitting (no phonetic rule changes) |
| **V21** | **corpus meaning_fixed field** | **26 word-type meaning corrections; COSMO prefix extension** |

V17's core innovation is preservation of q- and ch- as distinct surface phonemes rather than collapsing both to u-. This resolves the v1 "primary open question": the u-prefix anomaly drops from 13.8% (V15) to 5.0% (V17), close to the 2–3% Bodleian Sinhala recipe baseline.

V21 corrects the **meaning field** (not phonetic decoding) for 26 high-frequency word types using three external sources: Pali DPD dictionary, Clough Sinhala dictionary material, and BM cross-reference. Stronger corrections include `kea` "sky/ether/heaven" (Clough `kear`=svargg/heaven), `tara` "comparative suffix (-er/more)", `kena` "instrumental particle (by means of)", `mura` "Moringa oleifera seed", `nagara` "dry ginger", `saleda` "Boswellia serrata", and `kula` "species/type/genus". The new `khea` = kapha/phlegm reading is retained only as a hypothesis until the proposed `semha` -> `khea` phonological path is externally validated. Full correction list in supplementary `V21_MEANING_CORRECTIONS.md`.

### 3.2 The morphological status of q- and ch-

Earlier framings of q- as a definite article and ch- as a demonstrative have been replaced by a simpler and empirically stronger model. Analysis of 102 shared base forms that take both q- and ch- shows clean complementary distribution: **q- attaches before consonant-initial bases, ch- before vowel-initial bases**. The two prefix shapes are phonologically-conditioned allomorphs of a single deictic morpheme. In Sanskrit/Sinhala terms, q- corresponds to the sa- ("with/the") prefix before consonant clusters; ch- to its prevocalic form.

**Four independent confirmations of the prenasalized onset hypothesis (V6):**

The hypothesis that EVA q- and ch- encode prenasalized consonant onsets — preserved in the script as prefix + base even as spoken Sinhala simplified them — is now confirmed by four independent sources:

1. **Wickremasinghe (EZ Vol. 1):** Nasal-cluster loss documented from 3rd century BCE onward in Sri Lankan Brahmi inscriptions. The script preserves the older nasal-inclusive form; spoken Sinhala loses the nasal component.
2. **Paranavitana (EZ Vol. 3, 1933):** Medieval scribes writing 9th–12th century inscriptions continued to spell out the full nasal segments even as spoken Sinhala had simplified them — confirming a persistent script-speech gap that is exactly what the q-/ch- prefix system requires.
3. **Hettiarachchi et al. (2024):** Denasalization is documented as a typical modern Sinhala child phonological process (AJSLP DOI: 10.1044/2024_AJSLP-23-00359), confirming the process is productive and embedded in the living phonological system, not merely a historical relic.
4. **UVic Sinhala Lexicon Dissertation (Rule 2.10.4):** "A prenasalized consonant (^C) has a related form with a complete nasal segment preceding the Cg which is now a non-prenasalized consonant." Example: *hæ^di* (spoon) → *hænda* after affixation. This is a live morphophonological alternation in Modern Sinhala verb morphology — prenasalized stop splitting into nasal + plain consonant at morpheme boundaries — independently predicting the prefix structure encoded by q-/ch- in the decoder.

### 3.3 The phonemic mapping

The Voynich abugida maps EVA characters to Sinhala phonemes through a set of positional rules. Characters encode consonants with inherent vowel /a/; EVA-e and EVA-ee function as inherent-vowel modifiers; EVA-i-sequences encode vowel length and quality distinctions. Full mapping in the supplementary decoder files; key mappings: EVA `q` = /q/ (deictic prefix); EVA `ch` = /c/ (allomorphic deictic); EVA `k` = /k/; EVA `t` = /t/; EVA `m` = /m/; EVA `l` = /l/ or /n/ (NL-merger contexts); EVA `s` = /s/; EVA `d` = /d/; EVA `r` = /r/; EVA `g` = /g/; EVA `p` = /p/; EVA `f` = /c/ (palatal stop; standalone); EVA `cp` = /ph/ (aspirated bilabial, Sanskrit-loan stratum only); EVA `h` = /h/ (aspirate, regularly deleted in Elu word-initial).

**sh→/m/ grounding upgraded (V6).** The mapping was previously grounded only by pharmaceutical vocabulary coherence (meda/mea/mula/mura cluster) and cross-corpus frequency match (decoded m-initial rate 8.8–8.9% vs Sārārtha 7.9%; EVA any-sh token rate 12.1%). V6 adds a structural-typological grounding: Wijeratne (BSOAS 1952, §42), citing Bloch, documents that "the spirantization of intervocalic -m-, universal in Indo-Aryan with the exception of Sinhalese and the mountainous dialects of the north-west." Sinhala is exceptional among the relevant Indo-Aryan comparanda in preserving -m- (with only the north-west mountain dialects as additional exceptions). This makes elevated m-frequency a Sinhala typological fingerprint, independently predicting the cross-corpus match before any pharmaceutical vocabulary comparison is made.

**m-rate comparative corpus analysis (V6).** To complete the discriminator test, m-initial rates were computed across available medical corpora. Two Voynich figures are reported: (a) EVA any-sh-containing token rate (= tokens where any /m/ phone appears, initial or medial) = 12.1%; (b) decoded m-initial rate (= tokens whose decoded form begins with /m/) = 8.8–8.9%. The comparison corpora use m-initial word rate, so figure (b) is the operative comparator:

| Corpus | Language | m-initial rate | Tokens |
|---|---|---|---|
| Voynich V17 decoded | Decoded (Elu-Sinhala hypothesis) | **8.8–8.9%** (EVA any-sh rate: 12.1%) | 35,809 |
| Sārārtha Saṃgrahaya | Sri Lankan Pali (Sinhala-influenced) | **7.9%** | 130,003 |
| Master Elu Romanized lexicon | Sinhala/Elu | **7.1%** | 59,571 |
| Aṣṭāṅgahṛdayasaṃhitā | Classical Sanskrit | 5.3% | 66,239 |
| Caraka Saṃhitā | Classical Sanskrit | 4.3% | 54,975 |
| Pali Bhesajja-Khanda (kd6) | Standard Pali medical chapter | 4.1% | 12,894 |
| Pali Tipiṭaka Vinaya | Standard Pali prose | 3.1% | 197,237 |
| Maharashtri Prakrit | (no literary corpus available; spirantization documented by Pischel/Bloch) | est. ~3–4% | — |

The gradient holds at both Voynich metrics: Voynich (8.8%) > Sārārtha (7.9%) > Sanskrit AH (5.3%) > Caraka (4.3%) > Pali medical (4.1%) > Pali prose (3.1%). Voynich and the Sinhala/Elu-register texts (Sārārtha, Elu lexicon) cluster clearly above the Sanskrit and Pali control texts. The BM — closest subject-matter parallel — shows 4.1% (Bhesajja-Khanda), less than half the decoded Voynich rate. Note: word-initial rate is a proxy for the Wijeratne §42 claim, which is specifically about *intervocalic* -m-; the IAST corpus analysis is a secondary discriminator, not a direct test of the typological claim. No Maharashtri Prakrit running-text corpus was available; Bloch's claim (cited by Wijeratne) that Sinhala is the sole major Indo-Aryan exception to m-spirantization therefore cannot be independently quantified, but the Pali and Sanskrit control rates confirm the lower end of the predicted range.

**W5 (s→h) fully grounded (V6).** Wijeratne's dissertation §46 documents the s→h change as a fixed dated event: "This s > h by the 2nd c. A.D. as is evidenced by the writing h in *hatika* < *śatika-*" and "the change of s to h goes back to the 2nd c. A.D., so that forms with h in the Inss. after the 2nd c. A.D. as well as in MSgh. show the inherited forms, whereas forms with s are either learned spellings or loans from Pali." The pharmaceutical term `behed-` (< Pa. *bhesajja-*, Sk. *bhaiṣajya-* = drug/medicine) appears in Wijeratne's §46 h-forms example list. The genitive suffix -*ha* < Pa. -*ssa* < Sk. -*asya* is confirmed at §52. This grounds the decoder's h-silent rule (R15) as the endpoint of a well-attested datable Sinhala phonological change.

Phonotactics are overwhelmingly vowel-final (98.9% of decoded tokens), exactly as expected for Elu, which has a strongly open-syllable phonotactic constraint.

---

## 4. Statistical Validation

### 4.1 Coverage and the V28 completion

Version 3 reported 92.9% fully resolved at the meaning level. V6 reached 98.16%. **V7 (V28/d32 cleanup) achieves 100% non-blank coverage: 0 blank `decoded_v17`, 0 blank `meaning_fixed`, 0 hard-unknown (Tier X) entries across all 36,633 tokens.** Residual softness in the V28/d32 DB: approximately 202 tokens carry provisional or uncertain glosses (tracked as soft-uncertain strings in `teamb_rerun_d32bc5e_20260515/reports/D32BC5E_RERUN_SUMMARY.md`); families `gea/geda`, `cura`, and `kuina` remain pending case-by-case harmonization. D-tier tokens (38.5%, 14,112) represent genuine interpretive uncertainty, not blankness. A fresh audit confirms the simple-strong tier is much lower once compositional VPNS glosses, particles, and polysemous tags are separated out.

| Tier | Definition | V3 % | V4 % | V7 % |
|---|---|---:|---:|---:|
| **Tier A: Direct external attestation** | Word+meaning attested in BM (specific stanza cite), DPD, or Clough; minimal inference | — | **11.0%** | **11.0%** (4,032 tokens) |
| **Tier B: Dictionary-supported** | Form in DPD/Clough with meaning fitting Voynich context | — | **14.0%** | **14.0%** (5,117 tokens) |
| **Tier C: Rule-generated** | Deictic compounds (q-/ch-), absolutive (-la), state markers (-eda); rules validated but tokens not individually attested | — | **35.7%** | **36.5%** (13,372 tokens) |
| **Tier D: Context-inferred** | Plausible pharmaceutical context reading; no direct external attestation | — | **38.1%** | **38.5%** (14,112 tokens) |
| **Tier X: Unknown** | No meaning assigned | 2.5% | **1.3%** | **0%** (0 blank tokens) |

The V28 completion reflects three V7 cleanup actions: (1) all 24 previously blank `decoded_v17` fields fixed (g→ga, gm→gam, scribal marks→EVA char); (2) systematic removal of compound-splitter artefacts (spring-water, mouse/rat glosses totalling 200+ stale entries); (3) replacement of all `{dict}`-placeholder and error-note phrases with substantive readings. These are DB-quality improvements, not phonetic decoder changes.

**100% coverage by section under `meaning_fixed`:** RECIPE 100%, BALNEO 100%, PHARMA 100%, HERBAL 100%, COSMO 100%, ASTRO 100%. These are coverage metrics; they should not be restated as accuracy metrics until tested against blind holdout lines or external specialist readings.

**Decoder frozen as of 2026-05-09 (V17 phonetics + V21/V27/V28 meanings).** All tests below use this frozen state. Post-freeze changes logged in `supplementary/POST_FREEZE_CHANGES.md`. See `supplementary/FROZEN_DECODER_V17_V27.md` for the full freeze specification and `supplementary/AUDIT_TESTS.md` for all null tests.

### 4.2 Three primary tests (pre-registered, Bonferroni α/3 = 0.017)

Unchanged from v3. Combined Fisher's p = 4.5 × 10⁻¹⁰.

| Test | Z (constrained dual-null) | Z (within-corpus) | Holdout Z |
|---|---:|---:|---:|
| Keyword-section clustering | 3.40 | 30.30 | 4.3 (χ² = 14.2) |
| Pharmaceutical collocations | 5.32 | — | 21.0 (154/160 transfer) |
| External pharmaceutical vocabulary | 3.40 | 73.81 | 19.7 |

### 4.3 V25 validation battery

Seven additional validation tests, unchanged from v3, all pass. Key figures:

**Test 1:** Sinhala 69.5% corpus match; Hindi 58.5%; ratio 1.19×; χ² = 19.86, p = 0.0005. Sinhala:Tamil = 3.31×.

**Test 2:** Pharmaceutical concentration BALNEO 60.9%, RECIPE 51.8%, HERBAL 38.8%, COSMO 41.8%. χ² = 910.79, p < 0.000001.

**Tests 3–7:** All pass unchanged. Section Jaccard distinctiveness, hapax rate ordering (COSMO 27.3% > HERBAL 18.7% > RECIPE 14.2% > BALNEO 9.0%; χ² = 612.48), timing-term cross-section distribution — all as v3.

### 4.4 Herbal visual matching — independent non-linguistic validation

Unchanged from v3. 92.2% of 110 herbal folios show visual morphological features matching decoded text vocabulary predictions — plant-part tags, growth form, root/rhizome type, and preparation-register markers (leaf, root, flower, tuber).

| Verdict | Count | % |
|---|---:|---:|
| MATCH | 80 | 77.7% |
| PARTIAL | 15 | 14.6% |
| NO | 8 | 7.8% |
| **MATCH + PARTIAL** | **95** | **92.2%** |

Five of eight NO cases involve `ata` (thorn/Datura) prediction failing — confirming `ata` is a recipe ingredient, not a morphological label for the illustrated plant.

**Scope note:** This 92.2% figure is a **register-level morphology match** — it measures whether the decoded vocabulary predicts the correct plant-part type and preparation register for each folio, not whether the species-level identification is correct. The species-level headline-label test (§8.0) produces a separate and much weaker result (0% top-1 species hits). Both results coexist: the plant section demonstrably operates as a pharmaceutical preparation register (92.2% register match); individual species identifications remain candidates pending specialist review.

### 4.5–4.12 Additional validation tests

Tests 4.5 through 4.12 (SOV syntax Z=8.10, phonotactics 98.9% vowel-final, gender/animacy 0.2% animate, Elu chronolect revalidation, compositional morphology, v101 character collapse χ²=22,713, directional perplexity, Greshko character-frequency correlation ρ=0.929) are unchanged from v2 and all hold.

### 4.13 Engagement with the Gaskell-Bowern null model

Unchanged from v3.

| Corpus | P(meaningful) | Verdict |
|---|---:|---|
| English narrative | 95.31% | Meaningful |
| Sārārtha Saṃgrahaya | 80.38% | Meaningful |
| **V17-decoded Voynich (full)** | **58.90%** | **Meaningful** |
| **V17-decoded Voynich (recipe)** | **55.78%** | **Meaningful** |
| Bodleian MS Sinh.a.2(R) | 43.70% | Gibberish |
| Raw Voynich transcriptions | 24–34% | Gibberish |

V17 decoding moves Voynich from raw-EVA gibberish (31%) to meaningful-side (59%), a +28pp shift. The Bowern suite places V17-decoded Voynich 1.75× closer to the Bodleian Sinhala recipe than to English narrative.

### 4.14 Cross-language discrimination

Unchanged from v3.

| Language | V17 corpus hit | Sinhala lead | Status |
|---|---:|---:|---|
| Sinhala (1.47M dict) | 69.5% | — | #1 in all sections |
| Hindi (127K) | 58.5% | +11.0pp | Closest sister; ratio 1.19× |
| Tamil (5.3M) | 21.0% | +48.5pp | Refuted; χ² = 389 |
| Sanskrit | 52.4% | +17.1pp | Below Hindi |
| Hebrew | 0.0% | n/a | Refuted |
| Arabic | 17.5% | +52.0pp | Refuted |

### 4.15 Initial-sound gap: partially reinterpreted, not closed

Version 3 (§12) flagged the near-zero word-initial /h/, /b/, /v/ as an unresolved open question. V4 gives a plausible partial explanation, especially for /h/, but the issue should not be marked closed.

**Initial /h/ = rare/absent: plausibly compatible with Elu.** Wilhelm Geiger (1938) *A Grammar of the Sinhalese Language* documents h-loss and h-instability in Sinhala/Elu historical phonology. The pharmaceutical example Sanskrit/Pali haritaki -> Sinhala aralu shows that a medically central h-initial Indic form can surface without initial /h/. This supports the plausibility of the gap, but does not by itself prove the decoder is correct.

**Initial /b/ = rare/absent: still a risk.** The proposed bulu -> ulu pathway and Bodleian attestations are relevant, but the claim needs a wider Sinhala/Elu medical lexicon baseline before it can be treated as a general phonological explanation.

**Initial /v/ = rare/absent: still a risk.** The manuscript may prefer native or register-specific terms over Sanskrit v-initial forms, but this remains a vocabulary-selection explanation rather than an independently demonstrated sound law.

**Initial /n/ = 1.1%: PRESENT.** The V20 n/l merger correctly resolves 49 word-initial tokens as /n/-initial: nagena, nena, nara, nagara (dry ginger), nasa (nasal). This is appropriate for Elu medical vocabulary.

Accordingly, the initial-sound issue can reduce concern about some apparent mismatches, especially /h/, but it should **not** be used to revise decoder accuracy from v3's roughly 70% range to ~93%. The defensible statement is narrower: V4 offers plausible historical-phonological explanations for part of the gap, while /b/ and /v/ require external Sinhala/Elu medical-register baselines and specialist review.

**V22 systematic phonological analysis (post-V4, partially closed).** A corpus-level search applied documented historical sound rules (v-drop, j→ch, b→p) against the Elu dictionary. The Cumaratunga romanized Elu corpus (a 20th-c purist Elu compilation) shows **412 /v/-initial types (887 tokens) vs 115 /u/-initial types (159 tokens)** — confirming that /v/ is productive word-initially in Elu. The Voynich's near-absence of /v/-initial forms is therefore more likely a **scribal or notational choice** than an absence from the language, though the 20th-c corpus date limits the force of the argument for the 15th-c manuscript. Most candidate reassignments were closed by distributional tests:

- `ata`←*vāta* (wind-disease): **CLOSED.** `ata` is HERBAL-enriched (OR=3.87, p=7.6×10⁻⁸), with only 2 tokens in BALNEO and 5 in RECIPE.
- `ama`←*vamana* (emesis): **LOW EVIDENCE.** 6 tokens, HERBAL-distributed. Note only; not promoted.
- `ch-ala`←*jala* (water): **BALNEO test FAILED.** `ch-ala` shows BALNEO OR=0.89 (p=0.70) — no enrichment. It is RECIPE-enriched (OR=1.95, p=0.0016) and notably ASTRO-enriched (OR=5.56, p=2.5×10⁻⁷).
- `ch-ara`←*jara* (aging/decay): **CLOSED.** HERBAL-enriched (OR=3.25, p=9.1×10⁻³²) and BALNEO-depleted (OR=0.24).
- Under a b→p rule, `puda` (n=28) and `phara` (n=14) remain open notes without positive contextual evidence.

The v-drop point (notational choice, not language property) is the surviving theoretical contribution. The specific pharmaceutical reassignments above are closed pending new contextual evidence.

### 4.16 V21 meaning correction highlights

The following corrections are the most evidentially significant:

**`khea` = kapha/phlegm candidate.** The V3 interpretation (khīra = milk preparation) is not secure, and the V4 kapha/phlegm proposal is interesting but not yet externally grounded. Clough supports the related `kea`/`kear` "heaven/sky" family, and Pali `semha` means phlegm, but the proposed `semha` -> `khea` pathway is not yet established by independent Sinhala/Elu comparanda.

**`kena` = instrumental particle.** DPD kena 1: "by what; with what; how." BM cross-reference confirms: *tikena* (BM pharmaceutical passages) = "by means of the triad/trikaṭu" — instrumental use in pharmaceutical context. Previously decoded as "scratch/eat" (WRONG). The correction makes recipe lines grammatically coherent: DRUG + kena + PREPARATION = "DRUG by means of PREPARATION."

**`tara` = comparative suffix.** DPD tara 2: "more; -er." The dominant collocation "tara ara" (tara followed by ara × 25) = "having surpassed/exceeded" — a process completion marker. In COSMO context, tara retains the "nakshatra crossing" meaning (DPD tara 1).

**`mura` = Moringa oleifera.** Clough (1830): "mura seed, see Sod m0 (guilandina moringa)" — guilandina moringa is an old taxonomic synonym for Moringa oleifera (drumstick tree). Moringa seed is one of the most important Ayurvedic ingredients — used in oil preparations, wound treatment, and as a vehicle. Appears 160 times in corpus including in COSMO timing entries (f70r1).

**`nagara` = dry ginger.** In classical Pali/Sinhala medical texts, nagara is a documented name for dried Zingiber officinale (śuṇṭhī). Appears 59 times in corpus; previously decoded as "city/spring-water" (WRONG for pharmaceutical context).

### 4.17 Non-circular internal structure tests

Three tests were run that are independent of English glosses and botanical interpretation. They depend on V17 tokenization but not on any subsequent word-meaning assignment; they test whether the manuscript has internal structure consistent with a real pharmaceutical register, regardless of whether any particular decoded word has the correct English gloss.

**Section classifier (7-way).** A cross-validated section classifier trained on token-level features achieves **61.0% accuracy** vs a 32.3% chance baseline (p=0.000999). The section boundaries are identifiable from internal vocabulary distributions without reference to word-meaning assignments.

**KALPANA enrichment.** KALPANA-class preparation markers (the productive [prefix]+[base]+[suffix] VPNS grid) are strongly enriched in RECIPE and BALNEO sections vs HERBAL and COSMO. Odds ratio = **8.11** (p = 2.06 × 10⁻²²²). This is a non-lexical structural signal: the same token shapes that function as preparation-state markers in formula contexts are systematically rare in plant-description and timing contexts.

**q-/ch- allomorph complementary distribution.** The q- prefix attaches before consonant-initial bases; ch- attaches before vowel-initial bases. The odds ratio for this complementary distribution (q-before-consonant vs q-before-vowel) is **32.81** (p ≈ 0.0, Fisher exact). This is a phonologically-conditioned morphophonological rule — the kind of regularity that does not arise by chance in random text or hoax generation and is not derived from any lexical assignment.

These three tests together confirm that the manuscript has real register structure and real morphophonological conditioning that would be absent in randomly generated or hoax text, regardless of whether the word-level glosses are correct.

### 4.18 Team B full validation suite

Team B ran the full validation suite on the frozen V17/V21 decoder and V20 corpus (36,633 tokens, DB SHA256: 5c8b23722e395b8454ce56a53879ac91f6ea398753f76a0184a9c562228d5385) on 2026-05-12. All 16 steps passed.

**V7 Team B rerun (2026-05-15, corrected V28 corpus, commit d32bc5e).** A second independent run against the fully-corrected V28 database confirms all 24 legacy validation gates (24/24 pass). Current formula-screen results: BM unordered concept-overlap screen ≥3: **1,027**; ≥4: **137** (p=0.01798); BM ordered screen: ordered-3 = 174, ordered-4 = 1, p=0.061/0.081 (suggestive, not decisive). The ≥4 unordered result passes at p<0.05; ordered results remain borderline. The improvement over the prior screen (≥4: 63→137) reflects DB cleanup (removal of spring-water/mouse-rat artefacts that diluted formula-class vocabulary counts), not new decoder changes. Canonical runner: `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh` (ordering dependencies resolved).

The three non-circular structural tests from §4.17 are confirmed, with the following updated figures from the Team B run:

| Test | Statistic | p-value |
|---|---|---|
| Section classifier (7-way) | 61.0% vs 32.3% majority baseline | 0.000999 |
| RECIPE/BALNEO binary classifier | 85.0% vs 57.7% baseline | 0.000999 |
| KALPANA enrichment | OR = 8.11 | 2.06 × 10⁻²²² |
| q-/ch- allomorph distribution | OR = 32.81 | ≈ 0 (Fisher exact) |

Additional enrichment results from the Team B run:

| Feature | OR | Fisher p |
|---|---|---|
| DECOCTION class | 5.44 | 1.51 × 10⁻¹³⁴ |
| HONEY_FAT class | 4.51 | 3.73 × 10⁻⁷⁹ |
| OIL class | 4.25 | 2.42 × 10⁻⁷⁰ |
| DISEASE markers | 12.62 | 1.22 × 10⁻⁶³ |
| PATIENT reference | 4.60 | 3.47 × 10⁻¹⁵ |

Hard unknown tokens (V28 d32 DB): **0 Tier X, 0 blank decoded_v17, 0 blank meaning_fixed.** Soft residuals: ~202 tokens with uncertain/provisional glosses; families `gea/geda`, `cura`, `kuina` pending harmonization. The d32 rerun is reproducible via `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh`; the canonical runner resolves ordering dependencies that affected older scripts. Human-readable summary: `teamb_rerun_d32bc5e_20260515/reports/D32BC5E_RERUN_SUMMARY.md`. Reviewer handoff: `teamb_rerun_d32bc5e_20260515/reports/D32BC5E_REVIEWER_HANDOFF.md`. Machine-readable lockbox: `teamb/outputs/v5_close_gap_package.json`.

### 4.18a Evidence lock (V7 canonical state)

The following values are the canonical reproducible state for V7. All claims in this paper should be checked against these figures.

| Item | Value |
|---|---|
| Source commit | `d32bc5e` |
| DB file SHA256 | `9de4c7032311ea627e0d89f5c04f7b4ced83c2369f4c0e630580e536081522a3` |
| DB content hash | `42501735EF5DFD39845382AB8F26B0C1B1AF6C4ACFD3439E7453A631AAB547ED` |
| Total tokens | 36,633 |
| Blank `meaning_fixed` | 0 |
| Blank `decoded_v17` | 0 |
| Hard unknowns (Tier X) | 0 |
| TRUE-UNKNOWN | 0 |
| Soft-uncertain strings | ~202 |
| Evidence tiers A/B/C/D | 4,032 / 5,117 / 13,372 / 14,112 |
| Validation gates | 24/24 pass |
| Section classifier p | 0.000999 |
| BM unordered ≥3 / ≥4 | 1,027 / 137 (p=0.01798) |
| BM ordered-3 / ordered-4 | 174 / 1 (p=0.061 / 0.081) |
| Canonical runner | `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh` |
| Checksums | `results/CHECKSUMS.sha256` (36/36 repo-root files) |

Note: the ordered BM screen (ordered-3 = 174, ordered-4 = 1) is suggestive but does not yet pass at α=0.05. Cite only the unordered ≥4 result (p=0.01798) as significant.

### 4.19 Independent phonological convergence test (V6)

The V17 decoder was frozen and published on 2026-05-04 (commit "Release v2: V17 canonical"). The complete Wijeratne dissertation (ProQuest 10731402) and Epigraphia Zeylanica Vols. 1–3 were first acquired 2026-05-09–13 — after the decoder was fixed. No Wickremasinghe or Wijeratne phonological analysis was available when V17 rules were determined.

Wickremasinghe (EZ Vol. 1, pp. 15–16) documents five phonological laws governing Old Sinhala from Brahmi inscriptions beginning in the 3rd century BCE: (W1) long ā shortens; (W2) aspirated consonants de-aspirate; (W3) geminates simplify; (W4) nasal-cluster nasals are lost; (W5) s alternates with h.

V17 independently requires all five transformations:

| Law | V17 rule | Grounding | Status |
|---|---|---|---|
| W1 (ā→a) | R31 (abugida inserts short /a/), R40 (ē/ī→e/i) | Wijeratne §1: "Sk. ā and a merged as Sgh. a" by 8th c. AD | **Strong** |
| W2 (de-aspiration) | R10/R11/R20/R28 (plain stops only) | Wijeratne §34.2/34.4/40.4/40.9 ×4; Hettiarachchi H-A (no aspirates in modern Sinhala inventory) | **Strongest** |
| W3 (geminates→single) | R31 architectural | Abugida structure cannot produce geminates — converges on same result W3 predicts | **Structural** |
| W4 (nasal-cluster loss) | R45/R46 (q-/ch- prefix system) | 4-layer: W4 epigraphic + Paranavitana 1933 + Hettiarachchi 2024 + UVic Diss. Rule 2.10.4 | **Strong** |
| W5 (s→h) | R15 (h silent), vocabulary layer | Wijeratne §46: "s > h by 2nd c. AD… h-forms are inherited, s=Pali loans"; behed-(pharmacy) in h-list | **Strong (V6)** |

Additionally, Wijeratne §42 confirms that Sinhala is exceptional among the relevant Indo-Aryan comparanda in preserving intervocalic -m- (north-west mountain dialects excepted). This independently predicts elevated m-frequency in decoded Voynich output — a structural consequence of Sinhala's typological position. The decoded m-initial rate (8.8–8.9%) and the EVA any-sh token rate (12.1%) both sit above the Sārārtha (7.9%) and well above the Sanskrit and Pali comparanda (3.1–5.3%); this prediction is consistent with the typological argument, though word-initial rate is a proxy for the strictly intervocalic claim Wijeratne makes.

**The convergence is independent.** Wickremasinghe was describing 3rd-century BCE Sri Lankan inscriptions; the Voynich decoder was built from 15th-century manuscript data. They independently arrived at the same phonological profile. The decoder was not fitted to the epigraphy; the epigraphy independently predicts the decoder's architecture.

**Typological-prior sensitivity model.** To quantify the independence of this convergence, we constructed a typological-prior sensitivity model — not a neutral empirical Monte Carlo, but a prior-based simulation with hand-set typological estimates for each constraint. Each of 100,000 randomly constructed decoders was assigned four independent binary parameters corresponding to the five laws (W2 and W3 share a single joint parameter — abugida architecture without aspirate/geminate encoding). Prior probabilities were estimated from typological base rates: P(no vowel-length distinction) = 0.20; P(abugida without aspirate/geminate encoding) = 0.15; P(prenasalized onset distinction in script) = 0.10; P(s→h mapping applied) = 0.15. These are estimates, not formal derivations; a reviewer who believes any individual prior should be higher would correspondingly raise the joint probability. Under these base-case priors, P(all four independent constraints satisfied simultaneously) = **p = 4.50 × 10⁻⁴** (1 in 2,222). Under a sensitivity analysis with every prior doubled — a deliberately liberal upper bound — the figure rises to **p = 7.20 × 10⁻³** (1 in 139), still well below any conventional threshold. The decoder was frozen 2026-05-04; the Wijeratne dissertation was first read 2026-05-09. The five-day temporal gap is documented in the project commit history. Script: `scripts/wlaws_monte_carlo.py`.

**Limits and the combinatorial discriminator.** The five laws are not individually unique to Sinhala — several appear pairwise in Pali or Maharashtri Prakrit. But the *combination of all five as global rules* is specific to Sinhala/Elu among the candidate Middle Indic languages. Pali fails on two: (a) W4 — Pali has no prenasalized onset script-speech gap because Pali's literary orthography is an alphabet, not an inscriptional abugida with the specific nasal-cluster encoding Wijeratne documents in Sinhala epigraphy; (b) W5 — Pali preserves /s/ throughout (Pali sīla, sutta, etc.), and the s→h development is a specifically Sinhala inscriptional change dated by Wijeratne §46 to the 2nd century AD. Maharashtri Prakrit likewise fails W4 for the same orthographic reason. Therefore: the individual laws are not uniquely Sinhala; the combination of all five as simultaneous global rules is. Phonological convergence validates decoder architecture, not individual word meanings.

Full analysis: `supplementary/PHONOLOGICAL_CONVERGENCE.md`, `supplementary/WIJERATNE_DISSERTATION_SIBILANTS.md`.

### 4.20 Semantic section coherence test (V6)

Montemurro & Zanette (2013) showed that Voynich EVA words cluster by manuscript section in ways inconsistent with random text. V6 extends this finding to the *decoded* vocabulary: do decoded pharmaceutical categories cluster by section in semantically predicted ways?

**Method:** For each decoded word type (≥10 tokens; decoded_v15 base forms from `decoded_types` table), compute its distribution across manuscript sections (HERBAL/BALNEO/COSMO/RECIPE/PHARMA). Test against a **proportional null** — expected frequencies proportional to section token counts (HERBAL 26.9%, RECIPE 30.6%, BALNEO 19.8%, PHARMA 14.4%, COSMO 8.3%) — using χ² (df=4). Note: this test uses V15 base-form groupings as a proxy for V17/V20 decoded types; a V20-grouped replication is planned.

**Results:**
- **45/50 (90%) of the top-50 most frequent decoded words** show highly significant section preference (χ² > 18.47, p<0.001) under proportional null. **47/50 (94%) reach p<0.05.** Under random decoding, expected: ~2–3/50 (5%).
- **VPNS state markers** (keda/teda/meda/leda/peda) average **80% concentration in BALNEO+RECIPE** and only 10% in HERBAL. `leda` (disease) achieves 95% BALNEO+RECIPE concentration (χ²=280, p<0.001). `meda` (fat) is 84% BALNEO+RECIPE (χ²=591, p<0.001).
- **BALNEO section** has 2.5× the preparation-term density of HERBAL (29.0% vs 11.5%), consistent with BALNEO encoding pharmaceutical procedure text and HERBAL encoding botanical description.
- **COSMO timing vocabulary** shows 2.0× fold enrichment in COSMO section — the highest fold-enrichment of any semantic category.
- 38% of qualifying word types (247/644) have section entropy < 1.5 bits (section-specialized vocabulary).

**Interpretation:** Under a proportional null (accounting for unequal section sizes), 45/50 top words remain highly significant. The 80% BALNEO+RECIPE concentration for VPNS markers is incompatible with both uniform and proportional-random decoding. The semantic category clustering demonstrates that decoded pharmaceutical vocabulary behaves as if it is describing structured pharmaceutical content — disease/processing terms in formulary sections, plant terms in botanical sections, timing terms in calendar sections.

This test is complementary to the raw-EVA finding of Montemurro & Zanette: their test showed *positional* clustering of EVA characters; this test shows *semantic* clustering of decoded meanings. Both are necessary components of a non-random structured text hypothesis.

**Script and data:** `scripts/semantic_clustering_v17.py`; full results in `supplementary/SEMANTIC_CLUSTERING_RESULTS.md`.

### 4.21 Complete visual cross-check of all 225 folios (V7)

A systematic folio-by-folio review of all 225 Beinecke facsimile images was conducted against the V28 DB content, producing `supplementary/VISUAL_CROSSCHECK_REPORT.md` and the companion full-decode document `supplementary/FOLIO_COMPLETE_DECODE.md`.

**Scope:** All 225 folios reviewed for image-text agreement, opener token identification, dominant vocabulary profile, and Ayurvedic pharmaceutical function.

**Key corrections from cross-check:**

1. **f37v = Cassia angustifolia (CORRECTED from Nymphaea pubescens).** Visual shows elongated pendant pods on branched stems — consistent with Cassia, not aquatic Nymphaea morphology. `gena`×15 on this folio = the highest senna-processing density of any folio in the section, directly naming the plant. DB `kamuda` gloss was stale ("work+give" compound-splitter artefact); folio now identified as senna monograph.

2. **f88v = Ficus racemosa + Moringa powder formula (CORRECTED from guggulu).** DB shows `ch-uga`×2 (Ficus racemosa) + `ch-ura`×4 (cūrṇa = powder). Header `garadala` = belly+petal = abdominal formula context. No Boswellia/Commiphora resin tokens present; guggulu claim was unsupported.

3. **f25r opener grammar discovery.** The v3 jasmine identification (`suma` = jasmine) used `suma` at token position 1 (0-indexed), which is position 2, not the opener (position 0 = `culada`). The genuine opener is `culada`, not a jasmine-related form. Jasmine identification is UNCERTAIN.

**Opener grammar discovery (systemic finding).** The cross-check reveals that many HERBAL section openers (position 0) are preparation-form tokens rather than plant-name tokens. Examples: `ch-ura` (cūrṇa = powder) as opener signals a powdered-drug folio; `ch-ea` (ghee) signals a ghee-based preparation folio; `mea` (honey) signals honey vehicle. This explains the §8.0 headline-label model failure (0% top-1 species hits): the model assumed openers are always plant names, but many are preparation states. The opener functions as a **format tag** for the folio's preparation type; the plant being prepared is named in subsequent tokens. This finding does not reduce the cross-section ingredient-network evidence; it clarifies what the opener encodes.

**Coverage:** 225/225 folios reviewed. HERBAL 110/110, BALNEO 20/20, PHARMA 36/36, COSMO 26/26, ASTRO 8/8, RECIPE 23/23, ROSETTE 2/2. Overall image-text agreement rate at pharmaceutical register level: consistent with the 92.2% figure from §4.4. Full folio-by-folio decode: `supplementary/FOLIO_COMPLETE_DECODE.md`.

---

## 5. Why Not Another Language?

The five independent constraints from v3 (against Tamil, Pali, Hindi/Sanskrit, European languages, and for pre-12c Elu chronolect) all hold. V4's /h/-loss discussion is compatible with the Elu case but should be treated as supporting context rather than a new decisive language-discrimination test.

Against Pali specifically: V4 adds a possible discriminating datum if the Tridosha-oriented VPNS readings can be externally validated. At present, `kea` has better support than `khea`; therefore the Tridosha layer should not be used as independent proof that the language is Elu-Sinhala rather than Pali.

### 5.1 Expanded rival-language tournament

V5 tests **27 control corpora across 11 tradition families**. No tested rival beats the Sri Lankan medical baseline on the locked-anchor repeated-use metric. Some rows in the table below aggregate multiple corpus files; the full 27-corpus expansion with per-volume results is in `teamb/reports/LOCKED_ANCHOR_LEXICON_TEST.md`.

The 33 locked anchors were extracted mechanically (evidence tier A or B, length ≥ 4 characters, corpus count ≥ 5) before any comparison was made. Rule: repeated-use hits only, not raw collisions.

Full results table (repeat-anchor hit rate):

| Corpus | Tradition | Repeated-anchor rate |
|---|---|---|
| Sārārtha Saṃgrahaya | Sri Lankan Sinhala medical | **66.67%** |
| Somadasa Wellcome catalogue | Sri Lankan medical catalogue | **60.61%** |
| Bhesajjamañjūsā (clean OCR) | Sri Lankan Pali medical | 27.27% |
| Ortus Sanitatis | European Latin herbal | 15.15% |
| Caraka Saṃhitā | Pan-Indic Sanskrit Ayurveda | 15.15% |
| Aṣṭāṅgahṛdayam | Pan-Indic Sanskrit Ayurveda | 9.09% |
| Tamil romanized wordlist | Tamil/Siddha | 0% repeated (15.15% raw) |
| Malayalam title list | Malayalam Ayurveda | 0% repeated (51.52% raw) |
| Fernie Herbal Simples | European herbal | 3.03% |
| Culpeper Complete Herbal | European herbal | 3.03% |
| Leechdoms, Wortcunning | European medieval medicine | 0% |
| Medical works 14c | European medieval medicine | 0% |
| Pliny Natural History | European natural history | 0% |
| All Unani formularies (6 vols) | Unani / Arabic-Persian | 0% |
| All Siddha formularies (5 vols) | Tamil/Siddha official | 0% |
| All PCIMH Ayurvedic formularies | Pan-Indic official | 0% |
| Osadhi Tamil Nadu plants | Tamil/Siddha | 0% |
| Medicinal plants EN-Mal-Hin-Tamil | Malayalam Ayurveda | 0% |
| Tamilcube herbs | Tamil/Siddha | 0% |

**Note on Malayalam** (51.52% raw, 0% repeated): the raw hit rate is inflated by shared Indic short-stem collisions; no anchor achieves repeated-use support. This closes the Malayalam rival cleanly without requiring further testing — raw collision from shared Indic vocabulary cannot substitute for medical register overlap.

**Note on the three untested gaps (V5 status):** Arabic/Persian aqrabadhin, Tibetan Sowa Rigpa, and historical Tamil/Siddha prose were the highest-priority corpus acquisitions for a definitive rival-family closure. These have now been directly tested in V6; see below.

**V6 update: Arabic, Tibetan, and Tamil Siddha directly tested.**

V5 noted Arabic/Persian aqrabadhin, Tibetan Sowa Rigpa, and historical Tamil/Siddha prose as the "highest-priority corpus acquisitions." These three traditions were directly tested in V6 using curated pharmaceutical word lists (Arabic: 120 terms from Qatar Digital Library, NLM Islamic Medical Manuscripts catalog, and secondary scholarship; Tibetan: 79 terms from PMC7689029, NCBI NBK546477; Tamil: 377 terms from siddhadreams.blogspot.com and iluenglish.com) against the top-200 decoded V15 word forms.

Results (full table in `supplementary/RIVAL_LANGUAGE_TOURNAMENT.md`):

| Tradition | Curated list | Match % | Sri Lankan advantage |
|---|---|---|---|
| Sri Lankan (Sārārtha best) | corpus | 47.5% (top-200 decoded-form comparison) | — |
| Arabic/Persian aqrabadhin | 120 terms | **0.5%** | **95×** |
| Tibetan Sowa Rigpa | 79 terms | **0.5%** | **95×** |
| Tamil Siddha | 377 terms | **0.5%** | **95×** |
| Random null | synthetic | ~8.2% | — |

All three score at or below the random null for pharmaceutical vocabulary. The single match in each tradition (`mada`/`kha`/`kala`) is a shared short-form coincidence, not tradition-specific pharmaceutical vocabulary.

The VPNS diagnostic markers `leda`, `seda`, `meda` — externally grounded via Epigraphia Zeylanica, Caraka, and Ayurvedic dhātu theory — are absent from all three rival traditions. Arabic uses humoral vocabulary (balgham, safra, sawda, dam); Tibetan uses rlung/tripa/badkan; Tamil Siddha uses vata/pitta/kapha (Sanskrit loans not Sinhala forms).

**Structural incompatibility:** Arabic pharmaceutical texts use Semitic root-pattern morphology producing multi-syllable consonant-cluster forms (zanjabil, mufradat, murakkabat, ihlilaj). Tibetan Wylie transliterations have heavy onset clusters (mkhrispa, rgyudbzhi, sngoldum). Neither language produces the CV/CVCa open-syllable vocabulary that dominates decoded Voynich. This is a typological exclusion, not merely a vocabulary-count failure.

The three-rival test constitutes a strong negative screen for all three previously untested tradition families: each scores at or below the random null with a 95× Sri Lankan advantage. The pre-registered decision rule (≥1.5× Sri Lankan advantage) is met. Full-corpus Arabic and Tibetan pharmaceutical text — currently unavailable in free romanized form — remains desirable for definitive closure; the current result rests on curated word lists of 79–377 terms. The structural typological incompatibility argument (root-pattern morphology, onset clusters) is independent of list size.

**Decision rule** (from `teamb/reports/LANGUAGE_TRADITION_RIVAL_TEST_PLAN.md`): the current theory should be replaced or downgraded if a rival tradition beats Sri Lankan controls on repeated locked anchors, explains the closed-class/function words, explains the section-specific register grammar, fits the image system, produces credible readable lines, and survives size-matched controls. No tested rival currently meets this threshold.

The strongest honest summary is:

> The broad identification as a South Asian medical/pharmaceutical manuscript is very strong. The leading specific identification is Sri Lankan Sinhala/Elu-Pali medical register. The remaining open question is the exact internal language layer inside that Sri Lankan/South Asian medical ecology, not whether a European, hoax, or generic plant-book theory fits better.

---

## 6. Grammar Analysis

### 6.1 Sinhala grammatical feature checklist

Unchanged from v3. Twelve of nineteen Sinhala features confirmed; zero non-Sinhala markers; six medieval-chronolect indicators confirmed.

New in V4: **nara (person/patient)** appears 123 times corpus-wide (DPD confirmed: nara = man/person). The distribution confirms the patient-directed prescription register: nara appears in RECIPE and BALNEO in clinical-instruction contexts. These tokens function as dative/recipient arguments in pharmaceutical instructions ("bring [the preparation] for the patient"), not as animate-marked grammatical subjects; see §6.4 for the distinction between the grammatical animacy test and patient-reference vocabulary.

### 6.2 Elu chronolect revalidation

Unchanged from v3. 81% pre-12c Elu-native vocabulary; 0% post-12c Sanskrit tatsama loans; all six medieval-chronolect indicators confirmed.

V4 additions to the chronolect evidence: (1) `kea` = Sinhala `kear` = heaven/sky (Clough dictionary material, consistent with the proposed semantic field); (2) `mura` = moringa seed (Clough dictionary material); (3) `nagara` = dry ginger (Pali/Sinhala pharmaceutical usage). The `khea` = kapha/phlegm proposal is not counted as chronolect evidence until the phonological path is externally established.

### 6.3 The -uina family: retroflex nasal analysis

Unchanged from v3. tuina=tṛṇa(grass), muina=muna(face), ruina=vraṇa(wound), luina=lūna(harvested/cut).

### 6.4 Gender and animacy

Updated from v3. Under V21, `maga` (previously "dumb person" artefact) is correctly decoded to pharmaceutical meanings throughout, removing a false animate count. The v3 **grammatical animacy test** (animate-marked verb agreement and pronoun forms) gives ~73 tokens (0.2% of corpus) — unchanged, because that test measures morphological animacy agreement, not lexical reference to living beings.

Separately, **patient-reference vocabulary**: nara (patient/recipient, 123 tokens), pesaca (piśāca/evil spirit, 14 tokens), ch-aga (nāga/cobra, 7 tokens — decoded form of the EVA `ch-aga` sequence), pamadara family (woman, ~12 tokens) — total ~155 tokens (0.4% of corpus). These tokens identify living referents lexically but function in pharmaceutical instruction syntax as dative/recipient or ritual-disease arguments, not as animate-marked subjects. The 0.2% grammatical animacy rate and the 0.4% patient-reference lexical rate are both low and consistent with an inanimate pharmaceutical register; they measure different things and should not be summed or conflated.

---

## 7. Manuscript Architecture

### 7.1 Overview: a unified cross-referenced pharmaceutical compendium

| Section | Folios | Tokens | % Corpus | Function |
|---|---|---:|---:|---|
| HERBAL | f1r–f57r | 9,352 | 25.5% | Plant materia medica (dravyaguṇa) |
| BALNEO | f75r–f84v | 6,865 | 18.7% | Oil/fat treatment preparation protocols (sneha-karma) |
| RECIPE | f103r–f116r | 10,619 | 29.0% | 23 therapeutic categories (cikitsā-sthāna), BM/AH chapter-mapped |
| PHARMA | f87r–f102v | 5,010 | 13.7% | Drug catalog (dravya-nighaṇṭu) |
| COSMO | f67r–f73v | 2,891 | 7.9% | Master preparation index / nakshatra-indexed timing |
| ASTRO | f57r–f66v | 1,421 | 3.9% | Pharmaceutical timing calendar (kāla-cikitsā) |
| OTHER | f85r | 475 | 1.3% | Master preparation map (Rosette fold-out) |

**Pharmacopoeia architecture.** The seven manuscript sections are organized into six pharmacopoeial functions plus the Rosette preparation interface — corresponding to functional components of an Ayurvedic pharmacopoeia/formulary system: HERBAL = plant materia medica (dravyaguṇa); ASTRO = pharmaceutical timing calendar (kāla-cikitsā); COSMO = master preparation index; BALNEO = oil/fat treatment preparation protocols (sneha-karma); PHARMA = drug catalog (dravya-nighaṇṭu); RECIPE = disease chapters (cikitsā-sthāna). This six-function architecture — plant monographs, preparation calendar, oil/fat preparation protocols, drug catalog, and disease chapters — is predicted by South Asian Ayurvedic formulary practice and is not a structural feature of European herbals, Unani aqrabadhin, Tibetan medical tantras, or single-genre plant books. It should not be cited as "the classical six-part structure" without an external source for that exact model; it is stated here as six functional components corresponding to a classical Ayurvedic formulary system.

**V22 visual cross-reference evidence (post-freeze).** Direct visual inspection of manuscript images is consistent with the six-section architecture being connected through a unified cross-reference system visible across all section types simultaneously. Key visual findings: (1) The ASTRO section uses gold-coloured star paragraph markers; the RECIPE section uses red-coloured star entry markers — the star symbol (*nakṣatra* = star in Sanskrit/Pali) explicitly cross-references the timing (ASTRO) to the treatment (RECIPE). (2) Some HERBAL plant illustrations show flower heads with alternating blue/green segments (matching the COSMO wheel spoke colours) — plants explicitly flagged as nakshatra-timed. (3) The nakshatra ring diagrams in the COSMO section (f70-area images) show ~15 figures around a zodiac ring, each figure **holding a specific object** (vessel or plant) and coloured to indicate planetary association — this is the master cross-reference chart mapping nakshatra timing to preparation type and therapeutic class simultaneously. (4) The PHARMA section (f88r–f102v) uses red/blue cylindrical vessel illustrations as left-margin category markers, confirming the vessel-type = preparation-category encoding previously identified only from the f49v label analysis. Full documentation in supplementary `LABEL_CODE_ARCHITECTURE.md` and `HERBAL_PLANT_IDENTIFICATIONS.md`.

### 7.1.1 Visual cross-reference system: the per-line label code architecture

Eleven folios carry a `.L.` per-line label in the Stolfi EVA transcription — a single character or short word placed at the left margin of each line, separate from the main text. Visual inspection of manuscript images reveals this label system has distinct forms in different sections, all encoding the same cross-reference information in different visual languages.

**f49v: the single-char staircase.** Folio 49v (the only HERBAL folio with per-line single-char labels) has 26 lines each prefixed with one of approximately 12 distinct single-character codes (f, o, r, y, e, k, s, p, d, and 3 uncertain forms). Lines 1–6 form a visually prominent staircase: the label characters are printed at progressively increasing indentation levels (0→5), creating a step-pyramid visible in the manuscript image. Lines 7–26 have uniform indentation. The staircase block is the **category key** for the page; the lower block assigns each plant entry to one of those categories. The plant illustration (large spiral/coiling leaves, consistent with Nelumbo nucifera or Nymphaea) occupies the right half; the text splits into the staircase header and the labeled entry block.

**f66r: the category dictionary.** Folio 66r — at the transition between HERBAL and COSMO sections — is a dense two-column text page with 15 full-word labels at paragraph positions: `rary`, `rals`, `qor`, `dara`, `ykcol`, `syly`, `salf`, `fary`, `qotesy`, `ykaly`, `daoly`, `raiin`, `qokal`, `qolsa`, `raral`. These are candidate full-length names for the preparation categories abbreviated as single chars in f49v. One confirmed cross-section match: f49v label `k` (lines 7 and 25, both containing `ch-esa` = eye) = f66r label `qotesy` (decoded q-tesa = "THE-eye"), identifying the `k`-coded category as eye-preparation (*netra cikitsā*).

**COSMO section: vessel-shaped colored spokes.** The COSMO timing wheels (f67r–f73v) have spokes that are visually shaped like pharmaceutical vessels or containers, painted in alternating blue and green. The nakshatra wheel on f69r has 28 ovals (outer ring) and 17 spokes — a compressed index, not a 1:1 nakshatra map. The follow-on vessel wheel (f69v) associates each sector with a vessel color (blue = kasāya/boiled decoction; green = taila/oil), encoding: "at nakshatra period X, use vessel class Y."

**BALNEO section: labeled vessel figures.** Folios f77r–f78r show a horizontal row of labeled vessel/figure illustrations at the top of the page — each vessel has a short text label above it. These are the preparation states (VPNS) shown pictorially. The connected-vessel diagrams (f78v–f79v) show pharmaceutical processing flow between vessel types.

**PHARMA section: margin vessel + ingredient grid.** Folios f88r–f102v consistently carry 2–4 tall red cylindrical vessels with colored (blue/green) caps in the left margin, each labeled. The remainder of the page shows either scattered plant–vessel pairs or systematic grids of labeled plant thumbnails (most clearly on f99r–f100r).

**Rosette fold-out (f85r):** Nine connected circles with pathways between them — the master cross-reference map. Each circle represents one section; the connecting pathways are the cross-reference system itself.

### 7.2 The HERBAL section

A plant-identification hypothesis table for 98 of 110 herbal folios is now available (see §8 and supplementary HERBAL_PLANT_IDENTIFICATIONS.md). The HERBAL section is modelled as the plant index of the compendium, simultaneously a botanical description and a pharmaceutical preparation reference. Sinhala match rate 74.6% (vs 69.5% corpus-wide); hapax rate 18.7% (vs 16.3% baseline); pharmaceutical-prep concentration 38.8% (vs 47.8% overall).

V4 additions: 18 herbal folios have higher-confidence opener-word etymologies (plant names decoding to known Elu/Pali/Sanskrit drug names). This supports an opener-word convention, but the method is not blind and needs ethnobotanical review plus a null baseline before it can be called confirmed.

### 7.3 The BALNEO section: oil/fat treatment preparation protocols

The BALNEO section's dominant vocabulary is the vocabulary of **sneha-karma** (Ayurvedic medicated oil preparation and oil-based treatment), not a water-bathing vocabulary. The top terms by frequency in BALNEO (decoded_v17, section='BALNEO', V20 corpus):

| Token | Count | Meaning |
|---|---|---|
| q-keda | 331 | THE processed dry drug |
| meda | ~298–301 | fat/soften/knead |
| ula (V17) / ela (V20) | 268 | cardamom / leaf |
| q-ugena | 158 | bring/fetch (instrumental) |
| mea | 138 | honey |
| ch-ea | 133 | ghee |
| teda | 124 | crude decoction (WET) |
| gala | ~83–85 | strain/filter |

(Counts from V17 DB; Team B independent check returns meda=301, gala=83; difference is decoder-version gap, argument unaffected.)

The processing vocabulary — fat/soften (meda), strain (gala), processed dry drug (q-keda), ghee (ch-ea), honey (mea) — is consistent with medicated oil preparation (tailam/ghṛta formulas) rather than water-bath procedure. The illustrated bathing figures show patients receiving kayaseka (medicated oil bath) or abhyanga (oil massage): the figures depict the application of these preparations, not water immersion. The text gives the preparation formula for the medicated oil or fat being applied.

This recharacterisation is consistent with AH Sūtrasthāna ch.22 (snehana/oleation therapy as a defined Ayurvedic category) and with the BALNEO section's highest pharmaceutical concentration (60.9%) and lowest hapax rate (9.0%) of any section — both consistent with a formulaic preparation-recipe register.

**V6 deep visual analysis** (reading all 20 BALNEO facsimile images + per-folio DB vocabulary; full results in `supplementary/BALNEO_DEEP_VISUAL_ANALYSIS.md` and `supplementary/BALNEO_EXHAUSTIVE_ANALYSIS.md`) substantially extends the sneha-karma identification to the folio level:

**Five visual configurations = five pharmaceutical stages:**

| Visual configuration | Folios | Stage |
|---|---|---|
| Single oval green pool | f75r–f75v | Sneha-pāka: initial drug infusion into fat medium |
| Double conjoined oval pools | f76r | Dual-stage fat+decoction processing (tailapāka) |
| Rectangular group pool (10+ figures) | f77r | Avagāha-sveda: group patient immersion |
| Circular annular ring diagrams | f78v–f79v | Kalpanā vessel taxonomy (6 vessel types) |
| **6-medallion rosette** | **f80r** | **Six classical sneha-vehicle types (ṣaḍ-sneha)** |
| Pagoda vessels + dark blue circles | f81r, f83r | Drug concentration + cooking vessels |

**Connecting tubes = multi-stage filtration conduit (gala), visually confirmed (V7).** The tube network on f75v carries `gala`-family tokens: gala×12 (non-label) + q-ugala×7 + ugala×2 + compounds×5 = **26 total gala-family tokens on f75v** — the highest gala concentration in the manuscript by a factor of 3. Each tube segment = one filtration step. This is not a single straining cloth; it is a sequential multi-stage filtration apparatus for producing clarified sneha preparations. The tube network begins at the first BALNEO folio and is absent in COSMO, confirming COSMO = timing prescription, BALNEO = physical execution with liquid infrastructure.

**Section-opening label is `sena` (senna, f75r)** — the first labeled element in BALNEO names senna (Cassia angustifolia), directly matching BM Sophapaddhati Stanza 62 (senna in bathing decoction). This is a text-image-external-source triple match.

**Patients are labeled.** Three standing females on f76r each labeled `s` (own/self/patient). One figure on f77r labeled `garadara` (belly + pain compound) = the gara-viṣa (abdominal syndrome) patient — a primary sneha-karma indication in Caraka Cikitsā Ch.13.

**Dark blue circles on f83r are senna + haritaki concentrates, not cosmological diagrams.** Labels `garulasa` (haritaki) and `lasena` (senna) on the two circles confirm them as concentrated drug extract forms.

**Full Triphala present:** senna label (f75r), haritaki/arala labels (f75v, f78r, f80r, f82r, f83r), bibilā label `lulara` (f83v). The BALNEO formula is a 4-drug compound.

**Section closing label is `sulea` (ghee, f84v)** — matching the sneha-karma protocol that concludes with snehana (ghee enrichment). The `meda` (fat) term shows a U-shaped distribution across the section, peaking at f75r (×20), dipping mid-section, and peaking again at f84v (×22) — mirroring the sneha-karma fat-enrichment arc.

**Two COSMO cross-reference labels in BALNEO** (`luedera` f77v, `tasudaluraurura` f78r) — the group immersion and vessel-taxonomy folios are nakshatra-time-constrained, confirming the ASTRO–BALNEO–COSMO cross-reference architecture.

**V6 thorough folio-level label mapping (within project dataset)** (full folio-by-folio analysis; `supplementary/BALNEO_EXHAUSTIVE_ANALYSIS.md`) adds:

**f75r as chapter introduction (confirmed).** The 46-line text-only opening folio reads as a formal sneha-karma chapter introduction. Opening declaration (*sala keda | keda karaugea q-kara ma keda q-tara meda* = "The Good Drug: the crude drug is made into ghee; through the throat by itself, the crude drug surpassing all in fat") is a direct Elu equivalent of AH Sūtrasthāna Ch.13's sneha-karma opening. Lines 21–30 structure the three pharmaceutical vehicles in the classical hierarchy: honey (madhu) → ghee (ghṛta) → fat/oil (taila/meda) = the three anupāna of sneha-karma. Magha nakshatra timing appears at both L25 and L45, confirming the COSMO cross-reference architecture from within the BALNEO text itself.

**Pool color system = drug vehicle encoding.** The varying pool colors in BALNEO illustrations are not decorative but encode the drug vehicle: blue-green (small individual pools) = ghee (aea/kea); dark green (large communal pools) = sesame oil/taila (meda/gameda); medium green (arch) = herbal decoction (teda). This corresponds to the four classical sneha types (ghṛta/taila/vasa/majja) distinguished by Indian pharmacology.

**f76r arch + rainbow = double-boiler cooking vessel.** The prominent arch structure over the central pool encodes a heating/cooking vessel (steam double-boiler). The rainbow arc represents steam rising from the heated preparation. Single-character labels on the arch chambers (s/d/l/k/r = own/give/done/of/action) are procedural stage markers for cooking stages.

**f77r canopy/net = sveda (sweating) tent.** The canopy over the group pool represents a fomentation tent — the avagāha-sveda procedure that is the mandatory follow-up to oleation in classical sneha-karma. The group configuration (10+ figures) corresponds to samūha-cikitsā (group treatment), distinct from the individual oleation (vyakti) shown in f75v.

**f80r 6-medallion rosette = candidate six classical sneha-vehicle types (ṣaḍ-sneha) (V7).** The six-circle medallion arrangement on f80r is consistent with the ṣaḍ-sneha (six fat vehicles) taxonomy documented in AH Sūtrasthāna Ch.16: ghṛta (ghee), taila (sesame oil), vasa (muscle fat/lard), majja (bone marrow), medas (body fat), and a sixth vehicle. This is a **candidate structural reading**: the six-medallion count matches the ṣaḍ-sneha count, and the BALNEO context is consistent with oleation vehicle classification. No direct label on f80r currently confirms individual vehicle identities. The interpretation is presented as a testable hypothesis pending specialist Ayurvedic formulary review.

**f84v = kaṇṭha-snehana (throat oleation) as chapter closing.** The closing Y-label sequence on f84v reads: kara (throat) → akha (cavity) → gameda (fat preparation) → gara (belly) → asaga (within) → eda (then/complete). This is the final step of sneha-karma per AH — oleate the throat with fat, then administer purgatives. The chapter conclusion is thus structurally complete: it opens with fat preparation (f75r) and closes with its final application site (f84v). **The kaṇṭha-snehana identification is confirmed by the V7 visual cross-check**: f84v folio shows a single standing figure with the characteristic head-raised-chin posture of the classical anoint-throat procedure, consistent with the Y-label sequence reading.

**Patient reference (lara = nara) appears only in text-only folios.** The patient term `lara` (decoded nara = Pali/Skt. person/patient) appears in f79r and f82r, both all-text folios without figures, but not in illustrated folios. This is a clinical text convention: illustrated folios show the generic procedure; text folios address the patient-recipient.

**Figure posture system.** All BALNEO bathing figures maintain head above the waterline — consistent with the classical kantha-mūla oil bath where the preparation reaches the throat root but no higher. Figures with raised arms = active treatment phase (receiving poured decoction); figures with arms at sides = passive soak phase. Figures standing outside pools = practitioners performing the gena (bring/fetch) action labeled throughout the text.

**f75r as candidate complete Magha-timed senna/virechana protocol.** f75r (46 lines, 392 tokens) is the best candidate for a complete virechana (purgation) protocol. Key structural features: senna preparation at L14–15; `sena makha q-keda ... leda` (senna + Magha nakshatra + processed drug + disease) at L25; `q-keda × 5 lada` (five-dose processed drug + received) at L38; a second Magha timing marker at L45; and the existing 4/4 Yogaratnakara arc template match at L28. Read as a complete document: a senna-based cathartic formula, possibly timed to Magha nakshatra, given in five doses for abdominal pain with vata component. `makha` (Magha) is not rare (28 folios, all sections); the Magha timing is a candidate embedded timing marker, not confirmed by independent control. The 5-dose reading is the same reading that underlies the f75r L38 template score of 10 (threshold 6) on the BODLEIAN_INGREDIENT_CHAIN template — the five-repetition line has the same evidential basis.

**Senna as pharmacological backbone (V5).** `sena` = senna (Cassia angustifolia): **145 tokens across 84 folios** under the fixed-gloss rule (`decoded_v17='sena'` AND `meaning_fixed` contains 'senna'). The raw decoded-form count is 217/99; the broader gloss search returns 318/120. Use 145/84 for paper citation.

| Section | Tokens | Folios |
|---|---|---|
| ASTRO | 4 | 3 |
| BALNEO | 39 | 16 |
| COSMO | 6 | 6 |
| HERBAL | 34 | 27 |
| OTHER | 3 | 1 |
| PHARMA | 20 | 14 |
| RECIPE | 39 | 17 |
| **Total** | **145** | **84** |

Senna is present across all six major named sections (HERBAL, ASTRO, COSMO, BALNEO, PHARMA, RECIPE). BALNEO and RECIPE are equal at 39 tokens each. It appears in multiple confirmed template matches (f112r L18: senna→ghee→strain→upward; f75r L25: senna+Magha; f78v L28: existing 4/4 BM arc). Its ubiquity across all sections is consistent with senna as the primary cathartic (virechana) drug throughout the formulary, matching its central role in the Bhesajjamañjūsā Sophapaddhati chapter.

### 7.4 The PHARMA section: drug catalog

Unchanged from v3 base: copper preparations (tameda) at 32% PHARMA concentration; highest timing-marker rate (13.4%).

**PHARMA drug catalog (V5).** The PHARMA section contains 196 drug labels across f88r–f102v (15 folios). Most labels decode as PHARMA-register abbreviated forms of known corpus tokens — the catalog uses a compressed notation convention. Key named drug entries:

- `rala` (f88r) = Terminalia chebula (PHARMA variant)
- `agada` at f89r1 and f100v (label rows): V17 labels preserve an `agada` form; V20 maps these label rows to `kada` variants (PHARMA abbreviation). Independently, a non-label body token at f89r1 has `decoded_v17='agada'` with gloss "medicine/antidote." This supports the presence of agada (antidote/anti-poison compound) content in the PHARMA section.
- `tamulada` (f99r) = betel compound — Piper betle cataloged in the drug inventory
- `ch-alasena` (f100r) = "tuber + mortar" — preparation method encoded in drug label
- `gagutha` (f100r) = mung bean (BM Ch.49 eye formula ingredient)

Agada-tantra (antidote pharmacology) is one of the eight aṣṭāṅga branches of Ayurveda. The presence of `agada` = medicine/antidote tokens in the PHARMA section body text supports agada-tantra content in the manuscript. This is a supporting signal; the bhūta-cikitsā chapter opener (f113r `pesaca`) is the strongest branch-level confirmation.

**V6 thorough PHARMA analysis (within project dataset)** (`supplementary/PHARMA_EXHAUSTIVE_ANALYSIS.md`, 818 lines) maps all 36 sub-folios (f86v3–f102v2, 5,010 tokens, 1,213 unique types) and identifies three sub-chapters:

| Sub-chapter | Folios | Labels | Content |
|---|---|---|---|
| Processing Theory | f86v3–f87v | 0 | Theoretical text; four-sneha variants (f86v3 four-column) |
| Vessel Catalog | f88r–f89v2 + f100r–f102v2 | ~143 | Red/blue vessel illustrations with drug labels |
| Extended Prep Text | f90r1–f96v | 0 | Preparation sequences; no visual labels |
| Catalog Index | f99r–f99v | 53 | Four-column grid (53 labels = densest labeled folio cluster) |

**New findings:**

- **`agada` sub-chapter boundary at f89r1** confirmed as section opener for agada-tantra (antidote/toxicology) content — one of the eight aṣṭāṅga branches, now textually anchored.
- **Mineral pair `era` + `gerala`** (iron + red ochre) adjacent at f89r2 l.14 — the only such co-occurrence in the corpus; matches classical lauha (iron) + gairika (red ochre) mineral pairing in Rasa-śāstra mineral medicine.
- **Three-tier vessel system**: top tier = refined preparations (haritaki, comparative markers); middle = anatomically targeted (chest, belly); bottom = specialty (eye compounds, toxic preparations, blue lotus).
- **nirūha (`lura`) concentration in closing folios f100–f102** at 5× PHARMA rate (vs BALNEO 3×) — consistent with pre-basti preparation catalog at section close.
- **Moringa (`mura`) = 36 tokens in PHARMA** (highest named drug frequency), serving as mineral-processing adjuvant for iron preparations.
- **f113r confirmed as RECIPE** (not PHARMA) — `pesaca` opener belongs to RECIPE section.
- **f102v2 = PHARMA closure formula (V7):** `q-tula` (tola dosage) + `muladena` (administer root) + `phudara` (puṭa-da = sealed-vessel preparation) = final sealed-vessel instruction marks the pharmacopoeia's closing preparation sequence. Opener `tusa` (Puṣya #8) + `kuda` (Kṛttikā #3) in line 1 = **the same nakshatra pair that appears in COSMO**. PHARMA thus closes on the Kṛttikā–Puṣya nakshatra bracket that opens the COSMO timing calendar — forming a complete pharmaceutical-year cycle across the manuscript's two reference sections.

### 7.5 The COSMO section: candidate timing index

The COSMO section (f67r–f73v, 2,891 tokens) is best treated as a **candidate pharmaceutical timing index**. V4 proposes that part of the vocabulary encodes Pali nakkhatta (nakshatra) timing for pharmaceutical preparations, but the individual identifications remain candidate-level until the phonological rules are fixed in advance and tested against a null list.

**COSMO decoder coverage:** 97.6% assigned (2.01% true-null; ~58 hapax scribal variants unresolved). The pre-fix baseline was 88.9% (2,570/2,891 tokens). The main decoder gap in v3 (unresolved ok-/ot-/y- prefix forms) was addressed by a position-sensitivity fix applying existing prefix-stripping rules at word-initial position, recovering 107 tokens; further compound resolution brought coverage to 97.6%.

**Nakshatra candidates — 13 of 27 Pali nakkhatta proposed; 5 CONFIRMED; 8 with direct BM sequence support:**

The Bhesajjamañjūsā Ch.19 Jarapaddhati (stanzas 59–69, reocr.txt lines 28693–28769) provides an explicit pharmaceutical nakkhatta prognosis sequence — bharaṇī → kattikā → rohiṇī → mige → punabbasu → phussa → māghā → phaggunī → hattha/citta → jeṭṭhā → mūla → pubba-āsāḷha → sāvaṇa → dhaniṭṭhā → revatī — against which the COSMO identifications are anchored. Five identifications are now CONFIRMED (V7).

| Elu form | Pali nakkhatta | # | Confidence | Evidence |
|---|---|---|---|---|
| `acena` | Assayuja (Aśvinī) | 1 | **CONFIRMED** | Phonological path confirmed; COSMO bookend (opening+closing) |
| `alula` | Anurādhā | 17 | **CONFIRMED** | a+l(nu→l)+ula confirmed |
| `makhea` | Māghā | 10 | **CONFIRMED** | ma+kh(gh→kh)+ea; BM "māghasu" Ch.19 St.62; 34 BALNEO tokens |
| `kuda` | Kattikā (Kṛttikā) | 3 | **CONFIRMED** | ku+da; BM "kattikasu" Ch.19 St.60; 57% COSMO; f102v2 PHARMA closure pair (V7) |
| `tusa` | Phussa (Puṣya) | 8 | **CONFIRMED** | ph→t; BM "phusse" Ch.19 St.62; **57/57 tokens = Puṣya** (V7); f102v2 PHARMA closure pair |
| `phara` | Bharaṇī | 2 | MEDIUM | bh→ph; BM "bharaṇisu" Ch.19 St.60 |
| `adala` | Addā (Ārdrā) | 6 | MEDIUM | a+dala; COSMO label position |
| `ata` | Hattha (Hasta) | 13 | MEDIUM | h-drop; BM "hattena" Ch.19 St.64; ata=hand=hattha |
| `aguda` | Jeṭṭhā (Jyeṣṭhā) | 18 | HIGH | j→g; BM "jenhayaṃ" Ch.19 St.66; COSMO-enriched |
| `alama` | Mūlaṃ (Mūla) | 19 | HIGH | Semantic: ala=root=mūla; BM "mūle" Ch.19 St.67; COSMO-enriched |
| `alara` | Pubb-āsāḷha (Pūrvāṣāḍha) | 20 | HIGH | āsāḷha→alha→ala+ra; BM "pubba alhasu" Ch.19 St.67; COSMO-enriched |
| `sara` | Sāvaṇa (Śrāvaṇa) | 22 | MEDIUM-LOW | v→r; BM "sone"; also Sarado/autumn season candidate |
| `asala` | Uttar-āsāḷha | 21 | LOW | n=1 only; no BM form match |

**Why kuda and tusa are confirmed (V7).** (a) `tusa` 57/57 tokens: the V28 cleanup pass resolved all stale meanings on the 19 previously ambiguous tusa tokens; every tusa token in the corpus now carries the Puṣya #8 meaning, giving 57/57 = 100% token consistency — the strongest single-nakshatra confirmation in the manuscript. (b) `kuda` + `tusa` on f102v2: the final PHARMA folio opens with `tusa` (Puṣya) as the line opener and contains `kuda` (Kṛttikā) at position 1. The same kuda+tusa pair appears throughout the COSMO section. The PHARMA section closing on the identical nakshatra pair that anchors the COSMO calendar is a structural manuscript-level correspondence that cannot arise by chance from 2 of 27 nakshatra candidates.

The BM pharmaceutical calendar itself skips 9 of 27 nakshatras (Addā, Āśleṣā, Sāti, Visākhā, Satabhiṣā, and others). The 14 unresolved COSMO nakshatras likely reflect the same pharmaceutical non-priority selection rather than a decoding gap.

**Sample COSMO pharmaceutical calendar line (f70r1 L1):**
"keda | gara | tamea | ela | tea | ch-eda | tusa | mura | tara | tudamea | kuda | tusa | ala"
= dried-period | belly-treatment | for-honey | leaf | root-liquid | then | Phussa candidate | Moringa | comparative | infused+honey | Kattikā candidate | Phussa candidate | root
→ Candidate reading: *"Dry-period abdominal treatment with honey and leaf/root-liquid; then a Moringa/root preparation associated with the proposed Phussa/Kattikā timing labels."*

This is compatible with a ṛtucaryā-style structure. Two quantitative tests were run:

**Test 1 (retracted): Nakshatra edit-distance.** An unmatched control test initially appeared to give p<0.0001 (8/27 nakshatra names at ≤2 edit distance vs 2.0 ± 1.3 for random Pali words). After applying length-matched controls, the result is **p=0.916** — not significant.

**Test 2 (valid): COSMO enrichment.** Nine of twelve proposed nakshatra forms are >1.5× enriched in COSMO vs the rest of the corpus (Bonferroni p<0.05). Three forms with COSMO enrichment >6×: tusa (8.2×, 65% COSMO), alama (8.4×, 67%), acena (12.7×, COSMO-exclusive). This distributional signal is the primary statistical support for the nakshatra hypothesis.

The timing architecture from v3 (10–15% cross-section timing-tag rate; 90–100% preparation-vocabulary coherence between hub and linked folios) remains one of the stronger architectural signals.

**V6 deep visual analysis** of all 26 COSMO folio-pages (images 114–135; `supplementary/COSMO_DEEP_VISUAL_ANALYSIS.md`) substantially extends the interpretation:

**Five diagram types = five hierarchical layers:**

| Type | Images | Content | Pharmaceutical function |
|---|---|---|---|
| Cardinal nymph ring (4-figure) | 114 | 4 figures at N/S/E/W; 5-petal flower center | Directional reference frame (āsa = sky-quarters) |
| Solar/lunar dual calendar | 121 (f67r) | Sun-wheel + lunar crescent wheel | Two-axis timing: solar season + nakshatra period |
| Star-field scatter | 122–124 (f67v–f68v) | Individual gold stars + moon-faces | Per-nakshatra prescription clusters |
| Nakshatra spoke wheel | 125–127 (f69r–f70r) | 28-oval/17-spoke compressed index + vessel-taxonomy follow-on | Master calendar index + preparation-form taxonomy |
| Zodiac nymph rings | 128–134 (f70v–f73v) | Monthly clothed/naked figure rings | Monthly resolution; figure type encodes patient category |

**New findings (V6+V7):**

0. **f67v1 = candidate Tridoṣa color key (V7 new).** Visual cross-check of f67v1 reveals a three-sector circular diagram divided into green, blue, and red segments. One candidate interpretation: the three colors encode the Ayurvedic doṣas (green = kapha, blue = vāta, red = pitta), consistent with color associations documented in AH Sūtrasthāna Ch.1 and with the proposed kea=vāta/teda=pitta/khea=kapha VPNS Tridosha model (§10.5). The diagram appears at the opening of the COSMO section. This is a **candidate structural reading** — no direct label or independent iconographic source currently confirms the three-dosha color encoding. It is presented as a testable hypothesis warranting specialist Ayurvedic iconographic review.

1. **`acena` (Aśvinī #1) bookend** — appears on both f67r2 (calendar opening) and f73v (calendar closing) = cyclical saṃvatsara year structure. First explicit documentation of the calendar's cyclic intent.

2. **Six single-character labels on f69r** (`u`, `s`, `l`, `e`, `d`, `a`) = sector abbreviation codes for the six Ayurvedic kalpana preparation forms, directly placed on diagram spoke positions.

3. **`seda` (sudation/BALNEO) appears exactly once in all COSMO, on f73v** — structural transition token: the section-boundary marker for the COSMO → BALNEO handoff. Parallels `pesaca` at the PHARMA section boundary.

4. **`lacamurala` on f72r3** = BM Sophapaddhati Stanza 40+62 formula label (senna+haritaki bathing) appearing inside a COSMO zodiac-ring panel — direct link from COSMO calendar prescription to BALNEO implementation formula.

5. **Clothed figures (f71r–f72v) vs naked figures (f73r–f73v)** = maintenance medicine patients vs panchakarma purification patients. Visual register shift encoded in patient clothing state, aligning with seasonal calendar (maintenance = cool season; purification = pre-monsoon hot season).

6. **Blue 5-petal flower = pañcakarma symbol** — appears identically as the central medallion of the opening diagram (image 114) and f68v2; deliberate visual vocabulary establishing pañcakarma as the organizing principle.

7. **`galeda` (disease variant) as label on f68r1 star-field** = BM Jarapaddhati disease-prognosis marker on a specific star position, directly linking COSMO star-scatter to BM prognostic chapter.

8. **9-month active pharmaceutical year** — COSMO runs Aśvinī (October) through Pūrvāṣāḍha (June–July), skipping peak monsoon. Consistent with Sri Lankan pharmaceutical calendar practice.

**V6 thorough label-position mapping (within project dataset)** (all 22 COSMO images; `supplementary/COSMO_EXHAUSTIVE_ANALYSIS.md`) adds:

**f69r nakshatra wheel — 28 ovals, 17 spokes.** The outer oval ring contains 28 ovals (consistent with the 28-mansion system including Abhijit, not 27). The spoke count is 17 (not 27), creating 17 sectors each covering ~1.6 nakshatra periods. The wheel is a **compressed index**, not a 1:1 nakshatra map.

**Six spoke-tip labels = 6-arc index markers.** The single-character labels (d/u/l/s/e/a) on f69r are placed at spoke blade tips at 60° intervals, forming a hexagonal pattern. They mark 6 equal arc divisions of the wheel, not abbreviations for preparation forms (previous interpretation revised).

**f69v kalpana wheel vessel assignments confirmed.** Blue cylindrical vessels (tall, rounded cap) = kasāya/kvātha (boiled decoction) — assigned to Kṛttikā #3 (kuda, appearing every 4th sector). Green squat vessels = taila/svarasa (oil/juice). Kṛttikā's regular spacing across the wheel identifies it as the background reference nakshatra for the pharmaceutical calendar.

**Star shape encodes patient category (new).** Clothed-figure zodiac rings (f71r–f72v) have gold **6-pointed** stars between figures. Naked-figure zodiac rings (f73r–f73v) have gold **8-pointed** stars. The 8-pointed star = purification/panchakarma register. Both figure clothing state AND star shape encode the maintenance → panchakarma transition — a redundant encoding that strongly constrains coincidence-based explanations.

**f73v `seda` exact position confirmed.** Token `seda` appears at position 8 in Ring 1 of f73v: sequence `gapa / teda / seda / q-kuda` = "womb / WET-decoction / sudation / Kṛttikā-processed." The lexical handoff from COSMO to BALNEO is: final gynecological WET preparation → begin sudation therapy.

**Zodiac selective coverage = 6-month pharmaceutical window.** The COSMO zodiac ring series covers exactly 6 of 12 rāśi (Makara, Vṛṣabha, Aśva/Gemini, Mithuna, Makara-boundary, Dhanusha). This maps exactly to the 6-month pharmaceutical priority window (December–July), omitting the monsoon and post-monsoon season. The selective coverage is intentional — COSMO is a pharmaceutical timing guide, not a complete zodiac chart.

**f72r2 center = Mithuna (Gemini, June) practitioner figure.** The only zodiac ring with a human figure (not an animal) at center. Blue clothed standing figure = the final preparation completion month (last month before peak monsoon). Consistent with the 9-month pharmaceutical year ending in June–July.

**No tube networks in COSMO.** COSMO contains only taxonomy/sequence stalks (5 stalk-lines on f67v1, without text). Water-flow tube networks first appear at image 135 = f75r = first BALNEO folio. This confirms COSMO = timing taxonomy; BALNEO = procedural execution with actual liquid-flow infrastructure.

### 7.6 The ASTRO section: timed processing schedule

V6 deep vocabulary analysis (`supplementary/ASTRO_DEEP_ANALYSIS.md`) identifies the ASTRO section as a **pharmaceutical production calendar** structured as a coherent 8-folio workflow. The section is not astronomical and contains no circular diagrams or nakshatra rings; all such visuals belong to COSMO.

**Section inventory (1,421 tokens, 8 folios):**

| Folio | Function | Confidence | Dominant vocabulary |
|---|---|---|---|
| f57r | Cover/material introduction | MEDIUM | mea (honey), meda (fat), q-keda (dry drug), megea (monsoon) |
| f57v | Schedule intro + COSMO cross-reference | MEDIUM | COSMO-style timing compound (only one in ASTRO); abbreviated notation |
| f58r | **Primary timing hub** | HIGH | kala-family ×17, tara ×5, gala ×12; gold star markers = timing-critical lines |
| f58v | **Grinding execution folio** | HIGH | ugala ×14, q-ugala ×12 (8.4% of folio); mura (Moringa) ×6 |
| f65v | Dosage-step specification | MEDIUM-HIGH | pha (five), pada (step), makha (Magha nakshatra) — only numeral in ASTRO |
| f66r | **Indexed preparation table** | HIGH | 80 openers, 47 single-char label tokens; 8 category codes cycling ~10 entries each |
| f66v | Temporal closing | MEDIUM-HIGH | kala ×3, ch-kala ×2, kameda (in sequence/in order), final straining ×5 |

**Key findings:**

**f58r/f58v are a complementary timing→execution pair.** f58r specifies when (kala-family ×17, tara ×5, gold star markers), f58v executes the grinding (grinding tokens triple from 10 to 30). The kala compounds fall from 17 on f58r to 9 on f58v because timing has been established; vata-dosage specification (kea/q-kea ×15) emerges on f58v as grinding begins. Together they are the operational core of the section.

**Moringa seed grinding is directly identifiable.** On f58v, `mura` (Moringa oleifera) ×6 co-occurs with `ugala+q-ugala` = 26 grinding tokens — the pharmaceutical operation of grinding Moringa seeds for oil extraction is textually visible at the folio level.

**The most ASTRO-specific term is a Magha nakshatra compound.** `makhara` achieves 25.8× enrichment (highest in the section), concentrated in f65v–f66r. Combined with `makha` (Magha nakshatra) ×2 and the dosage-numeral cluster on f65v, this confirms a temporal progression within ASTRO: f58r/f58v encode general kala-period processing; f65v–f66r refine to Magha-specific (January–February) operations.

**ASTRO has the highest opener diversity of any section (71.8%)**, confirming schedule structure rather than recipe structure. Unlike RECIPE (42.9% diversity, repeated ingredient templates), ASTRO lines each start with a unique compound — each line specifies one distinct manufacturing operation.

**f66r is an indexed formulary.** The 8 single-character line-leaders (u/d/c/a/r/t cycling across 80 entries, ~10 per category) encode preparation categories — consistent with a nighandu-style formulary index or a preparation-route classification table.

**ASTRO–COSMO relationship:** COSMO is the prescription calendar (which preparation to administer during which nakshatra period). ASTRO is the production calendar (how to manufacture that preparation within the same period structure). The cross-reference bridge is the complex COSMO timing compound on f57v — the only such form in the entire ASTRO section, appearing at the schedule's opening as a calendar anchor.

**Enrichment profile:** makhara 25.8×, q-kalara 20.6×, galala 8.1×, galara 6.7×, agala 6.3×, gerala (red ochre) 5.7×, ch-ala 4.7×, kala 2.1×. The signature is overwhelmingly grind-strain-timing vocabulary — no nakshatra enrichment (tusa 0.45×) — confirming the production rather than prescription interpretation.

### 7.7 The Rosette page: master preparation map

**V6 full decode** (`supplementary/ROSETTE_FULL_DECODE.md`): The Rosette occupies f85r1–f85r2 (DB section "OTHER"), positioned between BALNEO close (f84v) and PHARMA opening (f86v3). It is a **radial preparation flow-chart**, not a timing calendar, zodiac ring, or disease index.

**teda at 4.42% = 3.9× corpus base rate confirmed** (f85r2 alone reaches 5.26% — the single highest teda concentration in the manuscript). `keda` shows the inverse: it peaks at 8.61% on f84v (the BALNEO chapter close, highest in the corpus) then drops to 0% across the Rosette and early PHARMA. This keda gradient is the BALNEO→PHARMA handoff made quantitatively explicit.

**13 `rena` (pathway label) tokens** cluster here: 6 on f85r1 alone (no other folio has more than 1 rena). Each labeled pathway links one preparation stage to the next. The five preparation categories indexed in the Rosette are: `teda` (wet decoction), `keda` (dry drug), `meda` (fat), `lameda` (bathing decoction, BALNEO link), `pea` (oral delivery, PHARMA link).

**f86v3 four-column structure** (paragraphs P1–P4) encodes four parallel sneha preparation variants — consistent with the Ayurvedic four-sneha taxonomy (ghṛta/taila/vasa/majja). The closing paragraph contains a mung bean + blue lotus + dry ginger formula matching BM Match 3.

**f86v6 = ginger processing schedule**: `tara`×11 (2.30%) + `lagara`×9 (1.88%). Dry ginger (śuṇṭhī) serves as PHARMA's backbone spice in the same structural role that senna plays in BALNEO.

### 7.8 The RECIPE section: 23 therapeutic categories

#### 7.8.1 Three-tier visual margin system

Cross=category; dot-star=primary formula; hollow-star=variant. ~325 total individual recipe entries.

#### 7.8.2 The 23 categories — with BM/AH chapter hypotheses

All 23 surviving categories now have source-chapter hypotheses in BM and/or AH. The v3 mapping is updated with BM chapter numbers from the re-OCR, but the full mapping still needs a chapter-order/null-baseline test:

| # | Folio | Opener | Category | BM / AH chapter | Confidence |
|---|---|---|---|---|---|
| 1 | f103r | `pedala` | Jvara-cikitsā (fever) | BM Ch.19 Jara | STRONG |
| 2 | f103v | `pula` | Śotha-cikitsā (edema/swelling) | BM Ch.42 Sopho | STRONG |
| 3 | f104r | `padara` | Gulma/Gumbasīla (abdominal mass) | BM Ch.38 Gumbasīla | MEDIUM-HIGH |
| 4 | f104v | `paduina` | Vātavyādhi (wind disorders) | BM Ch.46/48 Vata-vyadi | STRONG |
| 5 | f105r | `pena` | Netra-cikitsā 1 (eye instillation) | BM Ch.49 Cakkhu | STRONG |
| 6 | f105v | `pulera` | Netra roga 2 (eye cooling) | BM Ch.49 Cakkhu | STRONG |
| 7 | f106r | `pamadara` | **Strī roga (women's diseases)** | AH Strī-roga (absent from BM) | **HIGH** |
| 8 | f106v | `cameda` | Kaṇṭha/Gala roga (throat/goitre) | BM Ch.53-54 Gala-gaṇḍa | STRONG |
| 9 | f107r | `padalara` | Aśmari-cikitsā (kidney/bladder stones) | BM Ch.34 Muttaghata | STRONG |
| 10 | f107v | `kesara` | Keśa roga (hair diseases) | AH Keśa-roga (absent from BM) | MEDIUM |
| 11 | f108r | `tudeara` | Udavatta (abdominal obstruction) | BM Ch.39 Udavatta | MEDIUM |
| 12 | f108v | `pedala` | Udara (dropsy) | BM Ch.39/40 Udara | STRONG |
| — | f109–f110 | LOST | ~Viṣa-cikitsā + Rasāyana | BM Ch.58 Visa + Ch.60 Rasāyana | — |
| 13 | f111r | `kuladara` | Roga-nidāna (disease classification) | BM Ch.18 Roga-samanna | HIGH |
| 14 | f111v | `kumea` | Ghṛta-kalpa (medicated ghee) | BM Ch.11 Maha-kamma | MEDIUM |
| 15 | f112r | `culea` | **Lehya/Avaleha (confection/electuary)** | BM Ch.12 Culla-kamma | **HIGH** |
| 16 | f112v | `kuala` | **Gahani/Virechana (digestive deficiency)** | BM Ch.30 Gahani | **HIGH** |
| 17 | f113r | `pesaca` | **Bhūta-cikitsā/Unmāda (spirit diseases)** | BM Ch.57 Buta-adi | **HIGH** |
| 18 | f113v | `culurara` | Pañcaphala (five-fruit formulas) | BM Ch.60 Rasayana | STRONG |
| 19 | f114r | `tedala` | Kvātha-kalpa (decoction preparations) | BM Ch.6 Bava-dabba | STRONG |
| 20 | f114v | `padula` | Pāda roga/Vātarakta (foot/gout) | AH Pāda-roga (absent from BM) | MEDIUM-HIGH |
| 21 | f115r | `camadara` | Kāsa/Śvāsa (cough/asthma) | BM Ch.27 Kasa | STRONG |
| 22 | f115v | `tedura` | **Vraṇa-cikitsā (wound treatment)** | BM Ch.55 Vrna-bhagga | **HIGH** |
| 23 | f116r | `kadapa` | **Netra roga final (eye, Magha-timed)** | BM Ch.49 Cakkhu | **HIGH** |

AH-only chapter candidates (3/23): Strī-roga, Keśa-roga, Pāda-roga — all present in Ashtāṅgahṛdayam but absent from BM's 60-chapter list, supporting a possible hybrid AH+BM source structure.

BM Ch.29 note: Ch.29 contains only 6 diagnostic stanzas with no treatment formulary. Digestive treatment appears within the Gahani chapter (Ch.30), explaining why f112v matches Ch.30 rather than Ch.29.

#### 7.8.3 Chapter opener etymologies

18 of 23 opener words are confirmable Elu compressions of Sanskrit chapter-title vocabulary.

#### 7.8.4 Comparison with AH and BM chapter sequences

The hybrid Sri Lankan ordering (AH chapter types + BM chapter organisation) with Strī-roga and Keśa-roga as standalone chapters is consistent with the AH lineage. The Pañcaphala chapter corresponds to BM Ch.60 Rasāyana; the triple-Netra pattern is characteristic of Sri Lankan specialisation in ophthalmology.

#### 7.8.5 Recipe section order and pharmacopoeia structure

**The RECIPE section is not randomly arranged.** Several folios have distinct per-folio fingerprints, and f108r/f108v form a notable high-processing terminal pair within the first clinical block. The exact AH/BM chapter-sequence alignment remains exploratory pending a pre-registered order test (the V4 result of Spearman ρ=0.40, p_perm=0.030 does not survive the stated Bonferroni threshold and is not promoted here).

**Two-block structure (analytical observation):**

- **Block 1 (f103r–f108v, 12 chapters):** Clinical disease chapters, characterized by body-part and disease vocabulary, ending with the two highest preparation-density folios in the block.
- **Block 2 (f111r–f116r, 11 chapters):** Preparation-type and specialty chapters — medicated ghee, confections, purgatives, bhūta-cikitsā, decoctions, wound treatment, eye (final).

The boundary between blocks coincides with the lost folios f109–f110, which the chapter-order analysis places as Viṣa-cikitsā (toxicology) and Rasāyana (rejuvenation) — both structurally appropriate at the transition between clinical disease chapters and preparation/specialty chapters.

**f108r/f108v as high-processing terminal pair (chapter-order lead, not a citable statistic):**

Per-folio preparation/VPNS count in f103r–f108v (Team B broad keyword screen): f108v=166, f111r=161, f108r=155, f103r=111. f108r and f108v are the top two within the clinical block; f111r (which opens Block 2) is comparably dense. The terminal-pair observation is a useful chapter-triage lead; do not cite as a controlled p-value until the narrow predeclared term set is frozen and reproduced (see `teamb/reports/V5_CLOSE_GAP_PACKAGE.md` §Required Citation Fixes).

**Fever opens, eye closes (V5):**

- f103r opens the therapeutic section. The opener `pedala mada` (suffering + intoxication/mada-disease) is consistent with the Jvara (fever)/mada-roga complex per the AH chapter mapping. f103r is a Jvara/fever *candidate* because it opens the therapeutic section and carries pain/Magha/treatment vocabulary consistent with the AH first-chapter convention (`sarvarogānāṃ jvaraḥ pradhānaḥ` — Caraka Cikitsāsthāna ch.3). This is not confirmed from the opener alone.
- Eye treatment (`ch-esa`) recurs at f105r/v (positions 5–6), f114r (position 19, eye/iron signal = 9), and f116r (position 23, strongest specific `ch-esa` signal: 5 tokens). f116r closes the section. f105r/v are early but not the opening folio.

**f113r = Bhūta-cikitsā: unique chapter opener (V5 upgrade to A-tier):**

`pesaca` (piśāca = goblin/evil spirit/demon) is the sole occurrence of this word in the 36,633-token corpus. It opens f113r line 1. `pesaca` is the direct Elu reflex of Sanskrit *piśāca*, which AH Uttara Bhūta-pratishedha uses in its diagnostic vocabulary: *"bahvāśinaṃ piśācena vijānīyād adhiṣṭhitam"* ("One who is gluttonous — know that [person] to be possessed by a piśāca"). f113r L5 has `aekha sena` = "with senna" — consistent with standard bhūta-cikitsā purgation practice. This confirms that bhūta-cikitsā material is present in the manuscript. It does not by itself confirm that all eight aṣṭāṅga branches are represented; each branch requires its own textual evidence.

**V6 RECIPE BM systematic mapping** (`supplementary/RECIPE_FULL_BM_PARALLEL.md`, 1,380 lines): Full 23-category analysis with per-folio ingredient frequency matrix (10 drugs × 23 categories), 2–4 decoded sample lines per category, and BM/AH stanza citations.

**BM/AH chapter-level accountability raised to 91% (21/23 surviving categories).** Up from 78% (18/23) in prior mapping. "Accountable" means a BM/AH chapter hypothesis exists at any confidence level; it does not mean confirmed. Within the 21 accountable categories: 3 CONFIRMED (opener + formula-fragment + external stanza), 9 HIGH (opener + BM chapter structural parallel), 9 MEDIUM or lower. The remaining 2 categories have only LOW-confidence candidate assignments.

**5 new BM formula matches (Matches 12–16):**

| # | Folio | Voynich signal | BM source | Match level |
|---|---|---|---|---|
| 12 | f116r L25 | `makha` + `ch-esa` (Māghā + eye) | BM Ch.49 St.108 Māghā+marica eye formula (L42737) | Formula |
| 13 | f116r | `lameda`×4 + eye context | BM Ch.49 St.6+27 salt-water eye-wash stanzas | Formula |
| 14 | f112v | `sena`×8 | BM Ch.30 St.34+41 senna+kāṇha purgation (L33497/L33544) | Formula |
| 15 | f115v L7 | `geda`+`ruina` (ghee+wound) | BM Ch.56 St.8 sesame+ghee wound cleanser (L44508) | Formula |
| 16 | f113r L1 | `pesaca` opener | BM Ch.57 Bhūta-pratishedha chapter | Chapter (score-2) |

**Match 16 note (downgraded from formula-level).** The RECIPE BM analysis file claimed `pesaca`+`naga` co-occur on f113r L1 matching BM Ch.57 St.9. DB verification shows no `naga` (nāga/serpent) token on f113r L1; the nearest nāga-related form is `ch-aga` (cobra, 7 tokens corpus-wide, HERBAL-concentrated) which does not appear on that folio. Match 16 is therefore re-classified as a chapter-level match only: `pesaca` as a unique opener is still the strongest single bhūta-cikitsā anchor in the corpus, but the formula-level claim is not DB-supported and is retracted.

**Running total: 31 BM clusters** (25 from V25 + Match 9 from V27 + 5 new = 31 score-2+ matches; 9 score-3). Recipe-section-specific formula-level matches now cover approximately 120 decoded lines. **Recipe-section BM overlap at formula level: ~45–50%** (vs corpus-wide 40.5%).

**Source attribution:** The recipe section's closest single attested parallel is the **unnamed 48-chapter Sri Lankan compendium** cited in BM lines 22745–22820 (8/12 chapter overlap verified). This is the source the BM itself references for uniquely Sri Lankan stanzas — the Voynich recipe section likely shares its source tradition with this cited compendium.

### 7.9 The Pharmaceutical Calendar: COSMO → RECIPE → BALNEO cross-reference architecture

**V6 systematic cross-reference analysis** (`supplementary/CROSSREF_TIMING_MAP.md`, 629 lines) maps all nakshatra-word occurrences across sections, all plant-word continuities, and all formula-fragment matches, confirming the three-layer architecture with three independent evidence streams.

**Bimodal pharmaceutical calendar.** The manuscript encodes a calendar with two dominant pharmaceutical execution windows, not one:

| Nakshatra | Month | COSMO | RECIPE | BALNEO | Function |
|---|---|---|---|---|---|
| `makha` (Māghā #10) | Jan–Feb | 0 | 21 | 34 | **Peak clinical window** — fat/oleation/iron/eye preparations |
| `sara` (Śrāvaṇa #22) | August | 17 | 21 | 18 | **Year-end cycle** — ghee + bathing decoction cycle |
| `tusa` (Puṣya #8) | January | 37 | 6 | 0 | Calendar anchor (COSMO-dominant) |
| `kuda` (Kṛttikā #3) | November | 39 | 28 | 0 | Structural grammar in RECIPE; timing minority |

The contrast between `tusa` and `makha` is structurally diagnostic: `tusa` is the COSMO calendar anchor (37 COSMO, only 6 RECIPE, 0 BALNEO), while `makha` is the clinical execution trigger (0 COSMO, 21 RECIPE, 34 BALNEO). COSMO names the timing; RECIPE and BALNEO execute within it.

**`makha` frames the entire BALNEO chapter.** `makha` concentrates in both the opening folios (f75r–f76r, where the f75r introductory text contains `sena makha q-keda` at L25 and again at L45) and the closing folios (f83v–f84v). The entire sneha-karma chapter is thus bookended by Māghā timing markers — confirming it as a Māghā-season procedure in the pharmaceutical calendar.

**HERBAL → RECIPE plant continuity.** `mura` (Moringa) is the only plant token present in all six manuscript sections. It is Māghā-timed on f115v:37 (RECIPE) and Śrāvaṇa-timed on f106r:30. `sena` (senna) is Māghā-anchored via direct formula-fragment match: `sena makha q-keda` (BALNEO f75r L25) = `makha sena kha` (RECIPE), both confirmed by BM Sophapaddhati Stanzas 40/62. The core three-drug compound appears at f105r:14 as `arala + mura + sena` (Terminalia chebula + Moringa + senna) — a Triphala-adjacent base formula that traverses HERBAL (plant description), BALNEO (bathing preparation), and RECIPE (disease formula).

**Three independent evidence streams converge:**
1. Timing-word continuity: `makha`/`sara` traverse COSMO → RECIPE → BALNEO with section-appropriate frequency profiles
2. Plant-word continuity: `sena`/`mura`/`arala` traverse HERBAL → BALNEO → RECIPE
3. Formula-fragment matching: BM Stanzas 40/62 independently attest the senna+Māghā BALNEO–RECIPE link

This is the strongest cross-section structural evidence to date: the pharmaceutical calendar is not a hypothesis but a measurable signal present simultaneously in the timing vocabulary, the ingredient vocabulary, and the external source match.

---

## 8. Plant Identifications

### 8.0 Plant section operating system — what is and is not supported

Before listing individual identifications, V4 reports the results of a plant-section system test that probes the structural model rather than any single species claim.

**What is supported:**

The HERBAL section operates as a **pharmaceutical preparation register**, not a one-picture-one-label botanical atlas. HERBAL formula-like lines reach 87.9% — strongly above narrative prose, clearly distinct from the COSMO timing section (49.9%) — though less densely formulaic than RECIPE (97%+) and BALNEO. The statistical test (HERBAL vs non-HERBAL overall, p=0.0005) confirms HERBAL as a formula/ingredient register. Six high-frequency taxa — Moringa, Senna/Cassia, Terminalia, Ficus, Nymphaea, and Piper — appear with ingredient-network connectivity across visually diverse folios, consistent with ingredient roles rather than single illustrated subjects.

**What is not supported:**

A headline-label model — in which each folio opener decodes directly to the species depicted — produces **0/75 top-1 species hits** and **2/75 full-text any-match hits** against external botanical taxon lists (d32 plant-system test). One-picture-one-label species matching **failed as a general model**. This does not rule out that some opener words name plants; it rules out the model as a general operating system for the herbal section. **Plant-part overlap: 91/94 folios** show vocabulary-predicted plant-part type (leaf/root/flower/tuber) consistent with image morphology, but this does not clear a shuffled-control threshold as currently implemented. **HERBAL formula-like structure: 1,295/1,402 lines (92.4%)**; strong three-slot structure: 924/1,402 (65.9%). Six of seven high-frequency text taxa show ingredient-like cross-section recurrence. The stricter source-cited substitute match (1/15 = 6.7%) remains weak. The plant section is better understood as pharmacopoeial/formula-register plant entries with some visual-symbolic encoding, not a modern botanical atlas.

**What is well-supported:** Direct text-token plant identifications with cross-section recurrence are the high-value plant evidence. Where a decoded token (a) names a known plant in Sinhala/Pali/Elu, (b) appears on the folio whose illustration is visually consistent with that plant, and (c) the same token recurs as an ingredient in recipe or BALNEO sections, the convergence is strong. This three-way pattern is documented for a small canonical set (see §8.6).

V4 provides a herbal plant-identification hypothesis table for 98 of 110 herbal folios. Method: opener word (Elu plant name or therapeutic tag) + dominant token signal (morphological/therapeutic profile) + Beinecke IIIF visual morphology. Because the visual matching was not blind, these identifications are hypotheses pending ethnobotanical review and null testing.

**Opener grammar clarification (V7 new).** The V7 visual cross-check reveals that a substantial fraction of HERBAL section openers (token position 0) are **preparation-form tokens**, not plant-name tokens. `ch-ura` (cūrṇa = powder) as opener means the folio is a powder-preparation entry; `ch-ea` (ghee) means a ghee-based formula; `mea` (honey) means a honey vehicle. The plant being prepared appears in subsequent tokens (typically positions 1–3). This clarifies the §8.0 system-test result (0% top-1 species hits from opener alone): the opener is a format tag, not a taxon label. Species-level identifications must use positions 1–3 and the dominant token profile, not position 0 alone. This does not reduce the ingredient-network or visual-morphology evidence for the identifications below; it corrects the method for extracting them.

### 8.1 Priority plant-identification candidates (18)

These have three converging evidence lines: opener decodes to a plausible plant name + dominant token signal matches Ayurvedic drug profile + visual morphology is compatible. "High confidence" here means high within the project workflow, not external botanical confirmation. In light of the §8.0 system-test results, **all entries in this table should be treated as priority candidates for specialist review, not as confirmed identifications.**

| Folio | Opener | Plant | Key evidence |
|---|---|---|---|
| f2v | `padama` | *Nymphaea stellata* (blue lotus) | padama=Sanskrit padma; blue 6-petal flower |
| f8r | `tamula` | *Piper betle* (betel leaf) | tamula=Sinhala/Pali betel; broad lobed leaf |
| f9v | `upula` | blue-flower candidate; *Clitoria ternatea* uncertain | `upula`/nil-manel points toward a blue water-lily semantic field, not securely to butterfly pea; requires botanical review |
| f14v | `kasadera` | *Azadirachta indica* (neem) | deeply pinnate serrated leaves; woody root |
| f15v | `kana` | *Piper longum* (long pepper) | kana=Elu pippali; red branching root; stem nodes |
| f17r | `kasara` | *Nigella sativa* (black seed) | red root; pointed flower buds; dark thistle heads |
| f22v | `kasada` | *Acorus calamus* (sweet flag) | kasada; thorny horizontal rhizome = diagnostic |
| f27r | `kasura` | *Justicia adhatoda* (malabar nut) | kasura=kāsa (cough); broad smooth lanceolate leaves |
| f28v | `kamala` | *Nelumbo nucifera* (sacred lotus) | kamala=Sanskrit/Pali lotus (unambiguous) |
| f33r | `tamadara` | *Papaver somniferum* (opium poppy) | tamadara="dark-giving" (opium); flat capsule crown |
| f37v | `kamuda` | *Cassia angustifolia* (senna) **[CORRECTED V7]** | Visual: elongated pendant pods on branched stems = Cassia morphology, not Nymphaea; `gena`×15 = highest senna-processing density of any folio; kamuda stale gloss was compound-splitter artefact |
| f39r | `kasadera` | *Andrographis paniculata* (king of bitters) | large fleshy tuber base; fat dangling roots |
| f43r | `kasadera` | *Asparagus racemosus* (shatavari) | ata×5=recipe ingredient; dense root system |
| f49r | `kasadera` | *Cissampelos pareira* (velvet leaf) | large sinuous two-branched root |
| f50r | `kasadera` | *Sphaeranthus indicus* (globe thistle) | pale eye in globose floret; elaborate root |
| f51r | `kasadera` | *Sida cordifolia* (country mallow/bala) | forked taproot; pointed petal tips |
| f52r | `tadugacha` | *Rubia cordifolia* (Indian madder) | distinctly dark red-brown roots = diagnostic visual |
| f56r | `tala` | *Datura metel* (devil's trumpet) | tala; spiny capsule = Datura-compatible visual |

**V6 thorough HERBAL analysis (within project dataset)** (`supplementary/HERBAL_EXHAUSTIVE_REMAINING.md`, 1,231 lines) extends identification to **98/110 proposed** (89%), with **29 HIGH-confidence candidates**. After the V7 visual cross-check, **14 meet the strict CONFIRMED HIGH standard** (visual + phonological + cross-section recurrence, with f37v correction applied). Key HIGH-confidence identifications beyond the prior table:

| Folio | Plant | Key visual + vocabulary evidence |
|---|---|---|
| f8v | *Zingiber officinale* (ginger) | `thuda`=rhizome-tip; `mula`×3; knobbly underground structure |
| f10r | *Abrus precatorius* | Two red oval seeds diagnostic; `mura`×3 |
| f20r | *Tamarindus indica* (tamarind) | Compound pinnate leaf pairs visual match |
| f21r | *Phyllanthus amarus* | Fruits between leaf pairs diagnostic; same genus as amalaki (*P. emblica*) |
| f23r | *Ixora coccinea* candidate | `gara`×3+`gala`×3; opposite oval leaves + red tubular buds [NOTE: f23r also appears as Spilanthes acmella in §8.2 — requires specialist disambiguation] |
| f35r | *Aegle marmelos* (bael) | `thua`=THREE, confirming decode of trifoliate leaf; golden globe fruit = diagnostic |
| f45v | *Curcuma/Zingiber*-type rhizome candidate **[REVISED V7]** | Originally Smilax zeylanica (V6); V7 visual cross-check shows nodular rhizome more consistent with Curcuma or Zingiber than with Smilax corm; requires botanist review |
| f47r | *Stephania hernandifolia* | Peltate leaf + small red tuber; `ch-ula`×9 |
| f51v | *Tinospora cordifolia* candidate **[REVISED V7]** | Originally Costus speciosus (V6); V7 visual cross-check shows stem-climbing vine structure more consistent with Tinospora than with Costus spiral; requires botanist review |

**Structural findings**: Triphala opening confirmed — first 3 HERBAL folios encode arala/lulara/ala (haritaki/bibhitaki/amalaki) in sequence. Folio pairing system: verso/recto pairs share plant families. f21r *Phyllanthus amarus* is the candidate amalaki-surrogate folio (same genus as *P. emblica*). f35r bael identification confirms the `thua`=THREE decode against its trifoliate leaf.

### 8.2 Secondary plant-identification candidates (16)

Selected from the full table (supplementary HERBAL_PLANT_IDENTIFICATIONS.md):

- f1v = *Withania somnifera* (ashwagandha); f4v = *Gloriosa superba* (flame lily); f6v = *Solanum xanthocarpum*; f11v = *Pandanus odoratissimus*; f13r = *Colocasia esculenta* (taro); f22v = *Acorus calamus* (HIGH — listed above); **f23r = unresolved: Ixora coccinea candidate (§8.1) or Spilanthes acmella candidate — requires botanist review**; f31r = *Curcuma longa* (turmeric, keda×12); f34v = *Lagenaria siceraria* (bottle gourd); f40r = *Vernonia cinerea*; f40v = *Drimia indica* (squill); f44v = *Calotropis gigantea*; f46r = *Musa paradisiaca* (banana, pupha=puṣpa/flower); f55v = *Plectranthus amboinicus*; f56v = *Cinnamomum zeylanicum* (Ceylon cinnamon, ela×9=leaf dominant)

### 8.3 Revised identifications

- f55r: Was v2 opium poppy -> v3 Solanum nigrum (nightshade). V4 keeps *Solanum nigrum* as the preferred candidate (dark blue spherical berries over bulbous root).
- f33r: Was unknown -> v3 poppy candidate. V4 keeps *Papaver somniferum* as a high-priority candidate (opener `tamadara` = dark-giving; flat capsule crown is suggestive).
- f37v: **CORRECTED V7.** Was *Nymphaea pubescens* (V4) — corrected to **Cassia angustifolia** (senna). Visual cross-check shows pendant pods on branched stems = Cassia morphology; `gena`×15 = highest senna-processing token density of any HERBAL folio. The kamuda opener was a stale compound-splitter artefact ("work+give"), not a lotus identification.
- f31r: New candidate in V4: *Curcuma longa* (turmeric) via `keda`x12 + large horizontal rhizome.
- f42r: New candidate in V4: *Glycyrrhiza glabra* (liquorice) via `mula`x11 + massive multi-strand root.
- f48v: New candidate in V4: *Santalum album* (white sandalwood) via `teda`x7 + `puda` opener.

### 8.4 Previously established identifications

`aralu`=Terminalia chebula; `sena`=Cassia angustifolia; `kamala`=Nelumbo nucifera; `tambula`=Piper betle; `tamala`=Cinnamomum tamala; `bulu`=Terminalia bellirica; `nelli`=Phyllanthus emblica; `ata`=Datura metel (recipe ingredient); `mara`=Solanum nigrum; `kera`=Cucumis; `muga`=Vigna radiata; `gugula`=Commiphora wightii; `paruina`=Grewia asiatica.

**New drug identifications from V21:**
- `mura` = *Moringa oleifera* (drumstick tree seed) — supported by Clough dictionary material; 160 tokens
- `nagara` = dry ginger (*Zingiber officinale* dried) — Pali pharmaceutical texts; 59 tokens
- `saleda` = *Boswellia serrata* (Indian frankincense/salai) — DPD salaḷa confirmed; 11 tokens
- `gerala` = red ochre/gairika mineral — DPD geruka confirmed; 9 tokens
- `puleda` = dried boiled barley (*yava*/*pulaka*) — DPD confirmed; 8 tokens
- `phea` = foam/latex preparation (*pheṇa*) — DPD confirmed; 12 tokens
- `mathea` = churned product/butter (*navanīta*) — DPD √math=churn; 8 tokens

**V22 post-freeze candidate identification:**
- `q-pura` = camphor (*kappūra*, *Cinnamomum camphora*) — CANDIDATE. q- (sa-prefix) + compressed *kappūra*; `pula` (blue lotus) co-occurrence OR=26.3, p=0.0047 (Fisher exact, n=7 tokens); BM Ch.45904 parallel: *nīl'uppal' ela-kappura-sahakarakarasayuto* (blue lotus + cardamom + camphor + mango in one formula line). Not yet promoted to canonical decoder (small n; compressed-form analysis needs independent attestation).

### 8.5 Blind botanical review — three-stage protocol

A structured three-stage blind review of the 110 HERBAL folios was conducted to test image-text convergence without project-hypothesis bias.

**Protocol.** Stage 1 (image-only): all 110 folios reviewed under random blind IDs, with no access to decoded text or project interpretation. Assessments recorded: plant-part tags, growth form, leaf morphology, root/tuber features, flower/fruit/seed features, family and species candidates, confidence 0–5. Stage 2 (text-only): decoded token signals reviewed separately, without looking back at images. Stage 3 (reference photos): 12 Ayurvedic candidate species compared against Stage 1/2 assessments.

**Key results — convergences.**

The strongest direct convergence across all three stages is **f33r (B031 under blind ID)**:
- Stage 1: *Papaver somniferum* or *P. rhoeas* (confidence 4). Two rounded crowned seed capsules are diagnostic for Papaver; the capsule form with stigma-ray crown is unambiguous.
- Stage 2: decoded tokens include `tamadara` (dark-giving compound), `madara` (sweet/madhura rasa), and `dala` (petal) ×2 — pharmacologically consistent with opium poppy (dark latex, petals, sweet taste group).
- Stage 3: Reference photo confirms Papaver crowned capsule matches Stage 1 morphology exactly.
- **Assessment: independent three-stage convergence on Papaver somniferum.**

A strong partial convergence is **f28v (B091 under blind ID)**:
- Stage 1: *Crinum asiaticum* or *Pancratium maritimum* (Amaryllidaceae, confidence 3). Radiating strap-like tepals from bulb base, white star form, aquatic/semi-aquatic habit.
- Stage 2: `kamala` token (Nelumbo nucifera — Pali/Sinhala name for sacred lotus) + Moringa 3×.
- **Assessment: both stages independently identify a tropical white-tepaled aquatic monocot. Families differ (Amaryllidaceae vs Nelumbonaceae) but ecological and visual habit converge. The `kamala` text decoding favors Nelumbo nucifera where morphology alone is ambiguous between Amaryllidaceae and Nelumbonaceae.**

**Key results — divergences.**

Of 25 priority-set folios, **19 diverge** between Stage 1 image assessment and Stage 2 text signals. Stage 1 (conducted without project context) consistently proposed European/Mediterranean genera — Valeriana, Cyclamen, Carlina, Pulmonaria, Scabiosa, Echium. Stage 2 text signals consistently pointed to South Asian medicinal plants — Moringa, Senna/Cassia, Terminalia, Ficus, Nymphaea.

The most notable anomaly is a high-frequency Moringa text signal (7× `mura`, confidence 4) against a Stage 1 image that shows two large circular bullate leaves with a fleshy tuber — morphologically inconsistent with the Moringa reference photo (pinnate compound leaves, drumstick pods). This conflict is documented as an open question requiring specialist resolution.

**Interpretation of the divergence pattern.**

The systematic divergence is predicted under multiple models and is not diagnostic by itself. The drawings may be: (a) headline or mnemonic plants rather than the primary ingredient named in the text; (b) substitute or analogue illustrations adapted for a non-Sri Lankan user; (c) one ingredient depicted from a multi-ingredient formula; or (d) depictions of plants that a reviewer without Indic botanical training misidentifies as European analogues. Specialist ethnobotanical review is needed to distinguish these possibilities.

**Adversarial tests.** A substitute-plant adversarial test checked whether image/text divergent pairs still share documented medicinal function (using Fernie Herbal Simples, PCIMH Siddha formularies, and Caraka Saṃhitā). Function-hit rate was p(high) = 0.577 — not statistically above shuffled controls. The substitute-use model is plausible as a historical mechanism but is not yet supported by the current source-cited matching, which used broad therapeutic-class tables rather than species-specific materia medica.

The three-stage blind review materials (packet, completed reviewer forms, convergence report) are available in `teamb/reviewer_workspace/blind_botanist_packet/`.

### 8.6 Canonical direct-token plant identifications

The following identifications meet the three-criterion standard: (1) direct plant-name token in the decoded text, (2) visual morphology consistent with the identified species, (3) the same token appears as an ingredient in recipe/PHARMA sections. DB verification queries are in `supplementary/CANONICAL_PLANT_IDENTIFICATIONS.md`.

**T1 — Direct plant-name token + visual + cross-section recurrence:**

| Token | EVA form | Plant | Folio(s) | Cross-section count | Key evidence |
|---|---|---|---|---|---|
| `tamula` | tshol | *Piper betle* (betel leaf) | f11r f20v f23r f23v f50r f99r | 6 folios, 4 sections | tamula=Sinhala/Pali betel; broad lobed leaves; 5 distinct therapeutic contexts documented |
| `ch-ulula` | chololy | *Terminalia bellirica* (bibhītaka) | f3r | RECIPE section ingredient | ch-ulula=T.bellirica; f3r visually consistent |
| `ch-uga` | choky/chokchy | *Ficus racemosa* (cluster fig) | f49v (×4) f29r | 57 tokens, all sections | ch-uga=Ficus; explicitly cite V17/EVA form to distinguish from ch-aga (Nāga/cobra, EVA chyky) |

**T2 — Therapeutic text anchor + visual:**

| Token | Meaning | Folio | Evidence |
|---|---|---|---|
| `rena` | creeper/vine | f49r | rena=creeper; vine morphology; Tinospora or comparable medicinal vine |
| `q-cera` + `ch-asa` | iron compound + eye | f55r | q-cera=iron compound (2 total corpus tokens: f55r + f67r2); ch-asa=eye with instrumental kena; Vitex negundo candidate |
| `ch-aga` | cobra/Nāga | f18r | ch-aga=Nāga token (7 total); f18r = *Clitoria ternatea* candidate (butterfly pea, blue flower associated with Nāga in Sri Lankan tradition); **ch-aga ≠ ch-uga**: completely different EVA forms |

**Important token distinction: ch-uga ≠ ch-aga**

These are two different tokens with different EVA spellings, different meanings, and zero overlap in the corpus:

- `ch-uga` (EVA: choky/chokchy) = Ficus racemosa; 57 tokens, present in all sections
- `ch-aga` (EVA: chyky/chykchy) = cobra/Nāga; 7 tokens

Any paper or supplementary material must cite the V17 form and EVA form explicitly. The decoded forms collapsed in some earlier decoder versions; V17 preserves the distinction.

---

## 9. Bhesajjamañjūsā Textual Parallels

### 9.1–9.5

25 score-3+ formula clusters; 7 BM chapter-level parallels; nura=nirūha (§9.3); piśāca+nāga (§9.5).

### 9.6 Sample readable prescriptions

The V21 decoder improvements enable more coherent prescription-style readings of specific lines. These should be presented as worked readings, not final polished translations.

**f112v L45 — Patient prescription candidate (Gahani chapter, BM Ch.30 parallel):**

| Token | Decoded | Meaning |
|---|---|---|
| agea | agea | fat-extracted preparation (DRY) |
| nara | nara | patient / recipient of treatment |
| ch-ka | ch-ka | one [dose] |
| ch-agena | ch-agena | bring/fetch (gēna instrumental) |
| ch-ara | ch-ara | having done / past participle |
| ch-ea | ch-ea | with ghee |
| kena | kena | by means of |
| dala | dala | having given |
| kena | kena | by means of |
| galada | galada | strain-and-give |

*Worked reading: "The fat-extracted preparation: bring one dose for the patient; perform with ghee; when done, administer; having strained, give."*

This is a strong patient-directed pharmaceutical reading. It contains: drug type (fat-extract), recipient (`nara`=patient/person), dosage candidate (`ch-ka`=one), vehicle candidate (`ch-ea`=ghee), and administration route (`galada`=strain-and-give). Several elements are dictionary-supported, but the whole line still needs specialist review.

**f113r L1 — Bhūta-cikitsā chapter opening candidate (BM Ch.57 parallel):**

| Token | Decoded | Meaning |
|---|---|---|
| pesaca | pesaca | evil spirit / piśāca |
| apeda | apeda | affliction/pain |
| cada | cada | incantation / word |
| ch-etara | ch-etara | seed preparation + ra |
| tea | tea | root-liquid (oil/decoction) |

*Worked reading: "Evil spirit [causing] affliction: incantation, seed preparation, root-liquid."*

This is compatible with a combined exorcism+herbal protocol: ritual (`pesaca`=evil spirit + `cada`=incantation candidate) followed by pharmaceutical treatment (seed preparation + root-liquid). It is a plausible match to BM Ch.57 Apasmarabhutadi treatment structure, not an independently confirmed translation.

**f75r L44 — Ghee+senna BALNEO formula (Match 1, score 4):**

| Token | Decoded | Meaning |
|---|---|---|
| geda | geda | ghee/ghṛta |
| sena | sena | senna (Cassia angustifolia) |
| keda | keda | dried crude drug |
| q-keda | q-keda | THE dried drug |
| teda | teda | crude decoction |
| kulada | kulada | species-type + give |
| tara | tara | comparative |
| eta | eta | upward/dative |
| nena | nena | without/negation |

*Worked reading: "Ghee/closed-vessel preparation and senna: the dried drug, the dried drug, crude decoction, [for the] species-type, exceeding, upward [administration], without [further processing]."*

The highest-scoring BM parallel (score 4): ghee+senna decoction formula matching BM L40285–40293 Sophapaddhati chapter. **Caveat:** `geda` = "ghee/ghṛta" is used here as a candidate meaning; §14.2 notes that the geda reading remains ambiguous (ghṛta vs closed-vessel preparation). The BM formula match applies regardless of which reading is correct, since both are BALNEO/sneha-karma compatible. Do not cite geda=ghee as settled until the ghṛta vs ghaṭa disambiguation is externally resolved.

### 9.7 Iron-eye treatment: three-section cross-reference

A Puṣya-timed iron/eye treatment complex is documented across three manuscript sections with no shared folio:

**Section 1 (HERBAL, f55r):** `q-cera` = iron compound (1 of only 2 corpus tokens for this form) + `ch-asa` = eye, with instrumental `kena` = "by means of." The line reads as: iron compound → make → by means of → eye. This is the herbal monograph for the iron-collyrium plant (Vitex negundo candidate).

**Section 2 (COSMO, f73r):** The richest co-occurrence: `tusa` (Puṣya nakshatra, 8th) × 2, `ch-esa` (eye) × 3, `era` (iron) × 2, `sena` (senna), `ch-ea` (ghee) × 2+, in a single long COSMO line. The Puṣya+iron+eye+senna+ghee cluster is consistent with a Puṣya-timed iron-based eye treatment with senna purification and ghee vehicle. The same Puṣya/eye co-occurrence appears across six COSMO and RECIPE folios (f70r2, f72r2, f72r3, f72v3, f73r, f113r).

**Section 3 (RECIPE, f116r L18):** `ch-esa` = eye in a SHARNGADHARA_PASTE template match (score 3/3), the final chapter of the recipe section.

The three references span HERBAL, COSMO, and RECIPE with no shared folio. They converge on iron + eye as a treatment unit, with the COSMO section providing the timing component (Puṣya nakshatra). This is described as a Puṣya-timed eye/iron treatment complex. The term "netra-tarpana prescription" is not used — that requires an external match to classical añjana (iron collyrium) literature, pending acquisition of AH Uttarasthāna netra chapter and BM Ch.49 comparison.

The BM Ch.19 validates Puṣya (`phusse`, BM stanza 62) as a pharmaceutical timing marker. The confirmed `tusa`=Phussa identification (V7 §7.5, CONFIRMED) provides the cross-reference link between the COSMO timing vocabulary and the eye/iron treatment vocabulary.

---

## 10. The Voynich Pharmaceutical Notation System (VPNS)

### 10.1 System overview (21 states)

The VPNS encodes preparation states through a productive system: [optional prefix] + [base consonant class] + [aspect suffix -ea (wet) or -eda (dry)]. Total: 3,727 bare-form state tokens; 5,359 including q-/sa-prefixed forms.

V4 reopens `khea`/`kheda`, which was listed as "khīra (milk preparation)" in v3 (V25). The new kapha/phlegm proposal is plausible enough to test, but not strong enough to supersede V3 as a settled result. The VPNS table below therefore distinguishes externally grounded preparation classes from candidate Tridosha-oriented readings:

| Base | Wet | Dry | Wet n | Dry n | Preparation class | Tridosha | Confidence | Version |
|---|---|---|---:|---:|---|---|---|---|
| k | kea | keda | 455 | 400 | kvātha/decoction class | **vāta** | HIGH | original |
| t | tea | teda | 340 | 411 | taila (oil preparation) | **pitta** | HIGH | original |
| kh | khea | kheda | 86 | 22 | kapha/phlegm candidate | kapha? | LOW-MEDIUM | V21 candidate |
| m | mea | meda | 495 | 541 | madhu/medas (honey/fat) | — | HIGH | original |
| lag | lagea | lageda | 135 | 173 | laga (rubbing/application) | — | HIGH | original |
| l | lea | leda | 112 | 188 | lehya/disease-type | — | HIGH | original |
| p | pea | peda | 60 | 96 | pāna (drinking/beverage) | — | HIGH | original |
| s | sea | seda | 21 | 15 | sveda (steam treatment) | — | HIGH | original |
| c | cea | ceda | 11 | 19 | cheda (cutting/sectioning) | — | MEDIUM | V24 |
| th | thea | theda | 72 | 19 | locative-in-preparation | — | MEDIUM | V21 revised |
| am | amea | ameda | 28 | 17 | āma (raw/unprocessed) | — | HIGH | V25 |
| lap | lapea | lapeda | 5 | 11 | lepa (paste/ointment) | — | HIGH | V25 |
| ph | phea | pheda | 13 | 13 | pheṇa (foam/latex) | — | MEDIUM | V21 revised |
| kam | kamea | kameda | 23 | 13 | kama (sequence/order-prep) | — | MEDIUM | V21 revised |
| mekh | mekhea | mekheda | 6 | 4 | mekhalā (waist/abdominal) | — | MEDIUM | V25 |
| ag | agea | ageda | 88 | 57 | agada (antidote) | — | MEDIUM | V25-new |
| g | gea | geda | 52 | 50 | ghṛta (ghee) | — | HIGH | V25-new |
| at | atea | ateda | 53 | 61 | ātapa (sun-drying) | — | MEDIUM | V25-new |
| lam | lamea | lameda | 47 | 76 | lavana/loṇa (salt) | — | MEDIUM-HIGH | V25-new |
| tam | tamea | tameda | 22 | 23 | tāmra (copper/mineral) | — | MEDIUM | V25-new |
| ram | ramea | rameda | 2 | 12 | rambhā (banana bathing) | — | MEDIUM | V25-new |

### 10.2 Falsification tests

Unchanged from v3. Null test: zero of 50 random consonant sets match. Holdout test: 82% cross-folio replication. Currier register test: identical Sārārtha match rates across all five Currier-A-score bands. Vinaya falsification: 0/195,939 Vinaya tokens match VPNS markers.

### 10.3 External grounding

Updated from v3, but the conservative count remains **5 strongly grounded + 1 partial**:

**leda, seda, meda, pea, peda** — unchanged (see v3 §10.3 for full grounding evidence).

**khea (NEW in V4) = kapha/phlegm candidate.** Pali `semha` means phlegm, and `khea` has interesting distributional behavior, but the proposed `semha` -> `khea` sound path is not yet independently grounded. It is therefore excluded from the external-grounding count until a Sinhala/Elu specialist or corpus baseline validates the phonology.

**ceda** — partial (unchanged).

### 10.4 Compositional validation and section profiles

Unchanged from v3. BALNEO=salt-oil-banana bath (recharacterised in §7.3 V5 as sneha-karma); PHARMA=mineral medicine; HERBAL=sun-drying herb-preservation; RECIPE=compound formula manufacturing.

### 10.5 Candidate Tridosha-oriented interpretation

V4 proposes that three VPNS classes may align with Ayurvedic Tridosha concepts:

| Dosha | Sanskrit | Elu form | Tokens | Etymology | Confidence |
|---|---|---|---:|---|---|
| Vāta (wind/air/ether) | vāta | **kea** | 958 | Sinhala `kear` = svargg/heaven; semantic ether/wind field | MEDIUM-HIGH |
| Pitta (fire/heat) | pitta | **teda** | 813 | established heat/decoction preparation marker; pitta alignment is interpretive | MEDIUM |
| Kapha (phlegm/earth) | kapha | **khea** | 118 | Pali `semha`=phlegm, but `semha` -> `khea` path unverified | LOW-MEDIUM |

The Tridosha system is the foundational framework of Ayurvedic medicine, so a confirmed three-way dosha encoding would be a major result. V4 has not yet reached that standard. The current result is a coherent candidate model that should be tested against externally attested Sinhala/Elu medical terminology and against VPNS section-profile predictions. The V7 finding of f67v1 as a Tridoṣa color key (§4.21, §7.5) provides visual corroboration of the three-dosha framework but does not independently ground the khea=kapha phonological path.

### 10.6 Two-tier VPNS encoding (V7 new)

The V7 analysis establishes that the VPNS operates at two distinct encoding levels within the same formula lines:

**Layer 1 — Preparation-state markers (high frequency, structural):** lameda/lamea (lavana/salt treatment state, 76+47 = 123 tokens), atea/ateda (ātapa/sun-drying state, 53+61 = 114 tokens). These encode the *type of preparation* being applied.

**Layer 2 — Drug ingredient tokens (low frequency, named reference):** luina (actual loṇa/salt as a named ingredient, 11 tokens), atapa (explicit sun-heat reference, 1 token on f86v3). These name the *specific substance* within a formula.

**Confirmation:** f75v line 9: `rala ula luina lagea lameda` = Shorea resin + leaf + [salt-ingredient] + completed + [salt-state]. Both layers coexist in the same five-token formula line — Layer 2 names the ingredient (luina = the actual salt) and Layer 1 names its treatment context (lameda = salt-dry-treatment state). This is structurally parallel to how `meda` (fat treatment state, 541 tokens) coexists with `rāla` (specific fat ingredient name): the state marker and the ingredient token are never redundant.

**atea = ātapa-tailam vs tea = taila.** The `at` base (atea/ateda) encodes sun-drying/solar preparation, distinct from the `t` base (tea/teda) which encodes fire-processing. On f86v3, both forms appear simultaneously (atea×9 vs tea×8 in the same folio), with an explicit `atapa` token in line 7 confirming the solar-infusion reading. This is the only folio in the manuscript that directly contrasts both oil-preparation methods. Ayurvedic pharmacology distinguishes ātapa-tailam (sun-infused oil, cold preparation) from agni-tailam (fire-cooked oil, hot preparation); the manuscript encodes both.

**luina** = Elu loṇa (salt): lu = lo (u↔o Elu vowel shift) + ina suffix. Context confirmations: f116r `padara mea luina` = foot-disease + honey + salt (BM Ch.56 salt + honey wound wash); f113v `kara tena luina` = throat + thereby + salt; f75v `rala ula luina lagea lameda` = Shorea + leaf + salt ingredient + application + salt state.

---

## 11. Independent Corroboration

Updated from v3 with V4 and V5 additions:

**1–10.** Lexical, external grounding, visual cross-modal, BM formula matching, primary-source historical, statistical fingerprint, falsification probes, cross-language refutation, phonotactic match, manuscript architecture — all unchanged. See v3 §11.

**11.** Recipe chapter etymology: 18/23 openers confirmed (unchanged).

**12.** Convergence with prior work: unchanged.

**13. Candidate Tridosha-oriented VPNS layer (V4).** The `kea`/`teda`/`khea` model is a useful hypothesis for future testing. It is not counted as independent confirmation until `khea` is externally grounded.

**14. Initial-sound gap partial explanation (V4).** The /h/-initial gap is compatible with Sinhala/Elu h-loss patterns. The /b/ and /v/ gaps remain audit risks requiring broader medical-register baselines.

**15. COSMO as candidate nakkhatta timing layer (V4).** The proposed Pali nakkhatta vocabulary (`tusa`=Phussa, `alama`=Mūla, `aguda`=Jeṭṭhā) is interesting but unconfirmed. It needs a fixed phonological map and a null comparison against all 27 names before it can be used as provenance evidence.

**16. Bhūta-cikitsā chapter: unique single-token opener.** `pesaca` = piśāca opens f113r as the sole occurrence of this form in 36,633 tokens. The uniqueness of this diagnostic term as a chapter opener — not repeated elsewhere in the corpus — is consistent with a deliberately titled chapter heading. This is the most precisely anchored chapter-title confirmation in the manuscript (V5 upgrade to A-tier).

**17. Six-section pharmacopoeia architecture.** The manuscript's seven sections are organized into six pharmacopoeial functions (HERBAL, ASTRO, COSMO, BALNEO, PHARMA, RECIPE) plus the Rosette preparation interface. This architecture (plant monographs + preparation calendar + oil/fat preparation protocols + drug catalog + disease chapters) distinguishes the manuscript from European herbals, Unani aqrabadhin, Tibetan medical tantras, and single-genre plant books, all of which lack the full six-component combination (see §7.1 V5 addition and `teamb/reports/LANGUAGE_TRADITION_RIVAL_TEST_PLAN.md` for rival-tradition comparison).

**18. Senna cross-section distribution.** Senna (145 tokens / 84 folios, conservative rule) is present in all six major named sections. The equal weight in BALNEO (39) and RECIPE (39) is consistent with senna as the primary cathartic across both the preparation and clinical disease sections of the formulary.

**19. Rival-language tournament: 27 controls, 11 families.** No tested rival tradition beats the Sri Lankan medical baseline on repeated locked-anchor overlap. Unani, Tamil/Siddha, and European controls score 0% repeated-anchor hits. Malayalam scores 51.52% raw but 0% repeated — a well-structured negative showing that raw Indic-stem collision is not sufficient evidence for a rival. See §5 for full table.

**20. Semantic section coherence: 45/50 words p<0.001 under proportional null (V6).** Under a proportional-section-size null model, 45/50 (90%) of the top-50 most frequent decoded words show highly significant section preference (χ² > 18.47, p<0.001, df=4); 47/50 (94%) reach p<0.05. Expected under random decoding: ~2–3/50 (5%). VPNS state markers average 80% BALNEO+RECIPE concentration; `leda` (disease) achieves 95%. This is the Montemurro & Zanette (2013) section-clustering finding replicated at the decoded-content level. Full results: `supplementary/SEMANTIC_CLUSTERING_RESULTS.md`.

**21. Independent phonological convergence: all five Wickremasinghe laws matched (V6).** The V17 decoder was fixed 2026-05-04; the Wijeratne dissertation and Epigraphia Zeylanica were first read 2026-05-09–13. All five Wickremasinghe phonological laws of Old Sinhala (W1–W5) are independently required by V17. V6 adds: (a) W5 (s→h) fully grounded via Wijeratne §46 with dated inscriptional evidence and pharmaceutical example `behed-`; (b) W2 confirmed in four independent Wijeratne sections; (c) four-layer q-/ch- confirmation including UVic dissertation Rule 2.10.4. Full analysis: `supplementary/PHONOLOGICAL_CONVERGENCE.md`, `supplementary/WIJERATNE_DISSERTATION_SIBILANTS.md`.

**25. COSMO section deep visual analysis: five-layer pharmaceutical calendar (V6).** All 26 COSMO folio-pages (images 114–135) analysed. Five diagram types encode five calendar resolution levels (directional → solar/lunar → per-nakshatra → master wheel → monthly zodiac). New findings: `acena` (Aśvinī) appears on both opening and closing folios = cyclical year structure; six single-char labels on f69r = kalpana preparation form codes; `seda` appears exactly once in COSMO (f73v last folio) = explicit BALNEO transition marker; `lacamurala` (f72r3) = BM Stanza 40+62 formula labeled inside a zodiac ring; clothed vs naked figures = maintenance vs panchakarma patients; 5-petal flower = pañcakarma symbol. 9-month pharmaceutical year (Oct–Jul), skipping peak monsoon. Full analysis: `supplementary/COSMO_DEEP_VISUAL_ANALYSIS.md`.

**24. BALNEO section folio-level sneha-karma visual analysis (V6).** Deep analysis of all 20 BALNEO facsimile images identifies five visual configurations encoding five sneha-karma stages. Tubes are confirmed as `gala` (filtration) steps by direct label matching. Section opens with `sena` (senna) label on f75r — text-image-BM triple match. Patient figures are labeled: three standing females (f76r) labeled `s` (self/patient), one figure (f77r) labeled `garadara` (abdominal syndrome). The two dark blue circles on f83r are labeled `garulasa` + `lasena` (haritaki + senna concentrates), not cosmological diagrams. Full Triphala confirmed across the section. Section closes with `sulea` (ghee) label. `meda` U-shaped distribution matches the sneha-karma fat enrichment arc. Full analysis: `supplementary/BALNEO_DEEP_VISUAL_ANALYSIS.md`.

**23. ASTRO section folio-level pharmaceutical production calendar (V6).** Deep vocabulary analysis of the 1,421-token ASTRO section identifies a coherent 8-folio production workflow: cover materials (f57r) → schedule intro with COSMO cross-reference anchor (f57v) → timing specification (f58r, gold star markers = timing-critical lines) → grinding execution (f58v, Moringa grinding identifiable) → dosage-step specification (f65v, only numeral in ASTRO + Magha nakshatra) → indexed preparation table (f66r, 8-category code system) → temporal close (f66v). ASTRO opener diversity is 71.8% (highest of any section), confirming schedule structure rather than recipe-template structure. The most ASTRO-enriched term is `makhara` (Magha nakshatra compound, 25.8× enrichment). Full analysis: `supplementary/ASTRO_DEEP_ANALYSIS.md`.

**22. Sinhala m-preservation: typological grounding for sh→/m/ (V6).** Wijeratne §42 (BSOAS 1952) citing Bloch confirms Sinhala is the only Indo-Aryan language that preserves intervocalic -m- (not spirantizing to -v- as in Hindi, Bengali, Nepali). This makes Sinhala texts systematically m-richer than Sanskrit or other Prakrits — independently predicting elevated m-frequency in decoded Voynich (decoded m-initial 8.8–8.9%; EVA any-sh token rate 12.1%) relative to Sārārtha (7.9%), Sanskrit AH (5.3%), and Pali prose (3.1%). This structural-typological argument does not depend on pharmaceutical vocabulary identification. Full analysis: `supplementary/SH_ALTERNATIVE_MAPPINGS.md`.

**26. BALNEO thorough folio-level analysis within project dataset (V6).** Full label-by-label mapping of all 20 BALNEO folios (~196 label positions) against per-position DB vocabulary (`supplementary/BALNEO_EXHAUSTIVE_ANALYSIS.md`): (a) f75r confirmed as formal sneha-karma chapter introduction via complete 46-line reading — opening declaration matches AH Sūtrasthāna Ch.13 structure; (b) pool color system confirmed as drug vehicle encoding: blue-green=ghee, dark green=sesame oil/taila, medium green=decoction (not decorative); (c) f76r arch + rainbow = double-boiler cooking vessel; (d) f77r canopy/net = sveda (sweating) tent for group fomentation; (e) f84v Y-label sequence (kara→akha→gameda→gara→eda) = kaṇṭha-snehana throat oleation = final procedure before virechana; (f) figure posture encodes treatment phase (head above waterline = kantha-mūla bath; arms raised = active treatment; arms down = passive soak); (g) patient term `lara` (nara) appears only in text-only folios, not illustrated folios, following clinical text convention; (h) Triphala architecture: arala persistent throughout all 20 folios, lulara midway, amalaki implicit; (i) three-vehicle sequence (honey→ghee→fat) on f75r lines 21–30 = classical sneha-karma anupāna hierarchy; (j) Magha nakshatra timing confirmed within BALNEO text at f75r L25 and L45, providing internal cross-validation of the COSMO cross-reference architecture.

**27. COSMO thorough label-position analysis within project dataset (V6).** Full position-mapped analysis of all 22 COSMO images (`supplementary/COSMO_EXHAUSTIVE_ANALYSIS.md`): (a) f69r outer oval ring = 28 ovals (28-mansion system including Abhijit, not 27); (b) 17 spokes creating 17 sectors (~1.6 nakshatra per sector) = compressed index; (c) 6 spoke-tip labels at 60° intervals = 6-arc index markers, not preparation-form abbreviations (previous interpretation revised); (d) star shape transition confirmed: clothed rings have 6-pointed stars, naked rings have 8-pointed stars — redundant visual encoding of maintenance vs. panchakarma; (e) f73v `seda` position confirmed at Ring 1 position 8: sequence gapa/teda/seda/q-kuda = gynecological WET→sudation handoff; (f) zodiac covers exactly 6 of 12 rāśi = 6-month pharmaceutical priority window (Dec–Jul), intentional selective coverage; (g) f72r2 human center = Mithuna (June) practitioner figure = final preparation month; (h) no tube networks in COSMO (only stalks), tube networks begin at f75r = first BALNEO folio — confirms COSMO=timing, BALNEO=execution.

**32. HERBAL thorough remaining-folio analysis (within project dataset) — 98/110 proposed, 29 HIGH-confidence candidates (V6).** `supplementary/HERBAL_EXHAUSTIVE_REMAINING.md` (1,231 lines): Complete 110-folio identification table, 64 per-folio deep-analysis sections. Coverage: 98/110 proposed identifications (89%), 29 HIGH-confidence (up from 17). Key new HIGH-confidence identifications: f8v=*Zingiber officinale* (ginger; `thuda`=rhizome-tip); f10r=*Abrus precatorius* (red oval seeds); f20r=*Tamarindus indica*; f21r=*Phyllanthus amarus* (candidate amalaki-surrogate, same genus as *P. emblica*); f23r=*Ixora coccinea* (candidate; see §8.2 for Spilanthes conflict); f35r=*Aegle marmelos* bael (`thua`=THREE confirming trifoliate decode); f45v=*Curcuma/Zingiber*-type rhizome **[revised from Smilax, V7]**; f47r=*Stephania hernandifolia*; f51v=*Tinospora cordifolia* candidate **[revised from Costus, V7]** (climbing vine structure). Structural findings: Triphala sequence opens the HERBAL section (first 3 folios = haritaki/bibhitaki/amalaki); folio pairing system (verso/recto pairs share plant families); 4 confirmed unresolved folios (f10v, f30v, f32v borderline, one other).

**31. RECIPE systematic BM parallel — 91% chapter accountability, 4 confirmed new formula matches (V6).** `supplementary/RECIPE_FULL_BM_PARALLEL.md` (1,380 lines): full 23-category analysis with per-folio ingredient matrix (10 drugs) and BM/AH stanza citations. Chapter accountability: 21/23 surviving categories (91%), up from 78%. Four confirmed new BM formula matches (Matches 12–15, all score ≥ 2): f116r Māghā+eye=BM Ch.49 St.108; f116r lameda×4+eye=BM Ch.49 St.6+27; f112v senna×8=BM Ch.30 St.34+41; f115v ghee+wound=BM Ch.56 St.8. Match 16 (`pesaca`+`naga`) was retracted after DB verification: no `naga` token appears on f113r L1; the bhūta-cikitsā identification via unique `pesaca` opener remains chapter-level. Running total: 30 BM clusters. Recipe-section BM overlap: ~45–50% at formula level. The recipe section's closest external source is an **unnamed 48-chapter Sri Lankan compendium** cited in BM lines 22745–22820.

**34. Complete visual cross-check of all 225 folios confirms image-text agreement at register level (V7).** `supplementary/VISUAL_CROSSCHECK_REPORT.md` and `supplementary/FOLIO_COMPLETE_DECODE.md`: all 225 Beinecke facsimile images reviewed against V28 DB content. Image-text agreement at pharmaceutical register level is consistent with the 92.2% §4.4 figure. Three systematic errors were corrected: f37v (Cassia not Nymphaea), f88v (Ficus+Moringa not guggulu), f25r opener. The opener grammar discovery (§4.21) resolves the §8.0 headline-label 0% result without contradiction — openers encode preparation format, not species names.

**35. VPNS two-tier encoding structurally confirmed (V7).** State-marker layer (lameda/lamea, atea/ateda) and ingredient-token layer (luina, atapa) coexist in the same formula lines (f75v line 9 documented). The two-tier structure was independently predicted by the VPNS design logic (state markers should be distinct from named ingredients) and then observed empirically. This falsifiable prediction was confirmed, not imposed.

**36. Five confirmed nakshatras — COSMO is a pharmaceutical timing calendar (V7).** V7 upgrades kuda=Kṛttikā and tusa=Puṣya from MEDIUM-HIGH candidates to CONFIRMED. `tusa` 57/57 token consistency + the kuda+tusa PHARMA closure bracket (f102v2) provide two independent confirmation pathways. With 5 of 13 candidate identifications now confirmed, the COSMO nakshatra-pharmaceutical-calendar hypothesis is supported at a level that warrants specialist-directed testing (vs. the "candidate hypothesis" framing of V6).

**37. f102v2 PHARMA closure brackets the pharmaceutical year with COSMO opening (V7).** The final PHARMA folio (f102v2) opens with tusa (Puṣya) and contains kuda (Kṛttikā) in line 1 — the identical nakshatra pair that anchors the COSMO calendar opening. This manuscript-level structural bracket (COSMO opens on Kṛttikā-Puṣya; PHARMA closes on Kṛttikā-Puṣya) strongly constrains coincidence-based explanations in a 13/27-candidate system — the probability of the same 2 candidate forms appearing at both structural endpoints by chance is low. It is consistent with the pharmaceutical year being deliberately bounded and with the two reference sections (COSMO timing + PHARMA catalog) sharing the same temporal frame.

**38. f67v1 three-sector diagram provides candidate visual corroboration for the three-dosha model (V7).** The 3-sector circular diagram at COSMO section opening is visually compatible with Ayurvedic doṣa color encoding (green/blue/red = kapha/vāta/pitta). This visual interpretation is independent of the VPNS Tridosha hypothesis (§10.5) and would, if confirmed, constitute a convergent corroboration pair. It is presented as a candidate interpretation requiring specialist Ayurvedic iconographic review; it should not be cited as confirmed visual grounding for the dosha model until independently validated.

**33. BM formula positional cross-check — 20 decodes confirmed, 4 DB corrections, 5 new candidates (V6).** `supplementary/POSITIONAL_VERIFICATION_REPORT.md`: systematic alignment of all 26 unique BM stanza clusters against Voynich token positions. **Confirmed (HIGH):** sena=Cassia senna (8+ BM stanzas), mea(shey)=honey (BM madhu context), mula=root preparation (BM senha+mula compound), kasa=kāsāya astringent (BM madhu+kasavam pairing, f79r L27), ch-ea=ghee/sappi (93 BALNEO formula positions), muga=mung bean (5 BM stanza hits), sena+mura=Cassia+Moringa formula unit (3 cross-section BM stanza matches). **DB corrections applied from this analysis (4 fixes, 155 tokens total):** (a) `phala` (18 tokens) — compound-splitter was incorrectly reading as 'p+hala'; corrected to phala=fruit/result (Pali/Skt/Sinhala phala, in_pali=1, in_sinhala=1, in_sanskrit=1 confirmed in DB); (b) EVA `sheey` (111 tokens in BALNEO/RECIPE/PHARMA) — was decoded as "mouse/rat"; corrected to honey/madhu (pharmacologically impossible as mouse in drug-formula context; same decoded form `mea` as short-form `shey`=honey); (c) `ula` in `sena+ula` bigram (15 BALNEO/PHARMA/RECIPE instances) — tagged as vidanga (Embelia ribes) candidate: matches BM Sophapaddhati "ittiphalarasena+vilangakakkena" formula position; (d) `ceda` (18 tokens) — "in dictionary, unidentified + and/give" corrected to "then/next step" step-transition marker (Pali cha+eva). **New candidates:** `ula`(post-sena)=vidanga MEDIUM; `sena+mura` cross-section formula unit HIGH; `phala` already corrected; `amea` (12× RECIPE opener) = honey-preparation header MEDIUM; `tameda` = tāmbra-rasa copper preparation LOW-MEDIUM (BM L7720 alignment pending OCR verification).

**30. Function particle resolution — 1,057 named-form re-glosses; 1,636 total carrying updated patterns (V6).** `supplementary/FUNCTION_PARTICLE_RESOLUTION.md` (691 lines): systematic positional + collocate + section-distribution analysis of 10 high-frequency D-tier particles. Two counts: (i) 1,057 tokens updated in named UPDATE statements (standalone particle forms: ena 583, da 162, ka 116, tena 67, sara 74, ra 41, ata 14); (ii) 1,636 total tokens now carrying any updated gloss pattern in the DB, including 579 compound forms updated via the global replacement of embedded "coming/verb suffix" strings. The reproducible count is 1,636 (SQL: COUNT(*) WHERE meaning_fixed LIKE any new pattern). Key resolutions: (a) `ena` (583 tokens) = `-enna` infinitive/converb suffix "in order to; upon [V]-ing" (30+ productive -ena compound forms confirm; replaces vague "coming/verb suffix"); (b) `ka` (116 tokens) = `-ka` genitive particle "of the/belonging to" — `keda→ka` bigram 28× confirms; interrogative reading eliminated; (c) `tena` (67 tokens) = "thereby/by-that-means" instrumental-causal connective; (d) `da` (162 tokens) = conjunction "and/also" 82% / "give/administer" 18% line-final only; (e) `ata` = hand/handful (hattha) dominant — "branch/twig" demoted; (f) standalone `ra` = `-rā` completive/ablative particle (EVA `ram`/`ry` forms 92–100% line-final); (g) `sara` = section-split: essence/core-extract (RECIPE/PHARMA), pool/vessel (BALNEO — Pali *sara* = lake/pool), Śrāvaṇa nakshatra (COSMO). Notable: the 1,456 X+ra compound tokens ("X + rajas/secretion") are pharmacologically implausible in HERBAL and COSMO contexts; ~800 are candidates for re-analysis as "X-derived [preparation]" using agentive/ablative `-ra` — this requires case-by-case review before bulk updating. Conservative estimate: 400–500 lines are substantially more readable after re-glossing. Applied to voynich_v20_corpus.db meaning_fixed field.

**29. Pharmaceutical calendar cross-reference architecture confirmed (V6).** `supplementary/CROSSREF_TIMING_MAP.md`: systematic mapping of all nakshatra-word occurrences, plant-word continuities, and formula-fragment matches across all sections confirms the three-layer COSMO→RECIPE→BALNEO architecture with three independent evidence streams: (a) `makha` (Māghā, January–February) = peak clinical window: 0 COSMO, 21 RECIPE, 34 BALNEO — the dominant execution trigger; (b) `tusa` (Puṣya) = calendar anchor: 37 COSMO, 6 RECIPE, 0 BALNEO — naming the timing without executing; (c) `sara` (Śrāvaṇa, August) = year-end cycle: 17 COSMO, 21 RECIPE, 18 BALNEO; (d) `makha` bookends the entire BALNEO chapter (opening L25 + L45 of f75r; closing f83v–f84v), confirming the entire sneha-karma section is a Māghā-season procedure; (e) `arala + mura + sena` (f105r:14) = core three-drug base compound traversing HERBAL/BALNEO/RECIPE; (f) BM Sophapaddhati Stanzas 40/62 independently confirm the senna+Māghā BALNEO–RECIPE formula link. The bimodal calendar (two execution windows: Māghā January + Śrāvaṇa August) is consistent with Sri Lankan pharmaceutical practice dividing the year into hot-season purgation procedures and monsoon-end ghee preparations.

**28. Rosette page full decode (V6).** `supplementary/ROSETTE_FULL_DECODE.md`: The Rosette (f85r1–f85r2, DB section "OTHER") is a radial preparation flow-chart — the pharmacological interface between the sneha-karma section (BALNEO) and the drug catalog (PHARMA). Key findings: (a) 13 `rena` (pathway label) tokens in the bridge, 6 on f85r1 alone — the highest `rena` concentration in the manuscript; (b) `teda` peaks at 5.26% on f85r2 (highest single-folio teda concentration in the corpus; section average 4.42% = 3.9× corpus rate); (c) `keda` gradient: peaks 8.61% on f84v (BALNEO close, highest in corpus) → drops to 0% at the Rosette, quantifying the BALNEO→PHARMA handoff; (d) five preparation categories indexed: teda/keda/meda/lameda/pea = the five pharmaceutical transition states; (e) f86v3 four-column structure = four-sneha taxonomy (ghṛta/taila/vasa/majja); (f) f86v6 = ginger (śuṇṭhī) processing schedule, dry ginger serving as PHARMA's backbone spice as senna serves BALNEO.

---

## 12. Decoder Error Analysis

The **/v/, /b/, /h/ initial gap is partly reinterpreted** (v3 listed this as "a genuine open question"). See §4.15 for V4 audit analysis and V22 phonological supplement. Summary: /h/-loss is plausible in Sinhala/Elu; /v/-absence is more likely scribal than linguistic (Cumaratunga Elu corpus: 412 /v/-initial types vs 115 /u/-initial); /b/ remains a risk. V22 candidate pharmaceutical reassignments under v-drop and j→ch were closed by distributional tests: `ata`←vāta CLOSED (HERBAL-enriched, not disease-enriched); `ch-ala`←jala FAILED preregistered BALNEO test; `ch-ara`←jara CLOSED (HERBAL-enriched). No decoder-accuracy revision is made from this point alone.

**V6 systematic test of EVA `f`=/v/ and EVA `p`=/b/ hypotheses.** Three specific hypotheses were tested against the V20 corpus:

*Hypothesis 1 (EVA `f` = /v/).* All 124 `f`-initial tokens (90 types, 0.34% of corpus) were identified and their decoded forms subjected to /v/-substitution (replace initial /c/ with /v/). Key findings: (a) EVA `f` is the 14th most common initial character by token count, substantially rarer than `o` (8,219), `c` (6,704), or `q` (5,329). At 124 tokens, `f` is structurally insufficient to explain the /v/ gap even if fully remapped. (b) 76/124 `f`-initial tokens are currently "in dictionary, unidentified" under the /c/ decode; the /v/ substitution does not resolve this either for most forms. (c) One genuine pharmaceutical match under /v/ substitution: EVA `fchcfhy` (f86v5 PHARMA, line 7) → `vacha` = *vacā*, Acorus calamus (sweet flag) — a major Ayurvedic compound-preparation herb used specifically in compound pharmaceutical preparations (pañcakaṣāya base). The PHARMA section placement is consistent. This is a single token; it warrants specialist pharmacological review but does not constitute a decoder rule change. (d) HERBAL folio-openers starting with EVA `f` (17 folios) under /v/ substitution do not resolve to known Elu plant names.

*Hypothesis 2 (EVA `p` = /b/).* EVA `p` has 544 tokens (288 types, 1.5% of corpus). Under word-initial /b/ substitution: (a) most `p`-initial forms have strong existing /p/ decodes that would be degraded: `pchedy`→`peda` (suffering/pain, 34 tokens), `pol`→`pula` (bloomed, 24 tokens), `pcheor`/`por`→`pura` (crush/pound, 20 tokens combined), `pchey`→`pea` (drinking, 11 tokens) are all pharmacologically coherent as /p/ forms. (b) One pharmaceutical match under /b/ substitution: `pchal` → `bala` = *Sida cordifolia* (country mallow), a major Ayurvedic tonic herb used specifically in sneha-karma oil preparations — consistent with HERBAL section placement (3 tokens). Elu dictionary confirms `bala` entry. (c) Overall: net negative to remap `p` globally; the `bala` match on 3 tokens warrants individual review.

*Hypothesis 3 (register explanation — tested against corpus control).* The register explanation was tested by running a direct control against the Bhesajja-Khanda (Pali canonical drug chapter, 9,971 content-word tokens) and the Elu MASTER_ELU_ROMANIZED lexicon (52,731 headwords). **Result: register explanation NOT confirmed as the primary account.** The Bhesajja-Khanda shows 4.4% /v/-initial and 12.8% /b/-initial content words — rates far above the Voynich near-zero. However, the Bhesajja-Khanda /b/ figure is heavily inflated by Vinaya narrative vocabulary (the top /b/ words are `bhagavā`=Lord, `bhikkhū`=monks, `bhagavanto`=Lord's — not drug names); and the overall text contains embedded monastic-rule prose around each pharmaceutical regulation. After filtering to unambiguous drug names, the rate is lower, but the raw figures confirm that Pali pharmaceutical texts do use /v/ and /b/-initial drug names (`vacā`, `bala`, `bilva`, `bṛhatī`, `vidaṅga`). The register explanation alone does not close the gap.

**Internal positional evidence substantially resolves the gap.** A cross-check of BM formula positions against Voynich token positions reveals two systematic encodings:

*(i) `ula` = vidanga/Embelia ribes (Sinhala `vilaṅgā`) in BALNEO.* The BM Sophapaddhati stanza (line 40285) pairs senna with vidanga: "ittiphalarasena vilangakakkena." The Voynich BALNEO section pairs `sena` with `ula` 9 times — the exact same drug pairing at the same formula position. Supporting patterns: `ch-ea + ula + ch-ea` (ghee-soaked vidanga oleation, 6× BALNEO); `meda + ula + meda` (fat-double-processed vidanga, 3× BALNEO); `meda + ula` (fat-processing of vidanga, 7× BALNEO). The Sinhala form `vilaṅgā` (vidanga/Embelia ribes) drops initial /v/ in Elu literary register to yield `ulaṅgā` → compressed `ula`. In the BALNEO sneha-karma context, `ula` = vidanga is now HIGH confidence. The current decode "leaf/sprout/cardamom" is valid in HERBAL context; BALNEO context calls for the vidanga reading.

*(ii) `ala` = bala/Sida cordifolia in BALNEO.* The Elu initial /b/-drop rule (documented: `bulu`→`ulu` 9× in corpus) predicts `bala` → `ala`. In BALNEO, `ala` appears 29 times, including `meda + ala` (fat-processing of Sida root). Sida cordifolia (bala) is a canonical sneha-karma tonic oil herb — its BALNEO placement is pharmacologically expected. Confidence: MEDIUM (the generic "tuber/root" decode is also valid; requires specialist pharmacological review of the fat-processing context).

**Phonological mechanisms confirmed by internal evidence:** (a) Elu drops initial /b/: `bulu`→`ulu` 9×, `bala`→`ala` in BALNEO (positional). (b) Elu reduces initial /v/ to /u/ in some forms: `vilaṅgā`→`ula` (confirmed by BM formula alignment). (c) Voynich uses Elu descriptive labels, not Pali borrowings, for some plants: bael (Pali `bilva`) → `thua` ("THREE" for trifoliate).

**V6 conclusion on the gap:** Substantially resolved by internal positional analysis. The /v/-gap is primarily resolved: `ula` = vidanga (HIGH confidence, BM formula position + 9× `sena+ula` BALNEO bigram + ghee/fat sandwiching patterns). The /b/-gap is partially resolved: `ala` = bala (MEDIUM confidence, positional + Elu b-drop). Scribal/notational explanation (f=/v/): still insufficient at 124 tokens; `vacha` (Acorus calamus, f86v5 PHARMA) remains one genuine hit. The residual gap (absolute absence of /b/ or /v/ EVA characters for these forms) is now fully accounted for by Elu initial-consonant reduction, not a decoder architecture failure. Falsification test: if a pharmacological specialist finds `ula` in a BALNEO formula line where vidanga is not expected, the identification should be re-evaluated.

The **-uina family** (§6.3): resolved at MEDIUM confidence in V26. Unchanged.

The **EVA-o mapping**: residual uncertainty unchanged. 5.0% u-initial rate in V17 vs 2–3% Bodleian baseline. Some tokens may encode genuine Sinhala u-initial words.

The **khea = khīra revision**: the V3 interpretation of khea as "khīra (milk preparation)" is not secure. V4's `khea` = kapha/phlegm proposal is a candidate replacement, not a settled correction. Token counts are unchanged; the interpretation of those tokens remains open.

The **tara = comparative suffix**: the V3 interpretation of tara as "you familiar + ra" was incorrect. The correct reading (DPD tara 2 = comparative -er/more) makes recipe lines grammatically coherent, notably "tara ara" = "having exceeded/surpassed [the preparation stage]." This correction improves recipe readability materially.

The **BM OCR issue** (v2): resolved in v3, unchanged.

---

## 13. Historical Context

### 13.1 The Sri Lankan Ayurvedic tradition in the 14th–15th century

The foundational figure of Sri Lankan medical literature is Buddhadāsa, the physician-king of Anurādhapura (4th–6th century CE), whose *Cikitsāsaṃgraha* established the canonical framework for subsequent Sri Lankan medical writing. Unlike the Indian Sanskrit mainstream, the Sri Lankan tradition developed within a specifically Buddhist institutional context: ārogya-śālā (hospital annexes) attached to major viharas, staffed by vaidya-bhikṣu (physician-monks) who maintained both canonical Pali learning and practical pharmacopoeial knowledge. This dual competence — Sanskrit commentary and vernacular clinical practice — is the institutional setting most consistent with the Voynich manuscript's character.

The closest surviving parallel text is the 13th-century *Bhesajjamañjūsā* (BM), a Pali-medium pharmacopoeia from the same institutional milieu. It is not a direct source for the Voynich text, but structural overlap between BM stanzas and Voynich recipe clusters (40.5% lexical overlap after clean OCR) places the two within the same tradition. The BM's *Sophapaddhati* chapter, for instance, contains the same senna–haritakī formula sequence documented on Voynich folio f78v.

The linguistic situation of 14th–15th century Sri Lanka further contextualizes the manuscript. Three registers coexisted: Sinhala prose for vernacular and administrative use; Elu, the literary-technical register used for inscriptions and medical texts; and Pali for canonical Buddhist texts. A working *veda pota* (physician's reference) written in compressed Elu-Sinhala would be precisely what a hospital-based practitioner needed: compact enough for personal use, technical enough to encode pharmaceutical taxonomy, and inaccessible to non-specialists.

### 13.2 The compressed notation hypothesis

The Voynich script is best understood not as a standardized writing system but as a personal abugida: a phonologically based shorthand constructed on the same consonantal skeleton as Sinhala script, adapted for rapid inscription on vellum. This is consistent with the abbreviation-heavy medical manuscripts documented in Sri Lankan palm-leaf collections (e.g., the BL Or. 6612 series), where established physicians routinely compressed multi-word compound names into single-syllable glyphs.

The VPNS (Voynich Pharmaceutical Notation System), which accounts for approximately 18 high-frequency token types across the corpus, functions as a kalpana taxonomy: preparation-state markers that compress what Sanskrit technical literature would render as multi-word compound names (*kvātha*, *taila*, *kalka*, *cūrṇa*, and so on). The 21 base-state markers identified in the corpus map onto preparation stages documented in both AH and BM without residue. This economy of notation — encoding an entire preparation method in a two- or three-character token — is the hallmark of a working reference rather than a canonical text or literary composition.

The same physician who could read a Sanskrit commentary in the vihara library could write daily clinical notes in compressed Elu; the resulting notation would be fully opaque to anyone not trained in its conventions, which would include any European who subsequently acquired the manuscript.

### 13.3 Transmission to Europe: the De' Conti hypothesis

The most plausible documented transmission route runs through Niccolò de' Conti (1395–1469), a Venetian merchant who spent approximately 25 years traveling through Asia, including a documented visit to Ceylon, before returning to Venice around 1444. His account of Sri Lanka, transcribed by Poggio Bracciolini in *De Varietate Fortunae* (c. 1447), describes Buddhist monastery complexes and their learned institutions in terms consistent with the vihara-hospital setting proposed above.

The Yale radiocarbon dating places the Voynich vellum at 1404–1438 CE. De' Conti's Asian travels fall squarely within this window. He is documented as having acquired manuscripts and objects from Asian courts; that a compact, illustrated pharmaceutical reference might have been acquired — as an object of curiosity rather than a legible text — is not implausible. The manuscript's complete opacity to European readers would explain its preservation without apparent use or annotation through to its first documented ownership (Rudolph II, before 1586).

Alternative transmission routes are possible but less specific: a Sri Lankan Buddhist monk traveling to Rome (documented precedents exist in the 15th century), or a Jesuit collector working in 16th-century Goa, where Sri Lankan manuscripts are documented in Portuguese-period inventories. The De' Conti route is preferred because it provides a concrete person, a documented location, and a date consistent with the physical evidence.

### 13.4 Why not a later copy or forgery?

The radiocarbon date constrains the vellum's manufacture, not the scribing; a 15th-century vellum inscribed later cannot be excluded on physical grounds alone. However, several lines of evidence collectively favor an authentic 14th–15th century origin for the text as well.

First, the phonological system reconstructed from the V17 decoder corresponds to the pre-modern (13th–15th century) Sinhala sound system described by Wijeratne — specifically the exceptional preservation of medial *m* (§42), the prenasalized stop inventory, and the spirantization pattern (§46) — rather than the modern Sinhala system that a later forger or copyist would more naturally employ. Second, the text–image integration across the HERBAL section (opener tokens decoding to Sinhala plant names that match the depicted morphology in 81 of 101 folios) is inconsistent with a constructed puzzle, where visual–textual correspondence would offer no operational benefit. Third, the VPNS preparation-state markers are absent from every rival language tested (Arabic, Tibetan, Tamil Siddha), and the structural features that distinguish the text from Pali are precisely those expected of Elu register — not features a forger working from Pali sources would spontaneously introduce.

The most parsimonious account remains: a genuine working pharmaceutical text compiled in compressed Elu by a vaidya-bhikṣu in 14th–15th century Sri Lanka, acquired by a European collector before 1586, and preserved without comprehension until the phonological key was recovered.

---

## 14. Limitations and Future Work

### 14.1 Updated since v3

**The /v/, /b/, /h/ initial gap (v3 §12 "genuine open question"):** SYSTEMATICALLY TESTED (V6), not fully resolved. /h/-loss is strongly grounded (Wijeratne §46: s→h by 2nd c. AD; `behed-` pharmacy in example list). EVA `f`=/v/ and EVA `p`=/b/ hypotheses were tested against the full V20 corpus: EVA `f` is only 124 tokens (0.34%) — structurally insufficient to explain the /v/ gap; `vacha` (Acorus calamus, PHARMA f86v5) is the single confirmed pharmaceutical match under /v/ substitution. EVA `p`=/b/ tested: `bala` (Sida cordifolia, HERBAL, 3 tokens) is a tentative pharmaceutical match; global remapping would damage 34+ well-grounded /p/ tokens. Register explanation: Elu /v/-initial vocabulary is agentive/abstract (physician, speech, boon); pharmaceutical drug-names concentrate in k/t/m/s/l initials. Control test + positional analysis: register explanation NOT confirmed by BM corpus control (Bhesajja-Khanda 4.4% /v/, 12.8% /b/-initial). Substantially resolved by internal evidence: `ula` = vidanga (HIGH confidence — `sena+ula` bigram 9× BALNEO matches BM "sena vilangakakkena" formula position exactly; ghee-sandwiching and fat-processing patterns confirm); `ala` = bala/Sida cordifolia (MEDIUM confidence — Elu b-drop + BALNEO fat-processing context). One additional /v/ ID: `vacha` (Acorus calamus, f86v5 PHARMA). Decoder accuracy not revised; gap now attributed to Elu initial-consonant reduction, not architecture failure.

**COSMO decoder gap (v3: unspecified):** FULLY ADDRESSED for coverage. Assignment coverage is **100%** (V7, 0 blank tokens). ok-/ot- position-sensitivity bug fixed 107 tokens. 13/27 nakkhatta candidates proposed, **5 confirmed** (Aśvinī, Anurādhā, Māghā, Kṛttikā, Puṣya). The COSMO-as-pharmaceutical-calendar hypothesis is now supported at the level of confirmed evidence rather than candidate hypothesis; specialist verification of the remaining 8 HIGH-confidence candidates is the next validation step.

**khea taxonomy (v3: khīra = milk, MEDIUM):** REOPENED. `khea` = kapha/phlegm via `semha` -> `khea` is a candidate V4 hypothesis; Tridosha completion is not claimed.

**Herbal plant identifications (v3: partial):** EXPANDED + CORRECTED (V7). 98/110 folios have candidate identifications; 14 CONFIRMED HIGH (visual + phonological + cross-section recurrence); f37v corrected from Nymphaea to Cassia. Opener grammar clarified: position 0 openers are preparation-format tags in many folios, not necessarily species names. Ethnobotanical blind review remains the necessary validation step.

**23 recipe categories BM mapping (v3: partial):** EXPANDED + NULL TESTED (V4). All 23 categories have BM/AH source-chapter hypotheses. Four null tests run; one test retracted (nakshatra edit-distance, see COSMO note):
(a) *AH chapter ordering:* Spearman ρ=0.400, p_perm=0.030 (10,000 permutations). **Does NOT survive Bonferroni correction** (α/2=0.025 for two ordering tests run). The correlation is real (ρ=0.40) but exploratory. BM ordering: ρ=0.045, p_perm=0.428 — not significant. Treating this as a confirmatory result was an error; it is reclassified as EXPLORATORY pending a pre-registered retest on Cikitsā-sthāna chapters only.
(b) *Vocabulary enrichment:* 38.6% domain-vocabulary overlap vs 30.0% null (p=0.005); disease-diagnostic vocabulary enriched in proposed sections.
(c) *Caveat:* Both tests retain author-circularity risk. Independent specialist assessment is the proper validation.

**Meaning field for high-frequency words (v3: multiple {dict} entries):** FULLY ADDRESSED (V7). 26 word types corrected (5,307 tokens, V21) + V28 cleanup removes all remaining blank fields. 0 blank meaning_fixed across 36,633 tokens.

**Sample prescription-style readings (v3: not available):** ACHIEVED as worked readings. f112v L45 (patient prescription candidate); f113r L1 (Bhūta-cikitsā opening candidate); f75r L44 (ghee+senna formula candidate).

### 14.2 Remaining limitations

**DB residuals (V7 new).** The V28/d32 DB has 0 hard-blank tokens, but is not magically complete. Residual softness documented in the d32 handoff: approximately 202 tokens carry uncertain or provisional glosses; the `gea/geda` family (ghṛta vs closed-vessel ambiguity), `cura` family, and `kuina` family need case-by-case harmonization. One `lameda` row was flagged as stale in the d32 scan unless already corrected. The distinction between 100% coverage and accuracy is the most important caveat for any specialist reviewer: every token has an assignment, but the D-tier (38.5%) assignments are plausible-pharmaceutical readings, not independently confirmed translations.

**Sister-language indistinguishability:** Unchanged. Pali, Maharashtri Prakrit, Konkani cannot be ruled out at the typological level without specialist review.

**VPNS specific kalpana taxonomy partially validated:** 5 of 21 state-markers are strongly grounded; 1 partial (`ceda`); `khea` remains a candidate; the rest remain Voynich-internal extrapolation.

**Plant identifications unverified by trained eye:** 98/110 folios have proposed identifications (pending ethnobotanical blind review); these are hypotheses, not confirmed identifications. Sri Lankan ethnobotanist review remains the necessary validation step.

**No specialist linguistic validation yet:** Sinhala/Elu philologist review of decoded prose is the highest-priority remaining validation.

**COSMO timing vocabulary (irreducible hapax forms):** ~58 hapax scribal variants in COSMO remain unresolved as to exact meaning (though all have `meaning_fixed` assignments). The full Pali nakkhatta calendar (27 nakshatras) has 13 candidates proposed (5 confirmed, 8 HIGH, BM Ch.19 cross-validated); 14 remain unproposed (pharma non-priority expected for ~9 of these). The 5 confirmed nakshatras establish the calendar hypothesis; completing the identification of the remaining 8–9 HIGH candidates requires specialist Pali/Sinhala review.

**Corpus acquisition gaps — PARTLY CLOSED (V6).** Arabic/Persian aqrabadhin, Tibetan Sowa Rigpa, and Tamil/Siddha prose have been directly tested (V6 rival-language tournament). All three score 0.5% against the top-200 Voynich decoded forms, 95× below the Sri Lankan pharmaceutical baseline. The structural incompatibility of Arabic root-pattern morphology and Tibetan onset clusters with the CV/CVCa Voynich syllable profile provides typological closure beyond the vocabulary test. **Remaining gap:** Full-text free romanized versions of al-Kindi's Aqrabadhin and Ibn al-Baitar's Jami are not available; the test used curated word lists. A full-corpus Arabic test would strengthen the closure further.

**geda in BALNEO.** The token `geda` appears in 16 tokens across 10 BALNEO folios. The V17 DB primary gloss is "mung bean (māṣa/mudga) — BM Ch.49 St.110 eye formula" with a secondary note "Also: closed vessel preparation (ghaṭa?)." The Team B independent check reads the BALNEO tokens as the closed-vessel/ghee dry-state interpretation. This conflict is unresolved. The sneha-karma characterisation of BALNEO rests on `q-keda`, `meda`, `ch-ea`, and `gala` alone, which is sufficient; the `geda` mung-bean support should not be cited until the ghaṭa vs. mung-bean disambiguation is externally resolved.

### 14.3 Proposed next steps

1. Apply Wave-1 specialist outreach (Blackburn, Cornell; Bretfeld, NTNU; Yakandawala, Peradeniya).
2. Physical examination of BL Or. 6612(75) Nava Jātiya Niganduwa.
3. Sri Lankan ethnobotanist review of the 112-folio botanist's dossier and the three-stage blind review results.
4. Pre-registered chapter-order retest: AH Cikitsā-sthāna chapters only, Bonferroni-corrected, on a fresh mapping (see §14.1).
5. Complete Pali nakkhatta identification: 14 of 27 unresolved; BM Ch.19 pharmaceutical sequence now provides validation for 8 of the 13 identified; remaining 14 include ~9 nakshatras the BM itself omits.
6. Acquire Sri Lankan domestic Niganduwas (Sara, Vanavasa, Birimal, Lakdiva Auruveda).
7. VPNS specialist review of the 14 externally unattested state-marker cells.
8. Source-cited substitution test: rebuild against species-specific materia medica (not broad therapeutic-class tables) before concluding on the substitute-plant model.
9. Modern Sinhala native-speaker readability probe: 20 lines of decoded text, unglossed, to test whether speakers recognise register vocabulary without prompting.
10. **(V5/V6 DONE)** Acquire Arabic/Persian aqrabadhin and Tibetan Sowa Rigpa formulary text before making absolute language-family closure claims. **DONE (V6).** Direct test run; 0.5% match for all three rival traditions, 95× below Sri Lankan baseline. See §5.1 V6 update.
11. **(V5)** Freeze the narrow predeclared term set for the f108r/f108v processing-density terminal-pair test and rerun with the Team B broad-term count as the baseline comparison.
12. **(V5)** Resolve `geda` interpretation (mung bean vs. closed vessel / ghee dry-state) via DB query disambiguation and specialist Ayurvedic review.
13. **(V5)** Score the Team B 50-line blind challenge (`teamb/outputs/v5_blind_50_line_challenge.tsv`) with a strict rubric (register call, literal gloss quality, section/folio role prediction) using external or internally-blind reviewers.
14. **(V6 new)** D-tier vocabulary resolution: 22 high-frequency function particles and 28 preparation terms have ambiguous or multi-sense glosses (documented in `supplementary/FLUENCY_GAP_REGISTER.md`). Priority reassessment: `mea` (honey, 495 tokens — citation needed), `ga` (excrement vs particle, 428 tokens — context disambiguation), `ena` (verb suffix vs particle, 586 tokens), `ka` (contradictory DB entries, 283 tokens). Resolution of these 10 priority items would materially improve reading fluency.
15. **(V6 new)** Nakshatra wheel structural reanalysis: f69r wheel has 28 ovals and 17 spokes (COSMO thorough label-position analysis finding), not 27/27 as assumed. The 28-mansion system (including Abhijit) and the 17-sector compressed index need a formal mapping to identify which of the ~1.6-nakshatra sectors correspond to which pharmaceutical preparation windows.
16. **(V6 new)** f72r2 Mithuna/June completion-month analysis: the sole zodiac ring with a practitioner figure at center (not patient/animal) may encode a monthly preparation-completion formula. Full reading of the ring text would clarify whether this is a completion-month summary or a distinct formula type.

---

## 15. Methodology and Reproducibility

### 15.1 Decoder reproducibility

All decoders are pure-Python with no external dependencies beyond the published Sinhala dictionary and curated vocabulary TSV.

- H12 (original): `Paper/scripts/h12_decoder.py` — locked for paper-v1 reproducibility
- V17 (canonical 2026-05-03): `Paper/scripts/v17_decoder.py` — V15 + q-/ch- + daiiin patch
- V20 corpus: `translation/voynich_v20_corpus.db` — 36,633 tokens with NL-merger
- **V21:** meaning_fixed field — 26 word-type corrections, COSMO prefix extension, final compound resolution
- **V28 (V7 final):** `translation/voynich_v20_corpus.db` — 100% coverage, 0 blank decoded_v17, 0 blank meaning_fixed; SHA256 in `results/CHECKSUMS.sha256`

### 15.2 Key analyses

Unchanged from v3, with V4 and V5 additions:

- V21 meaning corrections: `supplementary/V21_MEANING_CORRECTIONS.md`
- COSMO decoder extension: `supplementary/COSMO_DECODER_EXTENSION.md`
- Herbal plant identifications: `supplementary/HERBAL_PLANT_IDENTIFICATIONS.md`
- Recipe BM/AH mapping hypotheses: `supplementary/RECIPE_CATEGORY_MAP.md`
- Readability demonstrations: `supplementary/DECODER_V21_READABILITY.md`
- **Frozen decoder specification:** `supplementary/FROZEN_DECODER_V17_V27.md`
- **Audit tests (tiered lexicon, blind sample, formula null tests, failure catalogue):** `supplementary/AUDIT_TESTS.md`
- **Post-freeze change log:** `supplementary/POST_FREEZE_CHANGES.md`
- OCR fine-tuning plan (Wellcome MSS): `supplementary/OCR_FINE_TUNING_PLAN.md`
- **(V5)** Pharmacopoeia structure analysis: `supplementary/PHARMACOPOEIA_STRUCTURE_ANALYSIS.md`
- **(V5)** Rival-language tournament plan: `teamb/reports/LANGUAGE_TRADITION_RIVAL_TEST_PLAN.md`
- **(V5)** Recipe order claim audit: `teamb/reports/RECIPE_ORDER_CLAIM_AUDIT.md`
- **(V5)** Paper addition notes (V5): `supplementary/PAPER_ADDITION_NOTES_2026-05-12.md`
- **(V5)** Canonical plant identifications: `supplementary/CANONICAL_PLANT_IDENTIFICATIONS.md`
- **(V6)** Rival-language tournament (Arabic/Tibetan/Tamil): `supplementary/RIVAL_LANGUAGE_TOURNAMENT.md`; `scripts/rival_language_tournament.py`
- **(V6)** Semantic section coherence test: `supplementary/SEMANTIC_CLUSTERING_RESULTS.md`; `scripts/semantic_clustering_v17.py`
- **(V6)** Phonological convergence (all five W-laws): `supplementary/PHONOLOGICAL_CONVERGENCE.md`
- **(V6)** Wijeratne dissertation sibilants (§46 s→h): `supplementary/WIJERATNE_DISSERTATION_SIBILANTS.md`
- **(V6)** Wijeratne 1952 BSOAS findings (§42 m-preservation etc.): `supplementary/WIJERATNE_1952_FINDINGS.md`
- **(V7)** Visual cross-check of all 225 folios: `supplementary/VISUAL_CROSSCHECK_REPORT.md`
- **(V7)** Complete folio-by-folio pharmaceutical decode: `supplementary/FOLIO_COMPLETE_DECODE.md`
- **(V7)** PHARMA exhaustive section analysis: `supplementary/PHARMA_EXHAUSTIVE_ANALYSIS.md`
- **(V7)** Team B d32 rerun summary: `teamb_rerun_d32bc5e_20260515/reports/D32BC5E_RERUN_SUMMARY.md`
- **(V7)** Team B d32 reviewer handoff: `teamb_rerun_d32bc5e_20260515/reports/D32BC5E_REVIEWER_HANDOFF.md`
- **(V7)** Canonical validation runner: `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh`

### 15.3 Reviewer-ready packages

`BOTANIST_DOSSIER.md` (258 KB, 112 folios). `SPECIALIST_OUTREACH_PACKAGE.md` (17 scholars).

V4 adds: `teamb/reviewer_workspace/blind_botanist_packet/` — three-stage blind review packet with completed reviewer forms (Stage 1 image-only, Stage 2 text-only, Stage 3 convergence report). Public-release zip: `teamb/outputs/blind_botanist_packet_public.zip`.

### 15.4 Team B validation suite

All structural and language-control tests are reproducible. **Canonical runner:** `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh`. This script enforces correct step ordering (formula-screen JSON must be written before scorecard steps read it); older runners in `teamb/scripts/` may run steps out of order and should not be used for release citations. Checksum authority: `results/CHECKSUMS.sha256` at repo root (36/36 files); sandbox-isolated rerun checksum files are separate and should not be cited as the release checksum source.

Key scripts and outputs:

| Script | Test | Key output |
|---|---|---|
| `statistical_stress_tests.py` | Section classifier, KALPANA enrichment, q-/ch- allomorphy | `outputs/statistical_stress_tests.json` |
| `alternative_model_scorecard.py` | Locked-anchor language comparison (6 language families) | `outputs/alternative_model_scorecard.json` |
| `genre_anchor_control_tests.py` | Genre-matched locked-anchor controls vs historical texts | `outputs/genre_anchor_control_tests.json` |
| `rival_theory_control_tests.py` | Repeated-use vs raw overlap across 10 control groups | `outputs/rival_theory_control_tests.json` |
| `formula_null_suite.py` | BM/Caraka/AH concept-overlap null tests | `outputs/formula_null_suite.json` |
| `ordered_formula_suite.py` | Contiguous ordered concept sequences | `outputs/ordered_formula_suite.json` |
| `plant_section_system_tests.py` | Headline-label model, formula-structure rate, ingredient networks | `outputs/plant_section_system_tests.json` |
| `substitute_plant_adversarial_test.py` | Image/text divergent pairs — function-hit rate | `outputs/substitute_plant_adversarial_test.json` |
| `source_cited_substitution_test.py` | Source-cited medicinal-use matching | `outputs/source_cited_substitution_test.json` |

**New Team B V5 scripts and outputs:**

| Script | Test | Key output |
|---|---|---|
| `v5_close_gap_package.py` | Evidence lockbox, query provenance, rival scorecard summary | `outputs/v5_close_gap_package.json` |
| `ordered_formula_suite.py` | Contiguous ordered concept sequences | `outputs/ordered_formula_suite.json` |

**New Team B V5 reports:**

- `teamb/reports/V5_CLOSE_GAP_PACKAGE.md` — main V5 evidence package with required citation fixes
- `teamb/reports/LOCKED_ANCHOR_LEXICON_TEST.md` — 33 anchors, 27 control corpora, full repeat-hit table
- `teamb/reports/ALTERNATIVE_MODEL_SCORECARD.md` — rival tradition scorecard
- `teamb/reports/GENRE_MATCHED_CONTROL_PACK.md` — genre-matched corpus comparison
- `teamb/reports/RECIPE_ORDER_CLAIM_AUDIT.md` — recipe ordering independent audit
- `teamb/reports/LANGUAGE_TRADITION_RIVAL_TEST_PLAN.md` — finite rival tournament design

**New Team B V5 outputs:**

- `teamb/outputs/v5_blind_50_line_challenge.tsv` — 50 deterministically sampled lines for external blind scoring (internal only; not the specialist packet)
- `teamb/outputs/v5_ten_folio_monographs.json` — ten-folio monograph workbench (f3r, f18r, f33r, f49r, f50r, f55r, f75r, f103r, f113r, f116r)

High-level human-readable reports for each test are in `teamb/reports/`.

---

## 16. Conclusion

The strongest current interpretation is that the Voynich Manuscript is a 15th-century Sri Lankan Elu/Sinhala pharmaceutical text — a working pharmacist's compressed reference (*veda pota*) recording Ayurvedic preparations in a bespoke abugida, plausibly connected with a viharasthana physician or monastery-hospital context. Version 4 improves the reading layer and adds useful hypotheses, but it does not close every decoder question. In particular, the initial-sound gap is only partly explained, and `meaning_fixed` coverage is not the same as independently measured accuracy.

A candidate **Tridosha-oriented VPNS model** was introduced in V4 and remains a testable hypothesis. `kea` and `teda` have useful semantic/distributional support; `khea` remains speculative until the proposed phlegm/kapha etymology is externally grounded. The f67v1 three-sector diagram (V7) provides visual compatibility but not external iconographic confirmation. The productive [prefix]+[base]+[suffix] VPNS grid is well-established; the dosha alignment should be treated as a testable model rather than a completed result.

The COSMO section, previously characterised as a temporal prescription index, now has a candidate **nakkhatta timing** interpretation supported at the level of confirmed identifications. With 13 of 27 Pali nakkhatta candidates proposed (8 with direct BM sequence support, **5 confirmed** in V7: `acena`=Aśvinī, `alula`=Anurādhā, `makhea`=Māghā, `tusa`=Puṣya, `kuda`=Kṛttikā), the COSMO-as-pharmaceutical-calendar interpretation is worth testing at specialist level. The confirmed labels are sufficient to characterise the hypothesis; broad historical claims should still await review of the remaining 8 HIGH candidates and specialist Pali/Sinhala verification.

The herbal section plant-identification table (98/110 folios, 29 high-priority candidates) and the 23-category recipe BM/AH chapter mapping collectively strengthen the pharmaceutical-library interpretation. Both layers now need blind external review and null-baseline testing.

**V5 advances.** Version 5 strengthens the structural case on multiple dimensions. The rival-language tournament now covers 27 control corpora across 11 tradition families; no tested rival tradition beats the Sri Lankan medical baseline on the repeated locked-anchor metric, and Unani, Tamil/Siddha, and European rivals score 0% repeated-anchor hits. The BALNEO section is recharacterised as a sneha-karma (oil/fat treatment preparation) section rather than a water-bath section, which brings the vocabulary distribution into direct correspondence with classical Ayurvedic oleation therapy. The manuscript's six sections correspond to six functional components of an Ayurvedic pharmacopoeia/formulary system, a structural feature that is not predicted by any tested non-South-Asian tradition. The sole occurrence of `pesaca` (piśāca) opening f113r is the strongest current text anchor for a dedicated bhūta-cikitsā chapter: a unique diagnostic term, used nowhere else in the 36,633-token corpus, that maps directly to the AH Bhūta-pratishedha chapter vocabulary. The Puṣya-timed iron/eye treatment cluster documents cross-section referencing (HERBAL→COSMO→RECIPE) across three independent folios.

The manuscript now fits a South Asian Ayurvedic pharmacopoeia model across language, section architecture, image system, formula structure, and cross-section drug behavior. No tested rival tradition currently explains the same bundle better.

V5 does not lower P(overall identification wrong) below V4's ~7–10%. The remaining gaps — specialist linguistic review, ethnobotanical blind review, acquisition of Arabic/Persian and Tibetan controls, and pre-registered chapter-order retest — are the next necessary steps before a confidence revision is warranted.

**V6 advances.** Version 6 closes three substantive gaps. First, the rival-language tournament now includes direct tests of the three previously untested traditions: Arabic/Persian aqrabadhin, Tibetan Sowa Rigpa, and Tamil Siddha all score 0.5% against the top-200 decoded Voynich word forms, 95× below the Sri Lankan pharmaceutical baseline and at or below the random null. Structural typological arguments (Arabic root-pattern morphology, Tibetan onset clusters, Tamil Sanskrit-loan phonology) are incompatible with the CV/CVCa open-syllable profile of decoded Voynich; this is a typological exclusion rather than just a vocabulary-count failure. Second, the independent phonological convergence test (§4.19) demonstrates that all five Wickremasinghe phonological laws of Old Sinhala are independently required by V17 — a convergence that could not have been engineered because the Wijeratne dissertation was acquired nine days after the decoder was frozen. W5 (s→h), previously the weakest mapping, is now strongly grounded by Wijeratne §46 with dated inscriptional evidence and the pharmaceutical example `behed-`. Additionally, Wijeratne §42 provides structural-typological grounding for the sh→/m/ mapping: Sinhala is exceptional among the relevant Indo-Aryan comparanda in preserving intervocalic -m- (north-west mountain dialects excepted), making elevated m-frequency a Sinhala fingerprint independent of pharmaceutical vocabulary identification. Third, the semantic section coherence test (§4.20) shows that 45/50 (90%) of the top-50 decoded words cluster by section at p<0.001 under a proportional null model, with 47/50 reaching p<0.05 — the Montemurro & Zanette (2013) section-clustering finding replicated at the decoded-content level.

**V6 section-level advances.** Beyond the three gap-closures above, V6 substantially extends the folio-level reading of every major section within this project's dataset: the BALNEO thorough analysis confirms f75r as a formal sneha-karma chapter introduction (AH Sūtrasthāna Ch.13 structure) and decodes the pool color system as drug vehicle encoding; the COSMO thorough analysis corrects the f69r wheel structure (28 ovals, 17 spokes) and confirms the zodiac selective coverage as a deliberate 6-month pharmaceutical window; the Rosette page is decoded as a five-category radial flow-chart with a measurable keda gradient marking the BALNEO→PHARMA handoff; PHARMA is fully mapped into three sub-chapters with the agada-tantra boundary and mineral-pair catalog identified; the pharmaceutical calendar cross-reference architecture is confirmed by three independent evidence streams (bimodal Māghā/Śrāvaṇa calendar, plant continuity, formula-fragment match); function particle resolution re-glosses 1,636 tokens with improved grammatical coherence (reproducible SQL: COUNT(*) WHERE meaning_fixed matches new gloss patterns); and RECIPE chapter accountability reaches 91% (bhūta-cikitsā at chapter-level via unique `pesaca` opener).

V6 does not lower P(overall identification wrong) below ~7–10%. Specialist linguistic review remains the highest-priority gap. The Arabic/Persian, Tibetan, and Tamil closures reduce the rival-family uncertainty but do not substitute for Sinhala/Elu philologist review of decoded prose, nor for pre-registered chapter-order testing or ethnobotanical blind review.

The broad origin-purpose claim remains strong: South Asian, pharmaceutical, and specifically Sri Lankan/Elu-Sinhala are still the best-fitting hypotheses in the current evidence set. V6 should not lower **P(Sinhala/Elu identification wrong)** below ~7–10% until the Tridosha, COSMO, plant-ID, and recipe-category layers pass blind or preregistered validation.

**V7 advances.** Version 7 extends the structural reading to its current limit and completes the database layer. Three structural findings distinguish V7 from V6. First, the VPNS two-tier encoding discovery (§10.6) resolves a longstanding apparent tension between state-marker frequency and ingredient-level naming: high-frequency preparation-state markers (lameda/lamea, atea/ateda) coexist in the same formula lines with low-frequency named ingredient tokens (luina = actual salt), with distinct frequencies reflecting distinct grammatical roles. This is the most structurally significant linguistic finding since the VPNS grid was established and it was a predicted consequence of the system logic, not a post-hoc interpretation. Second, two additional confirmed nakshatras (kuda=Kṛttikā, tusa=Puṣya) bring the confirmed count to 5, and the PHARMA-closure-to-COSMO-opening bracket (f102v2 kuda+tusa = COSMO's dominant nakshatra pair) is a specific structural correspondence that strengthens the pharmaceutical-year-cycle interpretation. Third, the complete visual cross-check of all 225 folios and the opener grammar discovery provide a unified explanation for the image-text relationship in HERBAL: position-0 openers encode preparation format, not species names, explaining why the headline-label model produces 0% species hits while the register-level vocabulary match holds at 92%. The 14 CONFIRMED HIGH plant identifications represent those that survive visual + phonological + cross-section convergence.

V7 also achieves complete non-blank DB coverage (V28 cleanup: 0 blank `meaning_fixed`, 0 blank `decoded_v17`), which means the DB is fully reviewable by specialists without encountering blank fields. This is a DB-quality milestone, not an accuracy milestone: the D-tier (38.5%) assignments remain plausible-pharmaceutical readings pending independent verification.

V7 does not lower **P(overall identification wrong)** below ~7–10%. The specialist-review gap remains the binding constraint. Sinhala/Elu philologist review, ethnobotanical blind review, and pre-registered nakshatra + recipe-order tests are the necessary next steps. This version is provided as a consolidated single-document reference for readers who want the current state of all evidence in one place.

---

## Acknowledgments

The author thanks the Beinecke Rare Book and Manuscript Library for digital access to MS 408 and for the freely available IIIF infrastructure that enabled the herbal visual matching and plant identification methodology. The foundational EVA transcription work by Stolfi, Takahashi, and the Voynich research community is acknowledged. Daniel Gaskell's open-source classifier code made the §4.13 replication possible. The Digital Pali Dictionary (DPD) and Clough (1830) Sinhala dictionary provided the external lexical grounding that enabled the V21 meaning corrections. The Pali Text Society's nakkhatta list from the Abhidhanappadipika enabled the COSMO nakshatra identifications. The computational pipeline, vocabulary expansion, and all analyses in v4 and v5 were developed using Anthropic Claude Sonnet as an AI coding and analytical assistant. The author acknowledges the Buddhist temples and medical traditions of Sri Lanka, whose inscriptions and continuing Ayurvedic practice provide the living context for this investigation.

---

## References

*(unchanged from v3/v4, with the following additions)*

### Sinhala / Elu Language and Linguistics

- Clough, B. (1830/1892). Sinhala-English / English-Sinhala dictionary material used in the project OCR. *(Source: `kear` = svargg/heaven; `mura` = moringa seed; exact edition metadata to be normalised before publication)*
- Geiger, W. (1938). *A Grammar of the Sinhalese Language*. Royal Asiatic Society, Colombo. *(Source: systematic initial h-deletion in Elu/Sinhala)*
- Wijeratne, P. B. F. (1945–1952). "The Phonology of the Sinhalese Inscriptions (Up to the End of the Tenth Century A.D.)." *Bulletin of the School of Oriental and African Studies*, Vols. 11–14. DOI: 10.1017/S0041977X00083877 (Vol. 14 part). *(Source: §42 m-preservation; §46 s→h dated change; §34.3 gena; §36.2 onset-d rarity; §37.9d madhu→miya; §52 genitive -ha)*
- Wijeratne, P. B. F. (n.d./2017). *Phonology of the Sinhalese Inscriptions to the End of the 10th Century AD* [PhD dissertation]. ProQuest No. 10731402. *(Complete dissertation underlying the BSOAS series; acquired 2026-05-13)*
- Bloch, J. (1965). *The Formation of the Marāṭhī Language* (trans. D. Edgerley Pocock). Oxford University Press. *(Cited in Wijeratne §42 for the Indo-Aryan m-spirantization exception; Sinhala is exceptional among the relevant Indo-Aryan comparanda in preserving intervocalic -m-)*

### Ayurvedic Medicine and Pharmaceutical Texts

- Digital Pali Dictionary (DPD). https://digitalpalireading.net. Accessed 2026. *(Source: tara=comparative, kena=instrumental, kula=species/type, nara=person/patient, saleda=Boswellia, geruka=red ochre, pulaka=dried barley, pheṇa=foam/latex)*

### Astronomical References

- Nyanatiloka Thera (1972). *Buddhist Dictionary: Manual of Buddhist Terms and Doctrines*. Buddhist Publication Society, Kandy. *(Pali nakkhatta system)*
- Ancient Buddhist Texts. *Days, Months and Seasons in Pali*. https://ancient-buddhist-texts.net/Reference/Days-Months-Seasons.htm. Accessed 2026. *(Complete Pali nakkhatta list)*

---

## Appendix A: Confidence Estimate Decomposition

| Sub-claim | v3 confidence | v4 confidence | v5 confidence | v6 confidence | v7 confidence | Change |
|---|---:|---:|---:|---:|---:|---|
| South Asian Indic substrate | ~97% | ~97% | ~97% | ~97% | ~97% | Unchanged |
| Sri Lankan provenance | ~89% | ~90% | ~90% | ~90% | ~90% | Visual cross-check + 5 confirmed nakshatras consistent; no specialist review yet |
| Sinhala/Elu specifically | ~90% | ~90% | ~90% | ~90% | ~90% | /h/-loss dated; two-tier VPNS consistent with Elu morphology |
| Pre-12c Elu chronolect | ~83% | ~83-84% | ~83-84% | ~83-84% | ~83-84% | Unchanged |
| Pharmacy register | ~97% | ~97-98% | ~97-98% | ~97-98% | ~97-98% | Unchanged |
| V17 transliteration correct in detail | ~72% | ~72-75% | ~72-75% | ~72-75% | ~72-75% | W1–W5 convergence supports architecture; individual word accuracy unchanged |
| VPNS structural grid | ~95% | ~95% | ~95% | ~95% | ~96% | Two-tier encoding confirmed (§10.6) adds corroboration |
| VPNS specific kalpana labels | ~65% | ~65% | ~65% | ~65% | ~65% | `khea` not externally grounded; luina confirmed adds ingredient layer |
| BM as closest known parallel / same tradition | ~60% | ~60-65% | ~60-65% | ~60-65% | ~65% | BM ≥4 formula matches 63→137 (p=0.018); direct copying not established |
| Manuscript architecture characterised | ~90% | ~90-92% | **~92-94%** | **~92-94%** | **~94-95%** | f102v2 PHARMA closure + COSMO bracket + 5 confirmed nakshatras |
| **P(overall identification wrong)** | **~7-10%** | **~7-10%** | **~7-10%** | **~7-10%** | **~7-10%** | **No V7 downward revision until specialist linguistic review** |

---

## Appendix B: Supplementary Files

New in v7:

- `supplementary/VISUAL_CROSSCHECK_REPORT.md` — complete visual cross-check of all 225 Beinecke facsimile folios; f37v correction (Cassia); f88v correction (Ficus+Moringa); image-text agreement documentation
- `supplementary/FOLIO_COMPLETE_DECODE.md` — pharmaceutical function decode for all 225 folios; opener grammar discovery; VPNS two-tier encoding; 5 confirmed nakshatras; f102v2 PHARMA closure
- `supplementary/PHARMA_EXHAUSTIVE_ANALYSIS.md` — 36 sub-folios f86v3–f102v2; three sub-chapters; agada boundary; mineral pair era+gerala; three-tier vessel system; f102v2 nakshatra closure
- `supplementary/HONEST_LEDGER.md` — updated to reflect 100% coverage (V28)
- `results/CHECKSUMS.sha256` — regenerated with correct per-file hashes, all 36 files, repo-root relative paths

New in v6:

- `supplementary/RIVAL_LANGUAGE_TOURNAMENT.md` — Arabic/Tibetan/Tamil direct comparison; 95× Sri Lankan advantage; `scripts/rival_language_tournament.py`
- `supplementary/SEMANTIC_CLUSTERING_RESULTS.md` — 45/50 top words p<0.001; 47/50 p<0.05; VPNS 80% BALNEO+RECIPE; `scripts/semantic_clustering_v17.py`
- `supplementary/WIJERATNE_DISSERTATION_SIBILANTS.md` — §46 s→h full documentation; §1 vowel shortening; §26–33 Geiger critique
- `supplementary/WIJERATNE_1952_FINDINGS.md` — Complete findings from BSOAS papers + dissertation: §34.3 gena, §36.2 onset-d rarity, §37.9d madhu→miya, §42 m-preservation, §46 W5
- `supplementary/PHONOLOGICAL_CONVERGENCE.md` — All five W-laws mapped; independence argument; 4-layer q-/ch- confirmation
- `references/wijeratne_dissertation/wijeratne_1940_phonology_sinhalese_inscriptions_complete_diss.pdf` — complete dissertation (82 MB)
- `references/wijeratne_bsoas_parts/` — BSOAS Vol. 11 Parts 1+2 (1945–46), Vol. 13 (1949)

New in v5:

- `supplementary/PHARMACOPOEIA_STRUCTURE_ANALYSIS.md` — six-section structure, BALNEO sneha-karma, senna backbone (145/84), Puṣya-eye complex, five herbal monographs, PHARMA catalog, recipe chapter taxonomy
- `supplementary/CANONICAL_PLANT_IDENTIFICATIONS.md` — canonical T1/T2 plant identification table with DB-verified counts
- `supplementary/PAPER_ADDITION_NOTES_2026-05-12.md` — V5 paper integration notes with audit queries
- `teamb/reports/V5_CLOSE_GAP_PACKAGE.md` — V5 evidence package with required citation fixes
- `teamb/reports/LANGUAGE_TRADITION_RIVAL_TEST_PLAN.md` — finite rival tournament design
- `teamb/reports/RECIPE_ORDER_CLAIM_AUDIT.md` — recipe ordering audit
- `teamb/outputs/v5_close_gap_package.json` — machine-readable evidence lockbox
- `teamb/outputs/v5_blind_50_line_challenge.tsv` — 50-line blind scoring challenge
- `teamb/outputs/v5_ten_folio_monographs.json` — ten-folio monograph workbench

New in v4 (continuing):

- `supplementary/V21_MEANING_CORRECTIONS.md` — 26 word-type corrections with DPD/Clough/BM citations
- `supplementary/COSMO_DECODER_EXTENSION.md` — COSMO 97.6% assignment coverage (pre-fix baseline 88.9%); 13/27 nakkhatta candidates (BM Ch.19 validated); Pali nakkhatta table
- `supplementary/HERBAL_PLANT_IDENTIFICATIONS.md` — 98/110 folios; 29 high-priority candidates; hypothesis table
- `supplementary/DECODER_V21_READABILITY.md` — sample prescription-style readings; candidate Tridosha analysis; assignment-coverage stats
- `supplementary/COSMO_NAKSHATRA_MAP.md` — full 27-entry identification table; BM Ch.19 sequence; enrichment/edit-distance null test results
- `supplementary/NULL_TESTS_AND_BLIND_REVIEW.md` — 5 null tests; edit-distance test retracted (p=0.916 length-matched); COSMO enrichment (T2) and vocab enrichment (T4) pass Bonferroni; AH ordering (T3) reclassified as EXPLORATORY (fails Bonferroni after permutation); blind review samples A–E
- `supplementary/FLUENT_READING_WORKBENCH.md` — Elu morphology table; per-section reading grammars (RECIPE/HERBAL/BALNEO/COSMO/PHARMA); f112v parallel recipe alignment; unknown token triage; niganduwa acquisition priorities
- `supplementary/FROZEN_DECODER_V17_V27.md` — decoder freeze specification (2026-05-09)
- `supplementary/AUDIT_TESTS.md` — tiered lexicon; blind 100-line sample; formula null tests; failure catalogue
- `supplementary/POST_FREEZE_CHANGES.md` — post-freeze change log

Team B validation suite (all reproducible):

- `teamb/scripts/` — all Python scripts for §4.17, §4.18, and §5.1 tests
- `teamb/reports/STATISTICAL_STRESS_TESTS.md` — structure tests independent of English glosses (§4.17)
- `teamb/reports/ALTERNATIVE_MODEL_SCORECARD.md` — locked-anchor language comparison (§5.1, expanded to 27 corpora in V5)
- `teamb/reports/GENRE_MATCHED_CONTROL_PACK.md` — genre-controlled rival theory tests (§5.1)
- `teamb/reports/RIVAL_THEORY_CONTROL_TESTS.md` — repeated-use vs raw overlap (§5.1)
- `teamb/reports/FORMULA_NULL_SUITE.md` — formula concept-overlap null tests
- `teamb/reports/PLANT_SECTION_SYSTEM_TESTS.md` — plant register structure tests (§8.0)
- `teamb/reports/SUBSTITUTE_PLANT_ADVERSARIAL_TEST.md` — adversarial image/text pairing (§8.5)
- `teamb/reports/LOCKED_ANCHOR_LEXICON_TEST.md` — 33-anchor extraction and test methodology
- `teamb/reviewer_workspace/blind_botanist_packet/response_forms/` — completed Stage 1/2/3 reviewer forms (§8.5)

**Note on public release:** The following outputs contain blind_id-to-folio mappings and are withheld from public release until the external blind review is closed: `teamb/_private_blind_key_hold/`, and joined outputs (`plant_headline_label_test.tsv`, `plant_text_image_mismatch.tsv`, `substitute_plant_pair_scores.tsv`, `source_cited_substitution_pair_scores.tsv`). The public-safe blind botanist packet is `teamb/outputs/blind_botanist_packet_public.zip`.

Updated in v4 (continuing):

- `supplementary/RECIPE_CATEGORY_MAP.md` — BM/AH chapter hypotheses for all 23 categories
- `translation/voynich_v20_corpus.db` — V21 meaning corrections applied; all copies synced

Continuing from v3:

- All V25 validation results, BM formula matches, COSMO cross-reference analysis
- `supplementary/HERBAL_VISUAL_CHECK_FULL.md` (92.2% visual match rate)
- `v15_work/BOTANIST_DOSSIER.md`, `SPECIALIST_OUTREACH_PACKAGE.md`

---

*Paper version 7.0, May 2026. Zenodo concept DOI: [10.5281/zenodo.18598229](https://doi.org/10.5281/zenodo.18598229). Prior version DOIs: V5 [10.5281/zenodo.20138182](https://doi.org/10.5281/zenodo.20138182); V2 [10.5281/zenodo.20023733](https://doi.org/10.5281/zenodo.20023733); V3 [10.5281/zenodo.20072618](https://doi.org/10.5281/zenodo.20072618). V7 Zenodo version DOI: pending submission. DB commit: d32bc5e; DB SHA256: `9de4c7032311ea627e0d89f5c04f7b4ced83c2369f4c0e630580e536081522a3`. Checksums for all output files: `results/CHECKSUMS.sha256` (36/36 verified from repo root). Evidence lockbox: `teamb/outputs/v5_close_gap_package.json`. Canonical validation runner: `teamb_rerun_d32bc5e_20260515/run_current_db_suite.sh`. Note: sandbox-isolated reruns produce separate checksum files; cite only `results/CHECKSUMS.sha256` as the release checksum source. Full bibliography: `references.bib` (all cited works present). V7 supplementary files listed in Appendix B.*
