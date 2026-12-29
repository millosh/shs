# Equal mean section area does not identify count-weighted mean sphere volume

**SHS release MMM-BIO-023 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Computational cellular-imaging methodology — 2026-12-29.** Idealized anonymous spheres; no actual microscopy, living material or clinical inference.

## Source and motivation
The Centre for Stochastic Geometry and Advanced Bioimaging [Wicksell corpuscle problem notes, relations between R and r](https://pure.au.dk/ws/portalfiles/portal/402718288/wicksell.pdf#page=16) describe size-biased intersection and conditional section radii. A planar image does not sample spherical objects by count uniformly. We quantify ambiguity of one summary, not the full Wicksell inverse problem.

## Model
Assume spatially homogeneous sphere centers, random thickness-zero plane, no edge/detection/overlap effects and equal number weights before sectioning. Conditional on radius R being intersected, offset Z is uniform in [−R,R]; section area is π(R²−Z²), hence conditional mean normalized by π is 2R²/3. The probability weight of a sphere among intersections is proportional to its radius, so mean observed area/π is 2Σ R³/(3Σ R). Actual count-weighted mean sphere volume/(4π/3) is ΣR³/n. These ratios have squared- and cubed-length units, respectively. Here lengths are arbitrary units.

Enumerate every nondecreasing four-radius multiset from integers 1–5 (70 profiles), group by exact mean section area/π, and retain normalized mean volume. Independent implementation enumerates five radius multiplicities summing to four and computes intersection-weighted integrals directly.

## Results
There are 58 section-area classes; seven contain multiple normalized mean volumes. In one class mean section area/π=14/3, radii (1,1,3,3), (1,2,3,3), (2,2,3,3) produce respective normalized count-mean volumes 14, 63/4 and 35/2. Thus the same expected planar area summary can conceal a larger count-weighted volume. This is a deterministic family of counterexamples; profile counts are not biological probabilities.

## Alternatives and limitations
The full distribution of sections, validated three-dimensional measurements, independently qualified sampling and a known number-weighted mean radius may distinguish profiles. Cells need not be spherical; finite section thickness, detection, correlated centers, shape/size variation and optical bias may change the relationship. The ideal model neither infers cell size, aging, longevity or pathology nor recommends any intervention. A possible offline implementation is a synthetic benchmark for image analysis pipelines that document section versus object weighting. Falsifier: independently enumerated class histogram or analytical conditional mean disagrees. External scientific review pending.

## Reproducibility
Python 3 standard library; exact fractions and separate multiplicity/conditional integration check. No empirical data or third-party figures included.
