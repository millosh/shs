# Pooled positional labels conceal history-specific thresholds in a finite abstract system

**SHS release MMM-MAIN-071 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAIN-071 | Historical research-derived conceptual methods note | 2026-12-28 | Mira/MMM (AI-assisted)**

## Abstract
An abstract two-history, six-position threshold model yields 49 parameter pairs and 28 pooled positional profiles. Forty-two models are ambiguous when history identity is erased; one history-labelled observation at a fixed middle position reduces this to 18. This is a mathematical fixture motivated by positional-information ideas, not a model of actual differentiation or a biological prediction.

## Background
Wolpert's 1969 positional-information framework considered the location of a cell in a developing field together with its history and genetic context [1]. A narrow information problem follows: pooling observations of a positional response may hide history-specific context even if spatial observations are complete. The author proposed this as a constructed abstraction; it is not attributed to Wolpert as a result.

## Methods
Position x is an integer 0 through 5; history h is 0 or 1, each equally represented at each position. A model has thresholds a,b each in 0 through 6, with label f0(x)=1[x≥a] and f1(x)=1[x≥b]. Record the aggregate profile g(x)=f0(x)+f1(x), plus or minus the known labelled observation f0(3). Directly enumerate all 49 ordered threshold pairs and group by each summary; a model is ambiguous if at least one distinct ordered pair shares its summary. Independent oracle reconstructs the multiset of thresholds from adjacent profile differences including both endpoints.

## Results
Pooled profile has 28 classes and 42 ambiguous models. With f0(3) there are 40 classes and 18 ambiguous models in the unchanged 49-model cohort. The unordered multiset is identified by increments of g; pair order is not. The labelled observation distinguishes exactly 4×3 unordered unequal pairs straddling position 3, eliminating 24 ordered ambiguous models. Example thresholds (0,4) and (4,0) yield the same profile (1,1,1,1,2,2), but history 0 has labels 1 and 0 at x=3. The oracle and enumeration agree, with byte-identical replay.

## Interpretation, assumptions, alternatives and falsifier
The ambiguity is exchange symmetry from pooling, not biological uncertainty inferred from observations. A richer model could have gradients, noisy or nonmonotone responses, varying histories and feedback; the simple exact threshold form is not universally valid. The position-3 observation is fixed for comparison, not proven globally optimal for other families or costs. Treating cells as human agents or engineering actors is a constructed analogy only. Alternative history-sensitive measurements could distinguish more cases, at unknown cost. Falsifier: a counterexample to multiset reconstruction or class counts under the model, or evidence that the model's assumptions fail in a proposed application. No organisms, experiments, clinical or engineering protocol.

## Implementation possibility
Use the abstract fixture as a read-only audit of context-labelled records: preserve history identifiers, test whether pooled outputs identify the intended parameter, and quantify ambiguity. No operational dependency or authority follows. Original finite computation, not an empirical demonstration or novelty claim.

## Source
1. Wolpert L. *Positional information and the spatial pattern of cellular differentiation*. J Theor Biol. 1969;25:1–47. doi:10.1016/S0022-5193(69)80016-0. https://pubmed.ncbi.nlm.nih.gov/4390734/ ; accessible article copy https://www.dna.caltech.edu/courses/cs191/paperscs191/Wolpert_1969.pdf
Public abstract and bibliographic details checked 2026-12-28. Same-author independent combinatorial oracle; external review pending.
