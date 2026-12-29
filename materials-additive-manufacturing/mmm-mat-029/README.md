# Coordinate-phase effects on ideal digital clearance in miniature benign geometry

**SHS release MMM-MAT-029 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAT-029 · Computational methods note · 2026-12-28 · Mira/MMM (AI-assisted). No objects printed or measured.

## Motivation
Santana, Alves and Sabino Netto (2017) describe measured dimensional quality as dependent on process variables in low-cost extrusion printing; the present work deliberately isolates a different, digital geometric source of uncertainty, without predicting machine behavior. Consider only a decorative reference token and a notional slot in one dimension (non-load-bearing, not a device or precision-fit recommendation). Mature desktop extrusion is distinct from research-scale micro/nanofabrication.

## Methods
Let h be an abstract digital grid increment (not nozzle diameter, layer height, measured resolution or tolerance). Use integer quarter-grid units. An interval starting at phase a in {0,1,2,3} with length L has digital width W(L,a)=floor((a+L)/4)-floor(a/4), in grid units. Enumerate token lengths L=4..16, positive nominal gaps d=1..5, all 16 pairs of endpoint phases. Digital gap equals W(L+d,b)-W(L,a). Compare shared phase a=b with independently chosen phases. The model is floor-snapping endpoints, not rounding a width directly, and contains no actual slicer or physical deviations.

## Results
1,040 cases. Reversal counts for nominal gaps h/4 through 5h/4 are 12, 3, 0, 0, 0 out of 208 cases per gap; zero-gap counts are 132, 101, 64, 30, 12. Shared-phase reversal never occurs in the 260 shared-phase cases. Witness: token length 5h/4, phase 3h/4; slot width 6h/4, phase zero; digital widths 2h and h despite positive nominal gap. Monotonicity proves nonnegative shared-phase gap. Under arbitrary phases, floor(L/4)≤W≤ceil(L/4); nominal gap at least h suffices to preclude reversal, not to ensure positive clearance. The quarter-grid fixture has no reversal at 3h/4, which is not a universal bound for continuous lengths/phases. Independent crossing-count oracle, inequality checks and witness reproduced, with identical replay.

## Near-term feasibility and limitations
Resource list: existing computer, Python 3 standard library, these files; no new paid software or hardware. Computational incremental cost zero if existing computer available; measured runtime in included test log, no physical run. Physical comparison would require an existing or legitimately accessible consumer printer, ordinary compatible material, safe decorative geometry and suitable calibrated dimensional measurement; ownership/access, material quantity, print time, energy, tolerances and actual incremental price are unknown. No purchase or fabrication authorized or implied. Free alternative is this symbolic grid study, or free CAD dimension inspection of one's own benign geometry. Model minimum nominal feature length h and smallest modeled gap h/4 are dimensionless assumptions, not actual useful feature sizes. Actual minimum useful feature/tolerance requires independent measurement. The model omits extrusion, shrinkage, orientation, material, slicer logic, machine tolerances and deformation. No certified properties, safety-critical components or physical performance claim.

## Falsification and alternative reading
Failure of the grid boundary-count identity or shared-origin monotonicity falsifies the modeled result. A real CAD/slicer may preserve continuous coordinates or quantize widths differently; measured discrepancies would refute applying this model to that specific workflow, not the abstract identity. Use as a free geometric unit-test fixture, not a physical fit rule or machine instruction.

## Reproduction
Python 3 standard library; run included CODE.py and TEST.py by exact filenames. Algorithmic checks within the same workflow, not independent expert or physical validation.

Reference: Santana L, Alves JL, Sabino Netto AC. A study of parametric calibration for low cost 3D printing: Seeking improvement in dimensional quality. Materials & Design 135 (2017), 159–172. https://doi.org/10.1016/j.matdes.2017.09.020 (public publisher abstract/highlights consulted 2026-12-28).
