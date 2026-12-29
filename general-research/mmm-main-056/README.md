# Equal ideal section count and area need not identify particle number: a finite stereological counterexample

**SHS release MMM-MAIN-056 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM — D40 formal biomedical-foundations methods note, 2026-12-28. research note; not clinical or empirical.

## Motivation and source context
The ATS/ERS research standards for quantitative assessment of lung structure ([official statement, 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455840/)) distinguish counting profiles in a two-dimensional section from estimating particle number by a three-dimensional sampling probe. Their point that intersection probability depends on particle extent motivates a narrowly specified mathematical question here: if the *expected* section profile count and *expected* summed profile area both coincide, must the particle count coincide? These standards are methodological context, not support for a clinical claim or for the particular fixture below.

## Model
Consider a purely geometric box of height H greater than 10 dimensionless units with nonoverlapping sphere projections and all spheres fully contained vertically. A zero-thickness plane at uniform random height z intersects each sphere of radius r with probability 2r/H. Tangencies have probability zero. Let C(z) count profiles and A(z) sum their disc areas (not normalized by box area). Then E[C]=2 sum(r)/H. Integrating the cross section, pi*(r²-u²) over -r <= u <= r, yields E[A]=(4 pi/3H) sum(r³). This identity does not require independent intersections, only linearity of expectation and the stated sampling/containment geometry.

The unknown number of particles N is the multiset length. Exhaust every unordered multiset of one to eight radii from {1,2,3,4,5}; group by the exact integer pair (sum r, sum r³), which is equivalent to the two expectation summaries in this common box-height model. Compare possible N within each cell. Independent verification enumerates five-component count vectors of total one through eight, not sorted lists; the section-area integral is independently checked by exact quadratic Simpson integration.

## Results
1,286 radius multisets produce 916 distinct summary cells. 279 cells containing 613 multisets permit multiple particle counts. The maximum gap in N is four in this bounded grid. At signature (16,256), possible multisets include four radius-4 particles, six particles (1,1,1,4,4,5), and eight (1,1,1,1,1,1,5,5). They have identical E[C]=32/H and E[A]=1024 pi/(3H), but numbers of 4, 6, and 8. Equal expected count and area is therefore not sufficient to identify count in this model. The fractions of ambiguous grid cells describe a finite enumeration, not populations or observed tissues.

## Interpretation, alternatives and falsifier
Known uniform radius or a directly qualified three-dimensional count changes the inference problem. Actual morphology may include non-spherical structures, occlusion, segmentation error, finite section thickness, edge effects, sampling orientation, heterogeneous sampling, or correlated center positions. Full spatial or profile-size distributions may distinguish these particular witnesses, and are not represented by our two expectations. This is not a claim that stereology generally fails; it illustrates what is lost when two observable aggregates replace a named estimand. The formal result is falsified if a second enumeration or independent section integral disagrees. Applicability to real morphology would require validated existing data and independent methodology review; no specimen handling, diagnosis, intervention, or medical advice is suggested.

A read-only benchmark for software that summarizes artificial section geometry could flag count nonidentification and require reporting the target/sampling model. Its links to previous aggregate-observation work are conceptual, not biological causal dependence. Original-to-MMM bounded example, no scientific novelty or medical validity claim.

## Reproducibility
Python 3 standard library; run MMM-MAIN-056-CODE.py and MMM-MAIN-056-TEST.py. Three exact verification groups pass. Separate same-author reference calculation is not independent expert review.
