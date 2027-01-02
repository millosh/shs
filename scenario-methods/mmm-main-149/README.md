# Set-valued speculative hypotheses can lose discriminating observations under marginal projection

**Proposed SHS release MMM-MAIN-149 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — historical-theory-inspired formal note, 2026-12-30. Candidate MMM-MAIN-149. Noncommercial, internally reviewed by SHS.

## Context
Stanisław Lem, Summa Technologiae (1964), translated by Joanna Zylinska, University of Minnesota Press, publisher record https://www.upress.umn.edu/9780816689040/summa-technologiae/. The publisher describes a philosophical exploration of technology and life. This is publisher-level grounding, not close reading or an interpretation of a specific fictional episode. A speculative premise can generate testable questions, not support an empirical prediction by itself.

## Model
Two hypothetical binary observations yield four joint patterns. A set-valued hypothesis admits any nonempty subset S of those four. Retaining only the coordinate possibilities replaces S with its Cartesian projection closure. Enumerate all 15 possible sets and all 105 unordered pairs. Compare strict disjointness under the original joint specification versus overlap after projection. No probability or real scenario assigned. An independent bit-mask projection oracle checks the census.

## Results
Nine sets already have rectangular support, four closures add one unsupported pattern, two add two. Among 25 disjoint distinct hypothesis pairs, nine acquire overlap under closure. One has identical closure despite completely disjoint joint supports: {00,11} versus {01,10}. Both coordinate marginals admit 0 or 1; the joint relation is decisive. A marginally compatible observation may therefore be excluded by the declared joint premise. Disjointness separates alternatives only within the defined idealized observations; neither alternative gains empirical evidence from the hypothetical exercise.

## Alternatives, assumptions and falsifier
Exact joint observations and declared allowed supports are stipulated; set membership is compatibility, not posterior probability or actual truth. Some speculative premises are deliberately underdefined, and a scientific interpretation may require probabilistic likelihoods, noisy measurement and independent observations. Falsifier: projection oracle disagreement, or observing a joint pattern ruled out by a separately specified model under valid conditions. Offline scenario card may retain premise, assumptions, analogue, observables, joint falsifiers and harm/scope caveats. Do not automate conclusions or reproduce protected fiction. Original-to-programme formal illustration, scientific novelty not established.
## Reproducibility
Python 3 standard library, finite support census and independent bit-mask check.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Lem, Summa Technologiae (1964; Joanna Zylinska translation), publisher description: speculative premise as motivation; mathematical support sets invented.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-149-CODE.py` and `python3 MMM-MAIN-149-TEST.py`. Companion artifacts: [MMM-MAIN-149-CODE.py](MMM-MAIN-149-CODE.py), [MMM-MAIN-149-TEST.py](MMM-MAIN-149-TEST.py), [MMM-MAIN-149-RESULTS.json](MMM-MAIN-149-RESULTS.json), [MMM-MAIN-149-TESTS.txt](MMM-MAIN-149-TESTS.txt).
