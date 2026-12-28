# Small digital facets can collapse or reverse under coordinate quantization

**SHS release MMM-MAT-012 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — additive-manufacturing preprocessing methods note, 2026-12-27. SHS-reviewed research note, not externally peer reviewed.

## Problem and evidence
The public Khronos [KHR_mesh_quantization specification](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_mesh_quantization/README.md) documents integer mesh-attribute representations as a precision/storage tradeoff. It does not describe physical printer resolution. For miniaturized design, a mathematically valid mesh can contain features approaching the coordinate-grid scale. This study asks how ideal nearest-grid snapping alone can change a tiny planar triangle's signed area depending on its translation phase.

## Method
Six deliberately artificial positive-oriented triangles, including slender near-collinear facets; exact coordinates in CODE.py. Uniformly scale by integers 1–4 and translate by all 16 (x,y) phases modulo grid pitch g=4 integer units. Round each coordinate to nearest multiple of four (ties upward). For each of 384 cases compute twice signed area by edge determinant, classifying zero (collapse), negative (orientation reversal) or positive (orientation preserved); record maximum absolute twice-area error by facet and scale. Independent oracle uses brute nearest-grid search with explicit tie handling and shoelace area, comparing all 384 cases; verify translation by a full pitch and coordinate displacement ≤2 units. No randomization, physical printing, material constitutive law or actual mesh validation.

## Results
87/384 collapse, 29/384 reverse orientation, 268 remain positive. By scale 1,2,3,4 the collapse counts are 48,24,15,0 and flip counts 9,12,8,0 (96 cases per scale). At scale 4 every original vertex lies on a common translated grid, so quantization applies one common translation and preserves area exactly. This favorable alignment is not a general lower feature bound. At smaller scales even sign can fail, and worst relative absolute doubled-area error reaches 31× the original for a slender constructed triangle. Frequencies depend on the small chosen ensemble, tie convention, and phases, not empirical manufacturing defect rates. A positive area does not guarantee a valid global mesh.

## Interpretation and limits
A per-coordinate rounding bound does not bound relative facet error without a lower area/shape constraint. Translation relative to a grid, not physical repositioning, explains the modeled effect. Alternative representations (floating precision, finer quantization, shape-aware validation or nonuniform quantization), and different snapping rules, may change results. A falsifier is a mismatching independent signed area, a coordinate displacement above g/2, or a sign discrepancy for the scale-4 aligned cases. A proposed digital workflow compares signed area before and after export and identifies fragile features; this is not a printer qualification, a geometry repair guarantee or a validated design requirement.

## Feasibility, resources and cost
Near-term, digital only: existing ordinary computer and free Python 3 standard library; no printer, filament, purchases, booking, hardware modification or machine control. Optional publicly available free mesh inspection software can be considered separately. Illustrative g=0.1 mm would give coordinate quantization error at most 0.05 mm per axis (not a printer tolerance); g is arbitrary here, not an equipment specification. Minimum useful physical feature size, tolerance, process variation, print orientation, material and actual equipment remain unknown and require independently qualified measurement. Computation consists of 384 configurations, trivially finite, wall time not used as performance evidence; actual operator time and incremental electricity cost unmeasured. Zero additional material cost for the simulation only if existing resources are available. Free alternative: retain original coordinate precision and compare exported geometry digitally. Desktop additive manufacturing is distinct from nanofabrication. No safety-critical or physical-use recommendations. Original-to-programme analysis, no scientific novelty claim.

## Reproducibility
Run python3 MMM-MAT-012-CODE.py and python3 MMM-MAT-012-TEST.py. Results JSON and tests supplied; three deterministic cross-check tests pass. Internal computational checking is not expert peer review.
