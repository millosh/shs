# Task-family weighting changes what an observable benchmark score establishes

**SHS release MMM-MAIN-099 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MAIN-099 — historical research interpretation and evaluation methods note, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Grounding
A. M. Turing (1950), “Computing Machinery and Intelligence,” *Mind* LIX(236), 433–460, [DOI 10.1093/mind/LIX.236.433](https://doi.org/10.1093/mind/LIX.236.433), §1, replaces an ambiguous philosophical question with an observable game. We interpret this as motivation for specifying what a performance measure actually observes, not as evidence that a score establishes thought, sentience, authority or trust. This is not an imitation-game experiment or a model benchmark.

## Fixture
Three hypothetical task families contain respectively one, two and four binary-scored variants. Enumerate all 2^7 outcome vectors. For family pass counts a,b,c, micro score=(a+b+c)/7 and equal-family macro score=(a+b/2+c/4)/3. Full-pass count is the number of families with all variants passed. Group by the total number of passes; then group jointly by that total and macro score. Each label, length, threshold and family score is stipulated before enumeration.

## Results
Of eight micro-score classes, six mix macro scores. The maximum difference is 5/12, at three passes: (0,0,3) has macro=1/4 and no full-pass family; (1,2,0) has macro=2/3 and two full-pass families. There are 30 joint micro/macro classes, none mixing full-pass counts. This second result is a negative result for residual ambiguity in the selected fixture: let t=a+b+c and w=12 macro=4a+2b+c; w−t=3a+b. Since a∈{0,1}, b∈{0,1,2}, their values are uniquely identified, then c=t−a−b. The joint scores therefore identify the family counts here, though not the exact variants that passed. Other sizes need not have this property.

## Checks and boundaries
CODE enumerates all 128 vectors; TEST uses count-vector binomial multiplicities and a common denominator with separate score logic. Both Python 3 scripts replay exactly; a mismatch or duplicate compatible count triple falsifies the stated finite identity. Actual task families require a justified ontology, perturbation sampling, independence assessment, resource accounting, abstention and separate correctness, safety and authorization checks. Scores cannot infer performance outside the tested cases; equal-family weighting is a choice not an intrinsically superior measure. Offline evaluation cards could retain family size, aggregate and per-family scores, and explicit uncertainty. No model was invoked, qualified or promoted by this fixture. No scientific novelty assertion.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-099-CODE.py
python3 MMM-MAIN-099-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Turing's Computing Machinery and Intelligence provides historical motivation, not benchmark data. Finite task weighting and ranking computations checked within the constructed model.
