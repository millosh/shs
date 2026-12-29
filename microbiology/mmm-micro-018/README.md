# Subcomposition dominance does not preserve distance rankings: an exact anonymous microbiome-methods illustration

**SHS release MMM-MICRO-018 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal methods note — 2026-12-28.** No specimens, sequences, organisms, disease outcomes, or interventions.

## Abstract
Aitchison distance is meaningful for positive compositions, yet comparing within different feature sets changes the underlying contrast space. In an exact finite fixture of 125 anonymous three-part profiles, appending a constant fourth part to every unclosed profile and to a fixed reference reverses 132 of 6,720 strict pairwise rankings of distance to that reference; 240 become tied. Every individual squared distance is nondecreasing. Thus a dominance property for each distance does not imply preservation of their ordering.

## Source and purpose
Gloor, Macklaim, Pawlowsky-Glahn and Egozcue (2017), *Frontiers in Microbiology* 8:2224, [doi:10.3389/fmicb.2017.02224](https://doi.org/10.3389/fmicb.2017.02224) ([open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695134/)), explain compositional constraints of sequencing data and log-ratio methods. We illustrate a mathematical limitation of comparing rankings across feature sets, rather than reanalyse their data or claim discovery of a metric property.

## Methods
Each unclosed vector has strictly positive components 2^a, 2^b, 2^c, with exponents in {-2,-1,0,1,2}. The fixed reference is all ones. Closing to unit sum does not alter log ratios. In base-two log units (natural-log squared distance differs by a constant), squared centered log-ratio distance to the reference is D_3 = sum_i (e_i - mean(e))^2. Append a fourth component of one to both profile and reference, giving D_4. Elementary centering gives D_4 - D_3 = (3/4) mean(e)^2, which is nonnegative. This extra term varies between profiles; ordering may therefore change. Enumerate the 7,750 unordered pairs of exponent vectors, exclude ties in D_3, and count strict reversals, ties and retained orders. This design deliberately retains profiles whose three-part closure may coincide, while their fourth-part extension can differ; the fixture is not uniform over unique closed compositions. An independent pairwise-contrast identity, sum_{i<j}(e_i-e_j)^2/n, supplies the exact oracle using rational arithmetic.

## Results
Of 6,720 strict original comparisons, 132 reverse, 240 tie and 6,348 retain the ordering. For exponents (-2,-2,-2) versus (-2,-2,-1), D_3 is 0 versus 2/3, whereas D_4 is 3 versus 11/4. The distance of every individual profile is nondecreasing, as verified by the oracle. This result is not a population estimate or a contradiction of subcomposition dominance.

## Discussion
If the fourth feature is scientifically relevant, the expanded contrast space is appropriate and a different ranking is not an error. If the intended estimand is confined to three features, inspecting the fourth-part result as if it estimated the same ranking is misleading. Appending a common raw component is not equivalent to appending a zero or common *relative* component after arbitrary normalization. No conclusions about healthspan, microbiome composition in any organism, absolute abundance, zero treatment, or causal effect follow. This can be implemented as an offline sensitivity report of feature-set membership and rankings. A failure of the algebra or independent exact enumeration falsifies this mathematical fixture; the relevance of the extra part in a real dataset would need independent evidence.

## Reproducibility
Standard-library Python, exact fractions; CODE.py produces RESULTS.json; TEST.py checks the independent contrast expression and witness. Byte-identical repeat. Same-author mathematical oracle, not expert peer review. No external data or source text included.
