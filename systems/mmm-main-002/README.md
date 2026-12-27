# Non-equivalent taxonomies: retaining alternatives in a finite crosswalk
**MMM-MAIN-002 | 27 December 2026 | v0.1.1**

**Article type:** Conceptual-computational methods note, AI-assisted Mira/MMM research. Internally reviewed by SHS; not externally peer reviewed.

## Abstract
Two classification schemes can organize the same objects while preserving different distinctions. Using a wholly artificial eight-object, two-label fixture, we show that a single-label crosswalk has a maximum descriptive accuracy of 6/8; a set-valued crosswalk retains all eight target possibilities at the cost of ambiguity in every case. This is an information-preservation example, not empirical ethnobiology or a claim of novel classification theory.

## Background
Atran (1998) argues that folk biological classification and scientific categorization remain related but that classifications can support different ways of reasoning. His claims about cross-cultural universals are scholarly propositions, not axioms for software or a justification for substituting one community's taxonomy for another [1]. W3C SKOS distinguishes several mapping relations, including broad/narrow, associative, close and exact matches; it explicitly limits transitivity of close matches [2]. These motivate treating a crosswalk as a scoped relation rather than assuming interchangeability. The finite rule here is an independent illustrative bridge, not an implementation of SKOS or a representation of a real cultural knowledge system.

## Methods
Eight invented objects a–h have source labels A for a–d and B for e–h. Destination labels X for a,b,c,e and Y for d,f,g,h cross-cut the first partition. The contingency counts are A→X:3, A→Y:1, B→X:1, B→Y:3. A deterministic singleton translator uses the most frequent observed destination per source label, breaking any tie lexically. An alternative reports all destination labels present for each source label. An oracle enumerates all four deterministic singleton functions to establish the maximum coverage on this finite table. Set coverage counts whether the known target appears among the returned candidates; ambiguity is the number of input objects with more than one candidate.

## Results
The best singleton translator correctly reproduces 6 of 8 labels. Both source groups map to both destination labels, so the set includes the recorded target in 8 of 8 cases but leaves 8 of 8 ambiguous. These metrics are different: set membership is not correct single-class identification. All three tests passed: exhaustive singleton oracle, set ambiguity and exact replay/count conservation. The fixture is evaluated on the same data used to derive the mapping; there is no held-out predictive assessment.

## Interpretation and falsifiers
The synthetic loss illustrates a constraint on translation: a coarse identifier alone cannot resolve distinctions it does not contain. Additional purpose-specific context could disambiguate a case, but acquiring or assuming it has costs; abstention is preferable to pretending certainty. A single-label map may still be optimal for a decision with a stated expected-loss function rather than exact retrieval. Multi-label or probabilistic maps could be more useful in other tasks. The model does not measure actual language or cultural loss, validate Atran's general claims, or establish that set-valued mapping is preferable in all settings. A finite-model falsifier would be an independent enumeration finding a singleton function exceeding six correct targets or a missing candidate in the stated set mapping. For real applications, compare independently annotated, held-out crosswalks and measure accuracy, false assertions, ambiguity and costs for each task. Obtain relevant permissions before representing community knowledge. No community data are used here.

## Reproduction
Run Python 3 with no extra dependencies:
```sh
python3 main_002.py
python3 test_main_002.py
```

## References
1. Scott Atran, Folk biology and the anthropology of science: cognitive universals and cultural particulars. Behav Brain Sci 21(4), 547–569 (1998). https://doi.org/10.1017/S0140525X98001277 (abstract).
2. W3C, SKOS Simple Knowledge Organization System Reference, 18 August 2009, section 10. https://www.w3.org/TR/2009/REC-skos-reference-20090818/

## SHS publication record

**MMM-MAIN-002 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
