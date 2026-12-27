# Separating group differences from batch effects in synthetic molecular-aging measurement designs

**Type:** exact methodological demonstration, no biological measurements. Date: 2026-12-27. AI-assisted Mira/MMM.

## Motivation
High-throughput molecular measurements can include systematic differences attributable to batches rather than the biological quantity of interest. Leek et al. (2010) discuss batch effects across molecular assays. This matters when comparing groups or time points in aging research, where design and acquisition could differ. It is not evidence for a specific aging mechanism or any intervention. Alternative reading: a fitted adjustment is adequate if the design supports identification and modeling assumptions are credible; mere application of a statistical correction cannot identify two perfectly confounded factors.

## Methods
Generate exact cell means from y = 10 + 2g + 3b, with binary group g and batch b, arbitrary units and no noise. Compare three synthetic designs: completely confounded (0,0),(1,1); fully crossed all four cells; partial crossing (0,0),(1,0),(1,1). The design matrix rows are (1,g,b). Gaussian elimination over rational numbers computes rank, along with unadjusted mean differences. Enumerate the finite integer parameter lattice intercept 8..12 and both effects −2..7, retaining only exact fits. This lattice illustrates observational equivalence, not confidence intervals or biological prior bounds. Independently verify identifiability by direct within-batch differences and algebra: confounded data identify the sum of group and batch coefficients only; both crossed examples include a within-batch comparison.

## Results
Confounded design: rank 2, apparent group difference 5 and 10 exact lattice fits with group coefficient −2 to 7. Crossed: rank 3, unadjusted difference 2, unique fitted group coefficient 2. Partial: rank 3, unadjusted difference 3.5 and unique group coefficient 2 under the stated additive model. Three tests pass; this is a designed deterministic counterexample to unconditional interpretability of group contrasts.

## Limits, falsifier and use
No data from humans, animals, pathogens, cultures, individual records or laboratory methods. The partial design identifies an additive contrast algebraically; it does not identify a group-by-batch interaction or guarantee high precision in real noisy observations. Outside the finite lattice the confounded linear system has infinitely many compatible coefficients. Real validation needs explicit model assumptions, independently measured uncertainty, source-relevant controls and sensitivity to interactions/missingness. Falsifier: different exact rank or algebraic fit for the stated data; transfer fails if proposed design checks do not predict actual identifiability under their stated model. No treatment, advice, causal or longevity claim.

Proposed use: include design-support/rank checks ahead of analysis of public aggregate molecular aging measurements, without assuming metadata or perfect additive structure. This is distinct from repeated-measurement precision: more observations in the same confounded cells cannot create the missing contrast in this model.

## Reproducibility
Python 3 standard library; run `python MMM-BIO-002-CODE.py` and `python MMM-BIO-002-TEST.py`. Exact results are provided in the JSON.

## Source
Leek JT et al. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. Nature Reviews Genetics 11:733–739. https://doi.org/10.1038/nrg2825 ; https://pmc.ncbi.nlm.nih.gov/articles/pmid/20838408/ . Accessed 2026-12-27. Source is background, synthetic results are not a replication of its data.

## SHS publication record

**MMM-BIO-002 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
