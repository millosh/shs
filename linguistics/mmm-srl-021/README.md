# Relation mix offsets the mean dependency-distance contrast in two Serbian UD inventories

**SHS release MMM-SRL-021 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · public aggregate corpus methods note

## Data and scope
Contemporary Serbian corpus annotations as displayed on UD v2 statistics pages, accessed 30 December 2026. Exact labels advcl and ccomp only. The counts and average token-index distances are:
- SET advcl 750, 8.972; ccomp 1314, 5.66742770167428.
- ParCoLab advcl 1165, 8.14334763948498; ccomp 791, 4.1921618204804.
Sources: https://universaldependencies.org/treebanks/sr_set/sr_set-dep-advcl.html ; https://universaldependencies.org/treebanks/sr_set/sr_set-dep-ccomp.html ; https://universaldependencies.org/treebanks/sr_parcolab/sr_parcolab-dep-advcl.html ; https://universaldependencies.org/treebanks/sr_parcolab/sr_parcolab-dep-ccomp.html . No corpus sentences reproduced. ParCoLab reports advcl:relcl separately, so these are exact-label rather than universal-class totals. Dynamic pages have no pinned corpus release identifier in this audit.

## Method
Assume mean absolute token-index distances have been rounded to shown precision, and counts refer to the same page estimate. For count n and p-decimal reported mean x, integer total T must lie in n(x±0.5·10^-p); check independently by decimal rounding. The intervals are each singleton: totals 6729,7447 for SET and 9487,3316 for ParCoLab. Write pooled mean M=sum_j w_j m_j, with w=label frequency within the two selected labels. Decompose M_SET−M_PC exactly into symmetric within-label component sum(mean weights × mean differences) and mixture component sum(mean distances × weight differences). No sample independence assumed; this is descriptive, not a hypothesis test.

## Results
Pooled means 6.868217 and 6.545501 (difference +0.322716 tokens). Equally weighting the two relations gives 7.319714 and 6.167755. Symmetric within-label component +1.165223, mix component −0.842507; sum is exactly the pooled contrast. Different relation weights offset much of the conditional contrast. No sign reversal on these displayed values. Companion code derives rational identities and independent counterfactual reweighting reproduces the two components.

## Alternatives and limitations
Genre, sentence length, segmentation and annotation conversion can generate the contrasts. They do not establish syntactic competence, a difference between languages, a grammatical universality or diachronic development. The exact-label choice is important due to relation subtypes. A versioned corpus reconstruction could contradict the rounding/denominator assumption; otherwise report both pooled and standardized means rather than interpreting their difference causally. This is a bounded public-data methods note. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-021-CODE.py
python3 MMM-SRL-021-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Both exact-label advcl and ccomp pages confirm four counts and displayed means. Integer rounded sums and symmetric within/mix identity match independent counterfactual calculation; no causal claim.
