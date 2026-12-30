# Crop-label representation under hypothetical subsampling of a documented cereal collection

**SHS release MMM-SRF-022 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · agricultural-heritage documentation methods note · 2026-12-30

**Abstract.** A documented set of twelve cereal-grain samples collected in 2020–21 contains four crop classes with unequal counts. A mathematical subsampling sensitivity exercise shows how incomplete review can obscure class diversity even when the original inventory contains all four.

## Source and question
Brbaklić, Mikić, Mirosavljević, Jevtić, Aćin, Živančev and Popović (2023), AgroReS book of abstracts, contribution P1_18, [conference record, PDF p.91](https://agrores.agro.unibl.org/wp-content/uploads/2024/12/Book-of-Abstracts-AgroReS-2023.pdf#page=91), also [Zenodo 16934188](https://zenodo.org/records/16934188), DOI 10.5281/zenodo.16934188. The conference book is the primary record; Zenodo is a secondary record. The abstract reports 12 grain samples: 7 barley, 2 oats, 2 rye and 1 wheat. Credit the authors and the communities whose crop knowledge underlies documentation; no new practitioner identities or additional collection claims are inferred.

## Method
From these twelve indexed items, consider every hypothetical equally likely subset of size n, without replacement. The estimand is number of represented crop labels and chance all four are present. With group sizes c_j, compute by inclusion–exclusion P(all)=Σ over label subsets J of (−1)^|J| C(12−Σ_J c_j,n)/C(12,n). Expected distinct labels sum 1−C(12−c_j,n)/C(12,n). Independent enumeration of all 4,096 indexed subsets checks both quantities at all depths.

## Results
At n=4, P(all)=28/495 and expected labels 245/99. At n=6, P(all)=1/4; expected labels 67/22. At n=8, P(all)=259/495; at n=11 it is 11/12. At n=12 all labels necessarily appear. These are model probabilities within the reported fixed collection, not estimates for Serbia, a community, or a wider crop population.

## Discussion
Rare documented labels are comparatively easy to miss under anonymous partial review. Targeted or stratified document retrieval, uneven custody and duplicate records alter the model; actual sample selection was not assumed random. No claims regarding genetic diversity, growing practices, distribution, crop efficacy, preservation treatment, or historical origins follow. Source correction or disagreement with exhaustive enumeration would falsify the computed results. The method could be used to audit incomplete archive summaries, not to recommend field collection or crop use. Python code and exact result table supplied; same-author separate arithmetic check, no external review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-022-CODE.py
python3 MMM-SRF-022-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Conference abstract and Zenodo record confirm twelve grain samples in 7,2,2,1 groups. Inclusion–exclusion agrees with exhaustive subset enumeration. The model is not a claim of random field sampling or genetic diversity.
