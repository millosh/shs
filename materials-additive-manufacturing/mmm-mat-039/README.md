# Identical corner geometry can yield different nominal volumes under alternative triangulations

**SHS release MMM-MAT-039 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal digital miniaturization design note — 2026-12-29.** No printed specimen, physical tolerance or material-property measurement.

## Abstract
For a square patch with four specified corner heights, the two possible diagonal triangulations induce distinct piecewise-linear surfaces when the corners are noncoplanar. Among 256 four-height assignments from levels 0 through 3, 212 yield different exact integrated heights; the maximum absolute difference is one unit footprint-area times height-step. Independent pair-sum convolution and center-fan integration verify the model. Identical vertices alone do not identify nominal mesh volume.

## Source and scope
NIST Technical Note 1823, [Additive Manufacturing Technical Workshop Summary Report](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1823.pdf), discusses geometric fidelity and planar triangle approximations in additive manufacturing representations. The simple patch is an original finite analytic illustration, not a reproduction of the report's geometry or a claim about physical print accuracy. Desktop material extrusion and research-grade fabrication cannot be inferred from digital geometry alone.

## Methods
Use a unit square with counterclockwise corner heights a,b,c,d in {0,1,2,3}, above a zero base. Each diagonal gives two half-area triangles: AC uses abc and acd; BD uses abd and bcd. Integrate each triangle's affine height, which equals its area times its vertex mean. Thus V_AC=(2a+b+2c+d)/6, V_BD=(a+2b+c+2d)/6. The difference is (a+c−b−d)/6. Enumerate all 256 assignments. Independently convolve the two pair-sum distributions and integrate both models after dividing the footprint into four quarter-area triangles meeting at the center (where the height equals the mean of the diagonal endpoints). Exact rational arithmetic.

## Results
44 assignments yield equal volumes (the coplanarity condition a+c=b+d); 212 differ. Maximum absolute difference 1 is attained by opposing corners at height 3 and the others at zero; the two volumes are 2 and 1, interchanged by the other diagonal. For physical scale parameters side s and height step h, the exact modeled difference is s²h(a+c−b−d)/6. Full signed histogram supplied; two independent formulations agree. These are nominal volumes of ideal closed regions below two different surfaces, not measurements or print-material estimates.

## Feasibility, resources and falsifier
Digital-only screen needs an existing computer and Python 3; no new material, printer, software purchase or machine control. Optional benign decorative tile geometry could use a common thermoplastic if a compatible printer is already available, with ordinary measuring tools; these resources are not assumed. Illustrative s=4 mm, h=0.2 mm gives a 4 mm footprint and 0.2 mm nominal height increment, not claimed machine resolution or minimum printable feature. The largest modeled difference would then be 3.2 mm³; physical shrinkage, orientation, slicer treatment, bead width, layer resolution, tolerance, material density, printer time and prices are unknown. Smaller nominal h reduces the volume bound but does not establish printability. Free alternatives include offline mesh inspection or paper drawings; no physical test authorized. Falsifier: a feasible corner assignment disagrees with the exact integration or difference bound. Any physical interpretation requires independent measured validation.

## Discussion
If geometry is planar, diagonal choice leaves the affine surface unchanged. If a smooth curved source geometry exists, neither triangulation is necessarily the correct approximation; a refinement or explicit surface representation could be appropriate. A nominal mesh may already specify faces; in that case vertex-only comparison loses part of its identity. Retain triangle connectivity along with coordinates in offline preflight. No inference about strength, fit, energy, physical waste, or safety-critical use follows.

## Reproducibility
Python 3 standard library, fractions; CODE.py emits RESULTS.json and TEST.py verifies the independent convolution and center-fan identity. Byte-identical replay; same-author separate mathematical check, not external engineering review.
