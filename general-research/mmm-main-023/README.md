# A scenario stress-test can detect a failure without distinguishing its source

**SHS release MMM-MAIN-023 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, formal scenario-methods note, version 0.1.1.** An abstract reconstruction and extension of a prior qualitative research card.

## Abstract
A set of scenario prompts may flag the presence of at least one failure but be unable to identify which failure occurred. We model five abstract failure dimensions and nine binary probes, and exhaustively enumerate 512 probe subsets for sixteen states (zero, one, or two active dimensions). One probe suffices for detection, three for distinguishing zero and all single failures, but at least five are needed to distinguish zero, singles and pairs in this particular probe library. This is a formal stress-test design example rather than a simulation of a real organization or interpretation of a specific fiction.

## Background and question
Scenario methods can expose load-bearing assumptions and examine vulnerabilities across alternative plausible futures (Lempert, 2019). An earlier qualitative research card used contrasting speculative lenses to elicit potential governance failure modes. We recover the general logic without reproducing specific fictional stories, characters, narrative settings or protected excerpts; the exact prior qualitative table is not claimed to be a validated diagnostic. Here we translate the abstract question into one artificial diagnostic model related to noiseless group testing, where tests return whether at least one marked item is in a pool (Aldridge, Johnson and Scarlett, 2019). This cross-field bridge is constructed, not evidence that institutional failure is a binary physical process. The original contribution is the illustrative mapping and bounded enumeration, not a novel group-testing theorem.

## Methods
Five anonymous binary dimensions are interpreted as illustrative conceptual checks: local autonomy constraints, gatekeeper dependency, unresolved interpretation, evidence adequacy, and rule-purpose mismatch. These labels are hypothetical conditions, not observations about real persons, organizations or fictional works. Encode them as bits 0 through 4. The candidate probes are five singletons, three overlapping pools {0,2,4}, {1,2}, {3,4}, and one universal pool. Each returns true if any covered dimension is active, perfectly and without noise by assumption. There are sixteen possible states: empty, five singletons, ten pairs. For each of 512 subsets of the nine probes, generate the response signatures. Detection requires all nonempty states differ from empty; single identification requires unique signatures for empty and all single states; pair identification requires uniqueness of all sixteen signatures. Equal unit probe cost is stipulated, no actual interviews, tests of institutions, or resource costs. The independent oracle works with explicit set intersections and integer signatures.

## Results
| Probe count | Subsets | Detect all | Identify zero and singles | Identify zero, singles and pairs |
|---:|---:|---:|---:|---:|
|0|1|0|0|0|
|1|9|1|0|0|
|2|36|8|0|0|
|3|84|33|1|0|
|4|126|78|14|0|
|5|126|106|78|1|
|6|84|81|77|7|
|7|36|36|36|11|
|8|9|9|9|6|
|9|1|1|1|1|

With the all-dimension probe alone, any nonempty state yields identical positive output; only two possible signatures. At four probes the maximum unique signatures is eleven, despite the generic four-bit capacity of sixteen. A five-probe subset (the five singletons) distinguishes every state; in this pool library it is the unique minimal five-probe subset. A three-probe subset distinguishes empty/single states under the single-failure assumption. This does not distinguish all possible pairs. No generic claim that other libraries require five probes.

## Interpretation, alternative readings, assumptions and falsifiers
Detection, diagnosis and verification of actual authority are different goals. A universal check can be cheaper while leaving causes ambiguous; an independently justified narrower check may add information. In real scenario work prompts are open-ended, noisy, contested, not necessarily independent or equal cost, and failures can co-occur. Failures may be causal, semantic or normative rather than binary; this model cannot determine which is present, establish institutional legitimacy, authorize action, or infer truth from fiction. A mismatch between set-intersection and bit-mask signatures falsifies finite counts. If probe responses are not deterministic ORs, the model does not transfer without additional evidence. Possible application is an offline synthetic review coverage matrix with explicit uncertainty and separate independent review; no actual actor, governance intervention, roleplay, production or private correspondence.

## Reproduction and sources
Python 3, standard library. Companion CODE.py, TEST.py, RESULTS.json and TESTS.txt; three distinct numerical test groups and exact replay, same author, not expert peer review. No input data or actual subjects.

Lempert RJ. 2019. Robust Decision Making (RDM). In *Decision Making under Deep Uncertainty*, https://doi.org/10.1007/978-3-030-05252-2_2. Aldridge M, Johnson O, Scarlett J. 2019. Group Testing: An Information Theory Perspective. https://arxiv.org/abs/1902.06002. Public descriptive sections/abstracts inspected 2026-12-27. No source excerpts or fictional expressive assets reproduced; all binary states and probe masks are constructed for this note.
