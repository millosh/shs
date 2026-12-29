# Two diagonal measurements are insufficient to identify an ideal planar calibration metric

**SHS release MMM-MAT-027 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM | materials/additive manufacturing formal screening note | 2026-12-28 | Digital-only, SHS editorial and reproducibility reviewed.

## Motivation and provenance
Santana, Alves & Netto (2017), *A study of parametric calibration for low cost 3D printing* ([DOI](https://doi.org/10.1016/j.matdes.2017.09.020)), describe dimensional evaluation of PLA cubic structures and directional process effects. Keller et al. (2025), *Precise calibration for error detection and correction in material extrusion additive manufacturing using digital fringe projection* ([DOI](https://doi.org/10.1088/1361-6501/ada847)), study coordinate alignment using optical measurement. These provide metrology motivation, not numerical calibration values for this paper. For a benign flat decorative/reference token, can two crossed diagonals identify anisotropic in-plane geometric distortion? We consider only an ideal constant linear map, not a printer controller or certified metrology method.

## Model and method
Let G=A^T A be a symmetric positive-definite metric for a linear planar transformation A. Model coefficients G=(a,b;b,c)/100, a,c integers from 96 to 104, b from -4 to 4. All are positive definite by determinant. For nominal equal axial spans L=10 mm, transformed squared lengths on (1,1) and (1,-1) axes equal L^2(a+c+2b)/100 and L^2(a+c-2b)/100. Therefore diagonal measurements identify trace and cross term but not a-c. Adding an exact x-axis squared length identifies a; c follows by subtraction. The metric identifies length distortion, not rotation, reflection, translation, nonlinear warpage or local fit. Enumerate the full 9^3 grid, grouping by two diagonal observables and then with x-axis squared length. Independent direct bilinear evaluation/polarization reconstructs each matrix; check inventory and witness.

## Results
729 positive-definite model metrics produce 153 diagonal cells; 135 ambiguous cells contain 711 metrics. Adding the x-axis length resolves all 729 on the stipulated grid. E.g. (a,b,c)=(96,-4,104) and (104,-4,96) both give diagonal squared lengths (192,208) mm² for L=10 mm, with x-axis squared lengths 96 versus 104 mm². Their axial lengths differ about 0.4001 mm; this is a modeled ambiguity, not measured printer tolerance. A two-diagonal check alone may miss a direction-dependent difference even in a noiseless constant metric. This is basic linear algebra applied to a finite reproducible fixture, not new metrology theory.

## Near-term feasibility and resource assumptions
Zero incremental monetary cost for the supplied digital audit under an existing Python 3 computer; no CAD software or physical printer required. Optional future noncritical reference coupon would require access to a suitable desktop material-extrusion printer, ordinary compatible thermoplastic such as PLA, a flat benign marking design, measurement device with documented resolution and uncertainty, and operator time. No hardware access assumed, purchases or printing requested. Nominal reference spans are 10 mm and diagonals about 14 mm; the model does not establish a minimum printable feature, nozzle/layer limit, measured tolerance, consumable mass, print time, or local costs (unknown). A hypothetical 0.1 mm reading uncertainty is illustrative only and would require uncertainty propagation before inference; use a digital metric first or larger benign reference spans if a future qualified study needs higher relative measurement precision. No numerical settings are recommended. Desktop extrusion is not microfabrication; no application to structural, medical, electrical, pressure or safety-critical parts.

## Interpretation and falsifier
Alternate measurement layouts, e.g. orthogonal axes plus one diagonal, can identify the same ideal symmetric metric. Real distortions may be spatially varying, nonlinear, asymmetric, measurement-dependent, or material/time dependent; a single global metric is insufficient then. An exact reconstruction mismatch falsifies this finite calculation; physical adequacy would require qualified independent observations and held-out positions under documented equipment uncertainty. Free alternative is virtual geometry inspection. No live machine control, unprinted design performance or certified properties claimed. Original-to-MMM finite screening example; no scientific priority claim.

## Reproduction
Run MMM-MAT-027-CODE.py and MMM-MAT-027-TEST.py with Python 3. Three test groups including separate bilinear oracle; no printing or expert peer review.
