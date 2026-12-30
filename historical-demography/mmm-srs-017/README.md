# Rising reported small-settlement population can coexist with falling average settlement size

**SHS release MMM-SRS-017 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · historical demographic metascience · SHS internal review completed; external disciplinary review pending.

Kokotović Kanazir, Panić and Drobnjaković (2024), Geographical Reviews 56–57, 65–78, [DOI 10.37658/gr2456-57065kk](https://doi.org/10.37658/gr2456-57065kk), Table 4 (p.72), gives SORS-derived counts for the study's small-settlement category (caption "up to 100 inhabitants"). It reports 968 settlements and 45,758 inhabitants in 2011, 1,317 and 54,454 in 2022. The surrounding prose instead states 54,544 in 2022; we preserve both values without selecting a correction. SORS [2022 census settlement tables](https://popis2022.stat.gov.rs/en-us/popisni-podaci-eksel-tabele/) are a potential verification route; we did not reconstruct all settlement-level rows, and the source's exact cutoff convention and comparable boundary scope need reconciliation. No personal data, ethnic or ancestry inference.

Let P=N*m be inhabitants in the reported category, count of settlements N times mean inhabitants m. Compute exact symmetric accounting decomposition ΔP=ΔN*(m0+m1)/2+Δm*(N0+N1)/2, i.e. average of the two order-dependent product decompositions. N increases by 349. Using table counts, total increases by 8,696 and mean falls from 47.27 to 41.35; using prose count, total increases by 8,786 and mean falls to 41.42. Exact rational count and mean components are positive and negative respectively under both readings; rounded results about +15,464 and −6,768 (table) or +15,476 and −6,690 (prose), with exact sums in result file. Thus total resident increase within a category may coexist with smaller average scale of its constituent units. The result is robust to the displayed 90-person discrepancy only.

This is a category composition identity, not evidence that particular settlements lost/gained people, about migration, causal change, or a stable set of settlements. Threshold crossing, boundary changes, coverage and classification definitions may contribute; a longitudinal matched settlement panel and official counts would clarify. The table/prose discrepancy is a source clarification issue, not misconduct. Alternative is to avoid decomposing unless exact cutoff and matched frame are confirmed. Falsifier: corrected aggregates contradict direction or arithmetic; separate cross-products and two decomposition paths verify the conditional results. No population ranking or individual inference. Independent demographic review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-017-CODE.py
python3 MMM-SRS-017-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Primary article Table 4 confirms 968, 45,758, 1,317, 54,454; prose gives 54,544. Both are retained in exact decompositions; no correction or cause asserted.
