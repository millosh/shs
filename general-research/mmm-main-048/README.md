# Net composition change does not identify gross transformation extent: an exact finite stoichiometric example

**SHS release MMM-MAIN-048 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-048 | Mainline, chemical sciences | 2026-12-28 | Formal methods research note.

## Abstract
A closed, abstract three-state stoichiometric model admits different nonnegative extent triples for identical final-minus-initial composition. Enumerating 125 integer triples yields 61 net vectors; 37 have multiple possible gross extents. An independent interval formula identifies every fibre exactly. The result is a transparent counterexample to inferring pathway extent from net change, not a kinetic or chemical process prediction.

## Context and alternative readings
IUPAC defines reaction extent in relation to the stoichiometric change of a reaction entity. For a single known independent stoichiometry, an amount change may determine extent. With multiple linearly dependent columns, net change and individual transformation extents are different estimands. This paper constructs an abstract finite fixture illustrating that distinction, not a claim of novel chemistry. Measuring a pathway-specific marker or imposing independently justified kinetic constraints might narrow the fibre; neither is assumed here. Source: IUPAC Gold Book, “extent of reaction,” 5th ed. (2025), DOI 10.1351/goldbook.E02283, https://goldbook.iupac.org/terms/view/E02283 (consulted 2026-12-28).

## Method
Anonymous equal-unit states A, B, C transform along A→B, B→C, A→C. Each extent x,y,z lies in {0,1,2,3,4}; initial inventory (8,4,0) makes every triple feasible under a stipulated order x then y then z, with no physical or temporal interpretation. Net vector is (-x-z,x-y,y+z), total conserved. Define gross transformation count x+y+z. For net (-a,a-c,c), the independent solution is z between max(0,a-4,c-4) and min(4,a,c), inclusive, with x=a-z and y=c-z. Gross is a+c-z, so min and max follow from reversed interval endpoints. The interval is empty when the lower bound exceeds the upper. Enumeration and interval oracle are separately implemented in the companion code and tests.

## Results and independent check
125 profiles give 61 unique net vectors, 37 with multiple extent triples and therefore multiple gross counts. Maximum fibre cardinality is 5. For net (-4,0,4), z=0..4 and gross 4..8; (4,4,0) and (0,0,4) share net result. Three test groups verify every net vector, conservation, and witness; deterministic replay produces identical JSON. Counts are uniform-fixture counts, not probabilities of natural reactions.

## Implementation possibility, limits and falsifier
Use the method as a read-only teaching or provenance-accounting check: flag distinct gross event histories consistent with a net report. It may transfer conceptually to event/accounting systems if independently verified semantics and conservation hold, not as causal equivalence or operational authorization. No actual chemicals, synthesis, conditions, kinetics, thermodynamics, catalysis, or biological transformations are modeled. Other stoichiometries can have singleton fibres, additional constraints may identify extents, and gross event counts depend on the chosen reaction basis. Falsifier: any mismatch between the enumerated fibre and interval formula, or a claim of physical inference without independent evidence. No scientific priority claim. Reproduce with Python 3 standard library by executing CODE.py and TEST.py from the artifact directory.
