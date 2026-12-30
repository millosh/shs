# Local contrast does not identify bilateral symmetry in a finite visual layout

**SHS release MMM-MAIN-124 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · design methods / formal analysis · SHS internal review completed; external disciplinary review pending

Wagemans et al. (2012), *A Century of Gestalt Psychology in Visual Perception I*, Psychological Bulletin 138(6), 1172–1217, [public article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144/), reviews perceptual grouping and figure-ground organization. This motivates distinguishing local similarity cues from global structure, not an assertion that these two integer scores predict human perception. Question: does the adjacent contrast count identify reflection mismatch when palette counts are fixed?

We enumerate all 126 labeled 3×3 binary arrays with four dark and five light cells. Every horizontal/vertical pair is counted once (12 pairs). Contrast is the count of differently labeled adjacent pairs. Reflection mismatch is the Hamming distance to the vertical-axis reflection, counting both cells in a mismatched pair. Reflection preserves palette, and mismatch is 0,2,4 or 6. The eight realized contrast values are 4,5,6,7,8,9,10,12. Six contrast classes admit multiple mismatch counts. Contrast 5,6,7,8 or 9 admits completely symmetric as well as maximally mismatched layouts. Contrast 10 forces mismatch 2 and contrast 12 forces 0 in this bounded family. Thus equal local contrast does not identify bilateral symmetry even with fixed area and color counts. The results file gives all conditional histograms, not just witnesses.

The separate bit-mask enumeration with row/column differences and reflection-pair counts reproduces all histograms. The calculation is exact, synthetic and horizontally/vertically oriented; arbitrary palettes, larger grids, rotational symmetry, shape similarity, perception and aesthetic response are outside the model. Alternative readings may weight adjacency or use different reflection axes, changing the result. Falsifier: a different enumeration of the stated family or corrected counts. An offline visual constraint audit can retain the two features rather than collapsing them into one score. No external design assets or protected artwork used; no empirical perception or novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-124-CODE.py
python3 MMM-MAIN-124-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Wagemans et al. 2012 confirms grouping and figure-ground context. 126 arrays and six ambiguous categories agree with bitmask oracle; no human perception or protected art claim.
