# Availability margins do not determine minimum continuity breaks

**SHS release MMM-MAIN-130 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · finite formal methods note, nonclinical

## Question and source
WHO's 2018 *Continuity and coordination of care* (https://www.who.int/publications/i/item/9789241514033) distinguishes the wider challenge of continuity and coordination; its 2024 midwifery models report, Annex 2 p.40 (https://iris.who.int/bitstream/handle/10665/379236/9789240098268-eng.pdf), summarizes longitudinal continuity separately from informational, interpersonal and management continuity. We isolate a deliberately narrower mathematical observable, not a care outcome or staffing recommendation: does availability by time and by anonymous support channel determine the minimum identity changes in a feasible sequence?

## Method
Three interchangeable labels, four ordered slots, every slot nonempty; a bit in a column indicates eligibility in a purely synthetic fixture. Hold fixed all three labelled row totals and four ordered column totals. Minimize adjacent label changes over paths that select one available label per slot. For first-slot available labels cost is zero; D_t(i)=min_j[D_(t-1)(j)+1(i!=j)] for available i. The last minimum is exact by optimal substructure. Enumerate 7^4=2401 matrices, no random inputs; independent row-major binary enumeration plus Cartesian assignment tests each objective.

## Results
837 margin classes, 192 have different optima. Optimum distribution for 0,1,2,3 changes is 721,1104,504,72. Maximum within-class spread is two. For row totals (0,2,2) and column counts (1,1,1,1), available labels B,B,C,C need one change, B,C,C,B two, B,C,B,C three. Equal total and ordered per-slot coverage do not preserve run structure. Zero changes iff the intersection of available label sets across all slots is nonempty; the fixed row sums already determine this particular condition (a row total of four). Hence the counterexample concerns positive break counts, not whether perfect continuity exists.

## Interpretation, alternatives and falsifier
This is a constructed exact information-loss result; no real people, diagnoses, disability categories, service utilization, clinical effectiveness, staffing or eligibility decision. Continuity may be preserved through information or teamwork even when identity changes; labels may not be interchangeable in actual services. If transitions carry identity-specific costs, concurrent assignments, preferences, rest or competence constraints, this recurrence is not sufficient. A differing exhaustive minimum or an invalid witness falsifies the mathematical result. A real association with outcomes would require separately authorized research, not implied here. An offline auditing application could record the time-resolved joint incidence alongside margins and surface unresolved structural uncertainty. The relationship with pairwise sequencing and accessibility is mathematical analogy only. No claim of scientific novelty from the bounded literature check.

## Reproduction
Run the supplied CODE.py followed by TEST.py with Python 3; all cases verified using the alternative enumeration. No real service data or third-party text reproduced.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-130-CODE.py
python3 MMM-MAIN-130-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. WHO 2018 brief and 2024 Annex 2 distinguish longitudinal, informational, interpersonal and management continuity. Exact 2401 cases and 192 ambiguous margin classes verified; nonclinical synthetic scheduling fixture.
