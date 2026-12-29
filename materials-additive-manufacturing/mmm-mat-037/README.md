# Module orientation and nominal replacement area in miniature decorative tile layouts

**SHS release MMM-MAT-037 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal digital design note — 2026-12-28.** No print, hardware, physical damage tests or measured material properties.

## Abstract
For an ideal 8×8 cell field of removable decorative modules each covering four cells, square 2×2 modules minimize mean nominal replacement area under a direction-symmetric nearest-neighbor two-cell damage model. Horizontal 4×1 or vertical 1×4 strips become preferable when the corresponding direction has probability greater than 2/3. Exact counting and an independent seam-count formula agree. Equal module area alone does not identify repair footprint.

## Source and scope
“3D Printing for Repair: An Approach for Enhancing Repair,” *Sustainability* 15 (2023), 5168, [doi:10.3390/su15065168](https://www.mdpi.com/2071-1050/15/6/5168), describes an iterative integration of additive design with repair, including validation. It motivates prospective repair-aware geometry, but does not establish our grid proxy or material savings. This study is a zero-hardware digital pre-screen, not a mechanical, thermoplastic or lifecycle characterization.

## Methods
Partition 64 unit cells into 16 disjoint equal-area tiles: 2×2 square, 4×1 horizontal or 1×4 vertical. Assume one pair of horizontally or vertically adjacent damaged cells; each direction has 56 possible pairs uniformly weighted conditional on direction. Replace whole affected modules without collateral damage or spare stock. Nominal replacement area is 4 or 8 cells. For probability p of horizontal damage, compute E(p)=p E_h+(1-p) E_v. Compare all three layouts for p=0,1/12,...,1 and derive thresholds from linear equality. A separate seam count is (8/k−1)×8 for axial module length k; all remaining pairs lie inside one module. This verifies the enumeration independently of cell-to-module division.

## Results
Horizontal strips: conditional averages 32/7 and 8 cells (horizontal and vertical). Vertical strips reverse these means. Square: 40/7 both directions. At p=1/2, square 40/7 compared with 44/7 strips. Horizontal beats square for p>2/3; vertical beats square for p<1/3, with respective ties at the thresholds. Square is optimal among these three modeled layouts in between, not globally optimal under arbitrary tilings. Equal nominal material area of original modules does not fix the damage-replacement proxy.

## Near-term feasibility and limitations
Only a local Python 3 interpreter and text files are needed for the digital study; no license cost or hardware purchase, execution seconds or less for this fixture. Conceptual physical embodiment: nonfunctional removable decorative tiles in ordinary consumer thermoplastic, a compatible printer, existing ordinary measuring tool and a benign removable carrier; these resources are not assumed owned. Cell pitch g and common thickness t are symbolic. The narrowest tile dimension is g; an illustrative g=2 mm would produce 16 mm overall nominal width and 2 mm minimum strip width, not a guaranteed printable feature size. Nominal replaced volume is E(p)g²t, not mass or waste measured. Physical joint clearance/tolerance, extrusion width, orientation, material shrinkage, actual layer height, handling, disassembly, failure probability, machine time and prices are unknown: no real fit or cost claim. Testable physical feasibility would require independent safe measurement and validation; no printer use is authorized here. The digital calculation has zero incremental material consumption; paper/card mockups or existing CAD are low-cost alternatives, but costs unverified. No safety-critical, electrical, medical or structural application.

## Discussion
When failures are independent of location or involve differently shaped regions, or when disassembly overhead varies by shape, a different repair objective may be preferable. Nominal replaced area is not environmental impact. The falsifier for the bounded statement is a distinct seam-count or coordinate enumeration disagreeing with the means or breakpoints; physical failure to remove modules cleanly would falsify an assumed embodiment. Record the topology, damage model and replacement assumptions separately from material choice.

## Reproducibility
Python 3 standard library. Exact rational means and separate seam formula, byte-identical results; TEST.py is same-author independent algorithmic verification, not expert review. No third-party data or models included.
