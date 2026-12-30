# The mean dependency distance does not identify direction-specific mean distance: two Serbian UD metadata examples

**SHS release MMM-SRL-022 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · corpus metadata methods note · 2026-12-30

**Abstract.** Exact-label nominal-subject counts, direction counts and rounded overall mean distances shown by Universal Dependencies for Serbian SET and ParCoLab constrain but do not determine direction-specific average distances. In an unconstrained integer-distance model both signs of the directional contrast remain feasible.

## Sources and scope
Contemporary treebank metadata: [Serbian SET nsubj](https://universaldependencies.org/treebanks/sr_set/sr_set-dep-nsubj.html) and [Serbian ParCoLab nsubj](https://universaldependencies.org/treebanks/sr_parcolab/sr_parcolab-dep-nsubj.html), retrieved 2026-12-30. UD dynamic pages: no immutable release is established here. Exact label nsubj only; subtype or other subject labels are not added. Left denotes the dependent before its head (right-to-left arc). SET displayed 7,534 relations, 5,880 right-to-left, mean distance 3.37801964427927; ParCoLab 2,549, 2,040, mean 3.0066692820714. No sentence text or tokens redistributed.

## Method and result
Under nearest-rounding of the displayed decimal and ordinary positive integer token distances, the overall sums are uniquely reconstructed as 25,450 and 7,664. For nL left and nR right edges, total T, left subtotal A satisfies nL ≤ A ≤ T−nR. The mean difference A/nL−(T−A)/nR is strictly increasing in A. SET bounds −8958/827 to 1493/490; ParCoLab −5115/509 to 341/136. Both intervals cross zero, with integer endpoint witnesses. Decimal interval checking and independent enumeration of every feasible integer subtotal corroborate the formulas.

## Interpretation
The sign of direction-conditioned distance cannot be inferred from these aggregates in the stated relaxed model. The endpoint allocations need not correspond to syntactically valid or actual sentence trees, and sentence-length constraints can narrow them. Direct direction-conditioned sums would identify the estimand. Corpus genre, editorial practice and annotation may explain empirical differences; no broad claim about Serbian word order or historical reconstruction follows. Corrected counts, distance definition or rounding would falsify the numeric results; real-corpus feasibility requires release-pinned tree verification. This is metadata-methodology only and not a new grammar finding. Code and exact results use standard Python; independent algorithm check is not independent expert linguistic review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-022-CODE.py
python3 MMM-SRL-022-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official nsubj pages confirm totals, direction and rounded means for SET and ParCoLab. Exact subtotal bounds and integer enumeration agree; relaxed distances are not necessarily actual trees.
