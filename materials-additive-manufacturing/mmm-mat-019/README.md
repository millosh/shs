# Fixed corner rounding imposes a scale-dependent nominal area penalty on miniature labels

**SHS release MMM-MAT-019 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


Digital geometry methods note · version 0.1.1 · no fabricated specimen

## Question and assumptions
A rounded rectangular profile for a benign decorative label may be chosen for geometry or appearance. Does a fixed nominal corner radius remain negligible as the part scales down? NIST's *Additive Manufacturing Test Artifact* (https://www.nist.gov/el/intelligent-systems-division-73500/production-systems-group/nist-additive-manufacturing-test) emphasizes comparing manufactured geometric characteristics with nominal values and documenting the process. Following that distinction, this is a geometry-only pre-screen, not a study of a printer, polymer or process. The assumed radius r=0.4 mm is a hypothetical CAD choice, **not** an established resolution or tolerance. The rectangular nominal envelope has width w, height h, with four equal radius corners. Feasibility for this shape requires min(w,h)>=2r.

## Method
The four missing corner squares minus four quarter-disks have total area (4−π)r². Use exact rational brackets 333/106<π<355/113 for the reported bounds (the oracle also evaluates by positive-area decomposition). Relative area loss is this numerator divided by wh. At a fixed thickness the relative nominal volume loss is the same. Enumerate three 2:1 envelopes (8×4, 4×2, 2×1 mm) and a fourth (1×0.5 mm) outside nominal feasibility.

## Results
Rounded corners remove approximately 0.13735 mm² in each feasible case; relative losses are approximately 0.4292%, 1.7168% and 6.8673%, respectively. Halving both dimensions quadruples the relative loss while r remains fixed. The last profile is geometrically infeasible for r=0.4 mm because its height is below 0.8 mm. The exact bounds and independent positive-area check are in the included code and tests. This is separate from previous wall-thickness and perimeter models: rounding changes the projected nominal area.

## Near-term feasibility and cost
Minimum useful nominal height for this assumed radius is 0.8 mm; no measured minimum printable feature or tolerance is known. This is suitable for free offline computation using Python 3 or a free CAD tool on an existing computer (one short script run; no purchase, printer, slicer, filament or machine time required; incremental cash expenditure zero if existing compute is available, power cost unknown). For optional future benign physical validation, ordinary thermoplastic stock, an appropriate desktop printer, documented settings and dimensional metrology would be required; availability, fabrication time, material price and achievable tolerance remain unknown. No material or equipment assumed owned, no reservation or printing requested. Scaling the radius proportionally is a free digital alternative if geometry permits, but it may be incompatible with actual machine capabilities. No research-grade nanofabrication or certification claims.

## Limitations and falsifier
Actual rounding, shrinkage, anisotropy and corner deviation may differ; a machine does not necessarily reproduce this nominal profile. A geometric falsifier is an independently computed nominal area outside the exact bracket for the stated shape; a physical discrepancy on an identified process would falsify treating nominal geometry as a process prediction. No safety-critical uses. The study proposes a read-only CAD nominal-area budget, not a fabrication instruction or empirical finding.
