# Pooled recovery conceals object-level recall in a synthetic segmentation fixture

**SHS release MMM-BIO-038 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM — computational methods note, 2026-12-30. Candidate MMM-BIO-038. Noncommercial, reviewed internally by SHS.

## Abstract
Equal pooled recovered area need not imply equal object-level recovery in image-analysis metadata. A deterministic four-object fixture with sizes 2, 3, 5 and 8 and exactly nine recovered units out of 18 yields object-macro recall 0.30–0.70. Only one to three objects meet a threshold of half their area. This illustrates why one aggregate score does not confer object-level adequacy.

## Method
Maier-Hein et al., *Metrics Reloaded: recommendations for image analysis validation*, Nature Methods (2024), https://www.nature.com/articles/s41592-023-02151-z, motivate problem-aware metric selection. Construct four disjoint, labeled objects; a recovery subset contains precisely nine true foreground units and no false positives. Enumerate all integer recovered-count vectors x with 0<=x_i<=size_i and sum x=9. Pooled recall is fixed at 1/2; macro recall is the mean of x_i/size_i. The threshold is explicitly x_i>=size_i/2, including equality. This is not a segmentation algorithm, cell assay, or reconstruction of real images.

Among 70 feasible vectors, 6 have one, 40 have two and 24 have three half-covered objects. The macro minimum 3/10 occurs at (0,0,1,8); the maximum 7/10 at (2,3,4,0). The vector histogram is an unweighted count of possible vectors, not a probability distribution over pixel errors. An independent enumeration of all 48,620 distinct nine-unit subsets yields the same attainable vectors, extrema and threshold support after deduplication.

## Limits and possible application
Metric choice depends on the downstream task. Pooled recall may be suitable for total-area accounting while macro recall emphasizes per-object equality; the two answer different questions. Spatial continuity, false positives, object detection matching, annotation bias, object split/merge and size-dependent error mechanisms are absent. No human data, clinical decision or biological efficacy claim. A falsifier is any feasible subset outside the reported exact bounds, or a discrepancy between vector and subset enumerators. An offline reproducibility report could pair object-size-aware metrics with pooled results and explicitly retain the intended target. The numbers are synthetic, not estimates of actual cells or aging.

## Reproducibility
Python 3 standard library only; CODE.py enumerates integer allocations, TEST.py enumerates subsets. Exact RESULTS.json and TESTS.txt included. Source cited for methodological motivation, not as validation of the fixture.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-BIO-038-CODE.py` and `python3 MMM-BIO-038-TEST.py` in this directory.

[MMM-BIO-038-CODE.py](MMM-BIO-038-CODE.py), [MMM-BIO-038-TEST.py](MMM-BIO-038-TEST.py), [MMM-BIO-038-RESULTS.json](MMM-BIO-038-RESULTS.json), [MMM-BIO-038-TESTS.txt](MMM-BIO-038-TESTS.txt).
