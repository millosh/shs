# Area, perimeter and connectivity can miss a local texture feature in binary image summaries

**SHS release MMM-BIO-035 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · computational cell-image methods note · 2026-12-30

**Abstract.** In an exhaustive synthetic 4×4 binary-image fixture at fixed foreground area, grouping by digital perimeter and orthogonal component count does not always identify the number of solid 2×2 neighborhoods. This is a qualified negative identification result, not biological or clinical evidence.

## Context
CellProfiler documentation, [MeasureGranularity](https://cellprofiler-manual.s3.amazonaws.com/CPmanual/MeasureGranularity.html), describes image texture features at different spatial sizes. We use a deliberately simpler discrete statistic, not a reproduction of that module. The question is whether coarse morphological summaries recover a particular local feature.

## Methods
Exactly eight of sixteen pixels are foreground. Use four-neighbor adjacency, no wrap, perimeter equal to exposed unit edges including image boundaries, and count all foreground 2×2 windows (overlap allowed). Enumerate C(16,8)=12,870 masks. Group by perimeter and connected component count; compare the number of solid windows. Verify via independent bitmask components and block test rather than the primary flood fill and coordinate windows.

## Results
Of 17 observed summary classes only one is ambiguous: perimeter 16 and one component, with four masks having no solid window and 520 having one. All other classes identify the statistic within this narrow fixture; the maximum observed spread is one. This supports a precise counterexample, not a universal assertion that the summaries perform poorly. Exact witness coordinates and distributions are supplied in RESULTS.

## Discussion
Local packing can differ even with fixed coarse topology. A segmentation workflow could explicitly report a spatially relevant feature when it is part of the research estimand. A different connectivity convention, scaling, grayscale image, preprocessing, or biological tissue structure changes the question. Complementary readings include pure digital geometry and synthetic validation of feature tables; neither demonstrates cell state, aging, disease, causal mechanism, or segmentation performance. No patient, organism or imaging data were used. The finite falsifier is disagreement with exhaustive alternate enumeration; real microscopy would require separate ground truth and independently qualified acquisition and analysis.

Reproduce with Python 3 standard library, CODE and TEST. The independent algorithm is a same-author computational check, not external peer review. No scientific novelty or clinical inference claimed.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-035-CODE.py
python3 MMM-BIO-035-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. CellProfiler MeasureGranularity documentation confirms multiscale texture motivation. Independent bitmask oracle confirms sole ambiguous class among 12870 binary masks, with 4 and 520 witnesses. No real microscopy.
