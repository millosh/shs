# Two saturation observations need not determine a two-component prediction: an exact finite D38 fixture

**SHS release MMM-MAIN-052 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-052 | biochemistry and metabolism | 2026-12-28 | Formal methodological research note.

## Abstract
Two aggregate observations of a sum of saturating curves can be consistent with distinct predictions at a third input. In a finite family of 325 unordered two-component mixtures, 294 distinct observation pairs occur at inputs 1 and 2. One observation cell, containing four mixtures, has two different predictions at input 3. An independent polynomial-fraction calculation reproduces the full cell counts. A third observation separates this witness but does not identify every component decomposition. No empirical biochemical parameters or reaction predictions are inferred.

## Context and competing interpretations
The IUPAC Gold Book entry for the Michaelis–Menten equation describes a hyperbolic initial-rate relationship v(s)=Vs/(K+s) under its defined assumptions [1]. Parameter estimation and fitting validity are distinct issues, as Stroberg and Schnell discuss for progress-curve data [2]. The present exercise is neither a progress-curve fit nor a claim about a specific enzyme. Instead, we stipulate a sum of independent idealized saturation responses as a mathematical model of an aggregate that could also arise in unrelated domains. A single-component approximation, component-specific observations, or a model with interactions would constitute different assumptions, not alternative descriptions established by these numbers.

## Method
For each component choose positive integers K,V in {1,…,5}; these are dimensionless fixture parameters, not concentrations or measured rates. Enumerate unordered pairs with repetition from the 25 components: C(26,2)=325 pairs. Define y(s)=V₁s/(K₁+s)+V₂s/(K₂+s). Group pairs by the exact rational tuple (y(1),y(2)), and ask whether each cell determines y(3). Repetition counts two modeled components even if their parameters coincide. The independent enumerator uses indexed pairs and the combined rational form
y(s)=s[V₁K₂+V₂K₁+(V₁+V₂)s]/[(K₁+s)(K₂+s)].
This is an exact finite reference rather than a parameter inference method or statistical sampling exercise.

## Results
There are 294 two-point cells, of which one is ambiguous for the third prediction. It contains:
- (K,V) pairs (1,2),(4,5) → y(3)=51/14;
- (2,1),(2,5), (2,2),(2,4), and (2,3),(2,3) → y(3)=18/5.
All four have y(1)=2 and y(2)=3. The difference in third prediction is 3/70. Adding y(3) yields 295 distinct cells, still fewer than 325 latent mixtures: decompositions with identical K and total V can remain indistinguishable even with arbitrarily many inputs. Independent polynomial-fraction enumeration, witness check and nonidentification check pass; deterministic outputs replay byte-identically.

## Interpretation and limits
The general issue is a data-to-prediction map that is not automatically one-to-one. This is a falsifiable counterexample to universal prediction identification from two observations *in the declared family*, not a claim that two observations usually fail or that three suffice under measurement uncertainty. Frequencies count grid fixtures and depend on the selected finite parameter set; they are not biological probabilities. A read-only synthetic benchmark could exercise fitting software against known ambiguity, preserving model assumptions and output intervals. The constructed link to model selection and evidence compression is an analogy only. Actual biochemical interactions, experimental protocols, assay optimization, organism behavior, data, clinical outcomes and scientific novelty are not established. Falsifier: an exact recomputation invalidates the shared observations or distinct third predictions, or the independently enumerated cells disagree.

## Reproducibility and sources
Python 3 standard library, CODE.py, TEST.py, RESULTS.json and TESTS.txt. [1] IUPAC Gold Book, Michaelis–Menten equation, https://goldbook.iupac.org/terms/view/11546. [2] W. Stroberg and S. Schnell, On the estimation errors of KM and V from time-course experiments using the Michaelis-Menten equation (2016), https://pubmed.ncbi.nlm.nih.gov/27677118/. Consulted 2026-12-28. Sources establish context, not the fixture or novelty.
