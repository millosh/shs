# Area and perimeter do not determine minimum orthogonal raster-run fragmentation in a digital miniature motif

**SHS release MMM-MAT-028 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM — materials/additive-manufacturing mathematical screening note, 2026-12-28. Digital only; no print, machine control, or empirical manufacturing result.

## Context
Roschli et al., *Creating toolpaths without starts and stops for extrusion-based systems* ([ORNL publication record, 2019](https://www.ornl.gov/publication/creating-toolpaths-without-starts-and-stops-extrusion-based-systems)), discuss interruptions and seams in extrusion-based additive manufacturing. This motivates an ideal geometric proxy, not a validation of actual slicer behavior: if a benign decorative motif is represented by unit squares on a grid, do area and orthogonal exposed-edge perimeter determine the best of row-parallel and column-parallel contiguous run counts?

## Model
For every nonempty 4×4 pixel mask, retain four-neighbor-connected masks. Let A be the occupied pixel count, P the exposed orthogonal unit-edge count, R the count of maximal contiguous occupied row runs and C the analogous column count. In this digital idealization each run is one independent stroke segment, with no inter-row joins or path optimization. Every row run contributes exactly two vertical boundary edges, and each column run contributes two horizontal edges, hence P=2(R+C). A 90-degree transpose exchanges R and C. With only these two orientation choices the minimum ideal segment count is min(R,C). It is not determined by their sum unless their balance is known.

Enumerate all 65,535 nonempty binary masks; filter connected. Group by exact (A,P); compare min(R,C). An independent reference grows all connected sets from singleton grid cells, counts runs directly by scanning rows/columns, and checks the perimeter identity and class gap. Every possible nonempty connected mask is reachable via connected submask growth and duplicates are eliminated within size layers.

## Results
11,506 connected masks occupy 55 area/perimeter cells. 7,672 masks have unequal row and column counts. 27 cells containing 9,419 connected masks allow multiple minimum run counts. Largest gap in this finite grid is two segments. Two masks each have A=9 and P=20: mask 3871 has R=3,C=7; mask 64200 has R=C=5. Their best orthogonal counts are 3 and 5, respectively. The examples are artificial nonfunctional decorative motifs, supplied as text grids in RESULTS.json. No actual start/stop event, surface quality, material property, printing time or cost is measured by these numbers. Within the stipulated model, P yields the sum of the counts but not their optimum.

## Near-term feasibility and material/resource assumptions
The virtual audit needs only an existing computer and Python 3, zero incremental software or material cost and seconds of local computation in this run. No printer ownership assumed. Optional future benign flat motif would require ordinary compatible thermoplastic, desktop material extrusion access, a suitable digital model/slicer and independent dimensional inspection; hardware, consumable quantities, sample cost and print time are unknown and no purchase or printing is requested. The digital grid uses dimensionless pitch h. If a future design had a nominated physical pitch, a one-pixel feature is h and outer extent at most 4h, but those are *nominal geometry*, not evidence that a printer reproduces them or meets a tolerance. Minimum printable feature and tolerances depend on machine/material/geometry and remain unknown. A no-cost alternative is digital orientation audit or a simple paper sketch. Desktop extrusion is not nanofabrication; no safety-critical part or real setting proposed.

## Interpretation and falsifier
Continuous curved/interconnected paths, multi-pass shells, diagonal rasters, travel minimization, cooling or seam placements may alter physical performance; optimizing this proxy alone is not process qualification. A larger count is not necessarily lower quality or longer fabrication time. The finite claim is falsified by a mismatch in connected-set enumeration, perimeter relation or witness count. Any real fabrication interpretation needs independently qualified measurements. Approximate optimization of a harmless miniature design can begin by retaining anisotropic metrics rather than just total perimeter. This relates to prior geometry and toolpath proxies without duplicating them or implying physical causal dependencies. Original-to-MMM bounded illustration, not a scientific novelty claim.

## Reproduction
Run MMM-MAT-028-CODE.py and MMM-MAT-028-TEST.py with Python 3. Three verification groups pass including independently grown connected sets. No certified properties, fabrication, expert review or real machine commands.
