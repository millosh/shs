# Spatial coincidence and ideal excess: a finite aggregation counterexample

**SHS release MMM-MAIN-104 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-104 — 29 December 2026 — formal methods note; SHS internal review completed; external disciplinary review pending.

## Question and source context
Spatial rainfall and surface properties jointly matter in event runoff models. The 2010 Hydrological Processes article “Impact of the spatial distribution of imperviousness on the hydrologic response of an urbanizing basin” (https://doi.org/10.1002/hyp.7755) treats spatial rainfall and surface variability in an event model containing distinct excess mechanisms and routing. Our model is deliberately not that model, a calibration, or a replication. It asks exactly what the two marginal histograms fail to identify in a single-time, dimensionless independent-cell threshold calculation.

## Definition and derivation
Four equal-weight cells have integer input r and an ideal local retention-capacity proxy c, each in {0,1,2,3}. Define excess E=sum(max(r_i-c_i,0)). There is no physical parameter, transport, feedback, antecedent state, reservoir or temporal effect. For any assignment E=(sum r-sum c+sum |r_i-c_i|)/2. For a<=b and x<=y the inequality |a-x|+|b-y| <= |a-y|+|b-x| follows by partitioning the real line at a,b, or observing that |a-z|-|b-z| is nondecreasing in z. Exchanges therefore show that equally sorted marginal vectors attain the minimum, oppositely sorted attain the maximum. The mean-only proxy is a lower bound by convexity, not necessarily attainable for fixed marginals.

## Results
Enumerate 35 sorted four-cell histograms of each variable and every distinct permutation of the second histogram, yielding 1,225 histogram pairs, 8,960 assignments with the first vector canonicalized. Results: 390 pairs are invariant and 835 are variable. Spreads 0..6 occur in 390,376,297,126,29,6,1 pairs respectively. For both histograms (0,1,2,3), the mean-only proxy is zero; actual ideal excess 0,1,2,3,4 occurs in respectively 1,3,7,9,4 of 24 assignments. These counts weight mathematical assignments equally, not realistic catchments.

## Interpretation and falsifier
Marginals plus independence assumptions are a modeling choice; observed colocation or defensible bounds are necessary to claim identification. Spatial routing and effective area differ from this model. Informative limits arise if input/capacity are known to have separated supports or fixed pairing. Fail the finite claim if any admissible assignment is outside the exchange bound, or alternate exhaustive enumeration differs. Actual environmental application requires independently collected measurements and appropriate hydrological equations; no operational flood, infrastructure, safety, or water-management recommendations are inferred. This contribution is an illustrative formal cross-field interpretation, not a claim of scientific priority.

## Reproducibility
Run the accompanying CODE.py to generate RESULTS.json, then TEST.py from its directory. The alternate oracle enumerates all labeled tuples by the absolute-difference identity and checks all classes. No external data or libraries needed. Separate same-author oracle, not expert review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-104-CODE.py
python3 MMM-MAIN-104-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Wiley and NOAA-hosted article metadata and abstract support spatially distributed rainfall/imperviousness and runoff context; exchange inequality and bounded histogram counts agree with alternate enumeration. Not a calibrated catchment.
