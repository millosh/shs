# Pooled role coverage versus local autonomy in a finite incidence model

**SHS release MMM-MAIN-117 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • abstract mathematical interpretation, pending independent review

Morris, Lenski and Zinser (2012), *The Black Queen Hypothesis: Evolution of Dependencies through Adaptive Gene Loss*, https://doi.org/10.1128/mbio.00036-12, discusses dependencies under shared-benefit conditions. This paper uses only a formal analogy, not a model of organisms, evolution, biological loss, cultivation or an intervention.

## Model
Four anonymous agents and four role symbols, each agent requiring the two symbols specified by a cyclic pair: {0,1}, {1,2}, {2,3}, {3,0}. Each agent holds precisely two distinct symbols; each symbol is held by exactly two agents. Exhaust all six possible two-element sets for each agent, retain column totals two, and count agents whose required pair is contained in its own held pair. Pooled coverage then always holds; all autonomous agents have exact set equality.

## Results
90 labelled assignments meet the margins. Counts of fully local autonomous agents: 0 in 47, 1 in 28, 2 in 14, 3 in zero, 4 in one. Exactly three is impossible: fixing three rows at their prescribed pairs leaves column deficits specifying the last row. Global pooling and role redundancy therefore do not identify local autonomy. These counts are combinatorial multiplicities, not probabilities unless a uniform assignment distribution is stipulated. The reference code uses product enumeration; independent algorithm uses alternative incidence enumeration.

## Interpretation
The result distinguishes pooled availability from local possession in a static incidence system. It is not an assessment of actual access, benefit, stability, causality, evolutionary fitness or infrastructure reliability. The model assumes roles are distinct labels, exact quotas and specified cyclic requirements; a different requirement graph or changing access semantics may give different results. Alternative interpretations include pooled service availability with transport constraints, for which this model is insufficient. A possible offline diagram check is to record local requirement sets separately from global coverage, with no operational deployment. An alternative exhaustive enumeration differing in any histogram count falsifies the formal result. No scientific novelty established.

Python 3 standard library, supplied CODE.py, TEST.py, RESULTS.json and TESTS.txt; same-author alternate algorithm passed. No independent scientific review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-117-CODE.py
python3 MMM-MAIN-117-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Morris et al. 2012 confirms shared-function dependency context. Exact 90 assignments and autonomy distribution verified; no biological design or evolutionary inference.
