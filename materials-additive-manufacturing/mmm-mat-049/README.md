# Pairwise decorative orientation compatibility is not global cycle closure

**SHS release MMM-MAT-049 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MAT-049 — materials and accessible additive manufacturing, digital methods note, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Source and question
A. Singer (2011), “Angular synchronization by eigenvectors and semidefinite programming,” *Applied and Computational Harmonic Analysis* 30(1), 20–36, [DOI 10.1016/j.acha.2010.02.001](https://doi.org/10.1016/j.acha.2010.02.001), addresses the inference of angles from relative offsets. We take the exact discrete relative-angle idea as motivation for a digital check of a hypothetical decorative four-tile loop, not as a reproduction of the noisy algorithm or performance claims.

## Model
Four abstract labeled square tiles sit around a cycle, with orientation q_i in Z/4Z representing quarter turns; anchor q_0=0 to remove common rotation. Each directed edge accepts exactly two distinct relative offsets (6 possible sets). An edge i accepts (q_(i+1)−q_i) mod 4; all four edges must be satisfied. No physical fit is assumed; these constraints describe only face markings. Enumerate all 6^4=1296 edge-set patterns and 4^3 possible anchored orientation assignments per pattern. Each edge in isolation has allowed states.

## Results
Eight patterns have no solution. Counts of patterns with 0,2,4,6,8 anchored solutions respectively are 8,64,1152,64,8. One impossible pattern has three edges accepting {0,2} and one accepting {1,3}: total residue cannot be zero because one contribution is odd and the others even. Four edges all accepting {0,2} allow eight anchored solutions. Global closure is not certified by checking isolated seams. Exactness depends on cycle direction conventions; reverse an edge only with offset negation.

## Verification, feasibility and limits
CODE enumerates orientations; TEST computes coefficients of the successive cyclic convolutions on residues and checks the complete histogram. A mismatch falsifies the result. Standard-library Python 3 or paper labels and existing grid are free alternatives; no purchased resources or printer needed. A digital study is feasible on an existing computer (new cost zero if available). Physical demonstration not performed: hypothetical 10 mm square paper or nonfunctional plastic decorative tiles with four clearly distinguishable marks, minimum useful feature and tolerance unknown pending actual equipment, material, marking method and legibility. No certified printed fit or strength; material, print time and incremental cost unknown. Common desktop material extrusion is mature at benign decorative scale but not equivalent to precision fabrication or nanofabrication. Actual fit, clips, friction, orientation, dimensional accuracy and reversible assembly would require separate measurement; this model does not specify machinery, critical mechanics or processing. A digital constraint check before physical prototyping may identify incompatible marker choices without claiming printability. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-049-CODE.py
python3 MMM-MAT-049-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Singer's angular synchronization source corroborates pairwise/global distinction; finite cyclic orientation constraints are checked, not a physical assembly result.
