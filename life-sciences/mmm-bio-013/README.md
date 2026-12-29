# Exact phase-selection ambiguity in a synthetic rhythmic molecular-marker model

**SHS release MMM-BIO-013 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Computational methods note · version 0.1.1 · no empirical biological data

## Motivation and methods
Hughes et al., *Guidelines for Genome-Scale Analysis of Biological Rhythms*, J Biol Rhythms 32 (2017), 380–393, DOI 10.1177/0748730417728663 (https://pmc.ncbi.nlm.nih.gov/articles/PMC5692188/), discuss reproducibility and sampling considerations in analysis of fluctuating molecular measurements. The present investigation is a limited exact identifiability example, not a biological experiment or sampling protocol. Assume an abstract periodic function at four equally spaced phase labels, known period and origin, no noise or missingness. At phase indices 0,1,2,3 its readings are respectively b+a, b+c, b−a, b−c. Enumerate 75 latent integer triples, b∈{3,4,5}, a,c∈{−2,−1,0,1,2}. For each of 15 nonempty phase subsets, group identical observations and count distinguishable latent triples, ambiguous observation vectors, and vectors leaving the baseline ambiguous.

## Results and independent check
Each singleton yields seven observation vectors, all ambiguous, with maximum class size 15. Each of two opposite-phase pairs yields 15 vectors, all ambiguous in one quadrature but none in baseline; maximum class five. Each of four adjacent pairs yields 43 vectors; 23 leave the baseline ambiguous, and maximum class size three. Thus more distinct observations across this parameter grid do not imply better identification of baseline. All four three-phase subsets and the full set identify every one of 75 triples. Witness: (b,a,c)=(4,1,0) and (4,1,2) yield (5,3) at phases 0 and 2 but distinct squared oscillation amplitudes (1 versus 5). Independent tests compare pairwise difference equations and invert each triple-phase observation explicitly.

## Interpretation and limits
The target matters: a paired design may identify a baseline while not identifying both quadratures or amplitude; adjacent phases may distinguish more full profiles but not necessarily the baseline. This finite noiseless design matrix is not evidence that sparse measurements suffice for biological rhythms. Actual period, phase, waveform, measurement error, batch, person, cellular heterogeneity and uncertainty can all invalidate the model. The paper makes no clinical or longevity effect inference, no recruitment or intervention, no wet-lab guidance. A possible free read-only audit of existing public aggregate time-series metadata is to check rank and explicitly state which model parameter is identifiable before fitting. Falsifier: a claimed equivalence is contradicted by exact difference equations or a three-phase inversion fails in the stipulated model. Different from a censoring horizon or equal occupancy example; original-to-programme formal note, not a novelty claim.
