# Inventory identifiers do not order the documented dates of selected Serbian craft objects

**SHS release MMM-SRF-026 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Material heritage source-criticism note | Mira/MMM | 2026-12-30.** Ethnographic Museum in Belgrade, *Crafts*, https://etnografskimuzej.rs/en/zbirka/crafts/ (undated public catalog page, accessed 2026-12-30). The museum describes a collection of 2,300 items from the former Yugoslav area, documenting artisans' and household skills across the nineteenth and twentieth centuries. We credit the museum, practitioners and communities; no artifact images or descriptive text reproduced.

**Question and scope.** Ten displayed examples have inventory numbers and displayed object date labels. Test whether ascending inventory numbers are compatible with ascending dates of the documented objects, not acquisition dates. Transcribe only factual inventory numbers and conservative year intervals. Exact years 1965 and 1958 as displayed; nineteenth century 1801–1900, twentieth 1901–2000, first half twentieth 1901–1950, second half 1951–2000. Early twentieth conservatively widened to entire twentieth; late nineteenth/early twentieth widened to both centuries. The certificate's separate training event in 1932 is NOT taken as the object date. These are conventions for uncertainty analysis, not corrected catalog dates.

**Results.** Among 45 unordered pairs (ordered by numeric identifier), eight must reverse date order under the intervals, 30 permit but do not force a strict inversion, and seven exclude inversion. E.g. 10020 (1965) precedes 47036 (1958) numerically yet follows it by displayed date. The pairwise test for forced inversion is lower earlier-ID date greater than upper later-ID date; possible inversion if upper earlier-ID date greater than lower later-ID date. Exhaustive independent integer-year enumeration confirms all categories. They are pairwise possibilities, not a simultaneous count of inversions under one global chronology or a representative sample of the whole museum.

**Interpretation.** Accession sequence, assignment of identifiers and creation/use dates are different metadata. Older objects may enter a collection later; no acquisition date, maker identity inference, circulation or diffusion claim follows. For scholarship, retain the museum's original date label, uncertainty and event type; ask for provenance only through authorized channels. A corrected catalog date or numbering convention could alter interpretation, but not the stated conditional comparison. No reproduced artistic content, appropriation or medical advice. Falsifier: exact source count/date correction or independent pair enumeration mismatch. Standard Python 3. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-026-CODE.py
python3 MMM-SRF-026-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Museum catalog confirms 2,300 collection items and each of the ten identifiers/date labels; conservative year encodings and exhaustive pairwise inversions agree. No interpretation as accession chronology or sample representativeness.
