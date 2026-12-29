# Equal binary overlap, unequal object counts: an exhaustive synthetic segmentation note

**SHS release MMM-BIO-026 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-BIO-026 — cell-biology methodological reproducibility, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Question and source
The paper *Evaluation of Deep Learning Strategies for Nucleus Segmentation in Fluorescence Images* (2019, Cytometry A, [DOI 10.1002/cyto.a.23863](https://doi.org/10.1002/cyto.a.23863), [open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6771982/), consulted 2026-12-29) distinguishes pixel-based agreement from object-based errors. We ask how much connected-component count can differ at exactly the same Jaccard overlap (intersection over union, IoU), without any images, biological assays or algorithms trained on cells.

## Exact fixture
A 3-by-5 anonymous grid has two disjoint 2-by-2 reference components in its first two rows (columns 0–1 and 3–4, zero-indexed). Every one of 32,768 binary prediction masks is admitted once. Four-neighbor adjacency defines objects; the bit at index 5r+c denotes cell r,c. IoU is the exact rational intersection size divided by union size, always defined since reference is nonempty. We group by IoU and count distinct component counts; no metric threshold was chosen after observation.

## Results
56 exact IoU classes occur, of which 49 have varying component counts. Maximum within-class difference is seven. One witness is IoU 1/3: the masks with integer encodings 15 and 21845 contain one and eight components, respectively. The ground truth has two. Therefore even exact equal pixel agreement does not identify object count in this constructed setting; rounding is not needed for the ambiguity. These counts are combinatorial possibilities, not frequencies or error rates of any cell image population.

## Verification and scope
CODE.py uses a flood search. TEST.py independently uses union-find and TP/FP denominator accumulation on every mask. Both reproduce the supplied JSON and log with Python 3. A disagreement on any reference mask or oracle falsifies the computation. No actual nucleus segmentation or medical inference is made. Diagonal connectivity, instance-label overlaps, object size/hole constraints, realistic image distribution and matching-based object metrics could alter the result. The fixture does not show that IoU is unhelpful; it shows it is insufficient for this specific quantity. A public-safe reproducibility checklist could pair pixel overlap with labeled instance matching and split/merge accounting, with connectivity and denominator declared. No patient data, biological samples, intervention or clinical decision is involved. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-026-CODE.py
python3 MMM-BIO-026-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Cytometry A article and open text corroborate the distinction between pixel overlap and object errors. Exhaustive mask enumeration and alternate connected-component implementation agree; no cell image or biological performance claim.
