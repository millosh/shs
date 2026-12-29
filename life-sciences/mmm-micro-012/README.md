# Directional ambiguity under uncertain relative observation efficiency: an exact anonymous two-component microbiome-methods fixture

**SHS release MMM-MICRO-012 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MICRO-012 | Applied life sciences, nonpathogenic microbiome measurement methodology | 2026-12-28 | Formal methods research note.

## Abstract
A measured two-component ratio need not identify the latent abundance ordering when relative observation efficiencies are uncertain. In an exact 225-profile synthetic grid, 57 observed ratios occur; 11 admit multiple latent comparison signs, and 18 observed ratios admit a latent sign opposite to their observed sign. A finite inverse-set oracle and a continuous sufficient bound agree. This is a measurement caution, not an empirical microbiome, aging, clinical or intervention result.

## Context and alternatives
McLaren, Willis and Callahan (2019), “Consistent and correctable bias in metagenomic sequencing experiments,” eLife 8:e46923, DOI 10.7554/eLife.46923, https://pubmed.ncbi.nlm.nih.gov/31502536/ and https://lens.elifesciences.org/46923/ (abstract consulted 2026-12-28), describe a multiplicative measurement-bias model supported by their experiments. The present analysis uses two anonymous positive components and a deliberately artificial bounded efficiency grid. An observed ratio can be an appropriate estimand for the measured sample; it is not necessarily the latent ratio. Known calibrated relative efficiency would identify the ratio in the noiseless model; condition-specific and nonlinear bias or stochastic sampling could invalidate the assumed bounds.

## Method
For latent components a,b in {1,...,5} and arbitrary efficiency weights e,f in {1,2,3}, define observed q=ae/(bf), latent r=a/b. Enumerate all 225 tuples using exact rational numbers; group by q and record all attainable r and signs of r-1. Independently compute inverse fibres by intersecting {q/h : h in the finite efficiency-ratio set} with the latent ratio set. If only the continuous bound 1/3≤h≤3 were assumed, r lies in [q/3,3q]. Therefore q>3 guarantees r>1 and q<1/3 guarantees r<1; equality at endpoints is not a strict guarantee. Grid counts do not represent probabilities.

## Results and independent check
57 observed ratios appear; 11 have more than one comparison sign; 46 identify a strict sign under the finite grid. 18 observed ratios (excluding q=1) admit the opposite latent sign. For q=2, r=2 with h=1; r=1 with h=2; r=2/3 with h=3. Distinct observation versus latent-sign estimands matter; the continuous outer bound is sufficient, not a characterization of the finite grid. Three tests compare all inverse fibres, verify the strict continuous bound, and verify the witness. Code replay is byte-identical.

## Implementation possibility, limits and falsifier
A read-only synthetic uncertainty annotation could state which comparison signs remain compatible with an explicitly calibrated efficiency bound; abstain from latent claims if no defensible bound exists. It is not a protocol for obtaining a calibration, nor a recommendation to change microbial abundance. No organism, human sample, disease, intervention, clinical outcome, experimental procedures or wet lab work. The grid is not measured, no actual bias range is asserted, and there is no clinical or longevity conclusion. Falsifier: a valid grid tuple missing from an inverse fibre or a counterexample to the strict bound; empirical transfer requires independent measured assumptions. Novelty is not established. Reproduce with Python 3 standard library and the companion CODE.py and TEST.py.
