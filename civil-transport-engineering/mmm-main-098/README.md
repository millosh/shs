# Equal mean nearest-site distance does not identify threshold accessibility on a finite corridor

**SHS release MMM-MAIN-098 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Methods note — MMM-MAIN-098, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Question and source boundary
Geurs and van Wee (2004), “Accessibility evaluation of land-use and transport strategies: review and research directions,” *Journal of Transport Geography* 12(2), 127–140, [DOI 10.1016/j.jtrangeo.2003.10.005](https://doi.org/10.1016/j.jtrangeo.2003.10.005), §3, distinguishes distance and opportunity-based measures among broader accessibility approaches. We ask whether aggregate nearest-site distance determines the fraction of origins within a stipulated threshold. This is a small, deliberately non-real corridor, not a transport investment model.

## Fixture
Nine equally weighted origin positions 0–8 along an undirected unit path; three distinct abstract service sites are chosen from these positions. For each origin x, let d(x) be shortest unit-path distance to a site. Record sum of d, unserved count defined strictly as d>1, and maximum d. Divide by nine for mean or fraction, so grouping by sum is equivalent to grouping by mean. Enumerate all C(9,3)=84 layouts. No costs, capacity constraints, traffic, real locations, or people are represented.

## Results
Nine different sum values occur; two sum classes vary in threshold-unserved count and two vary in maximum distance. The largest unserved-count difference within a sum class is one. For sum 12 (mean 4/3), sites (0,1,4) have three origins outside the threshold and maximum four; sites (3,4,5) have four outside and maximum three. Thus even a direction of comparison can differ depending on whether the criterion is coverage or worst distance. Absolute differences are fixture-specific, not estimates of actual infrastructure access.

## Verification and interpretation
The code uses direct nearest-site distances; the test uses multi-source path expansion over all 84 masks with grouped comparisons. Run the two supplied Python 3 scripts in the packet directory; repeat produces identical JSON and log. A mismatched distance or extrema falsifies the finite claim. An alternative threshold, demand weights, service capacity, travel modes, barriers, cost, destination attributes or individual accessibility may alter outcomes. The mean remains meaningful for its own criterion and is not an equity guarantee. A planning-methods checklist could retain the origin-specific distribution and explicitly define weighting, threshold and access assumptions. No road, structure, or safety-critical design, operational recommendation or real site decision follows. No claim of scientific novelty; the exact fixture is the present contribution.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-098-CODE.py
python3 MMM-MAIN-098-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Geurs and van Wee support distinct accessibility metrics; finite corridor models and alternate arithmetic agree, not a transport-network forecast.
