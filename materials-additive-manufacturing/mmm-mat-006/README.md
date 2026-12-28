# Mixing in-plane orientations improves ideal miniature token layout: six exact grid certificates

**SHS release MMM-MAT-006 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-006 | Materials, accessible additive manufacturing and miniaturization | 2026-12-27 | Modeled geometry methods SHS-reviewed research note, not printed or certified.

## Abstract

For a rectangular array of identical small benign tokens, using only a regular grid of one orientation can underutilize a bounded planar region. We compare two uniform-grid orientations against mixed 90-degree integer-grid packing of identical padded 3×2 rectangles. Across six boards, a constructive search reaches the independent area upper bound; mixed orientations improve regular-grid occupancy on five. On a 5×5-unit board, two tokens on either regular grid become four in a mixed layout. This is an exact ideal geometry result, not a claim about physical print yield, cost savings or attainable desktop resolution.

## Source context

Oh, Witherell, Lu and Sprock (2020) review nesting and scheduling in additive manufacturing, distinguishing planar build-surface arrangements from three-dimensional build-volume packing and identifying permitted part rotations as a separate problem dimension. The UK's MASAAG Paper 124 discusses why physical part location and spacing can matter in material extrusion; support geometry and thermal effects distinguish real printing from ideal planar packing. Our fixture uses these established distinctions, not a new nesting algorithm or empirical print study. No aircraft, structural or critical components are considered.

## Method

Define a bounded W×H integer-unit region and padded rectangles of 3×2 units, allowed also 2×3 by in-plane rotation. Edges align to the grid; no overlap or overhang. Padding reserves an illustrative footprint, not a calibrated manufacturing clearance. Compare regular aligned grids of a single orientation, max(floor(W/3)floor(H/2), floor(W/2)floor(H/3)), with an exhaustive memoized search. Select first unprocessed cell in row-major order, either leave it empty or place a fitting rectangle anchored at that cell, recursing over a finite occupied/processed bitmask. Because any rectangle covering the first available cell must start there if not already placed, this enumerates grid layouts; an independent optimality certificate is more direct: nonoverlapping rectangles each occupy six cells, so floor(WH/6) is a universal upper bound. A separate coordinate-set verifier checks all locations and pairwise disjointness; whenever a witness reaches the area bound, optimality follows even without trusting the search.

## Results

| Board units | Best regular grid | Mixed witness | Area upper bound | Reserved area |
|---|---:|---:|---:|---:|
|5×4|2|3|3|90%|
|5×5|2|4|4|96%|
|6×5|4|5|5|100%|
|7×5|4|5|5|85.71%|
|6×6|6|6|6|100%|
|7×6|6|7|7|100%|

Mixed witness placements are explicit in RESULTS.json. The area bound holds for each and the independent checker validates disjointness and bounds. The comparison baseline is a regular grid, not every possible single-orientation irregular layout. Reserved area includes padding and is not material area. At fixed token count, geometry does not itself reduce volume of the tokens.

## Interpretation, resources and near-term feasibility

The result supports a zero-additional-cost layout feasibility precheck when a common grid is a relevant constraint. An illustrative unit of 2 mm gives a padded rectangle 6×4 mm; an ideal solid 5×3 mm token inside it with 0.5 mm clearance per edge would nominally reserve 1 mm between immediately adjacent token edges. A stipulated 1 mm uniform thickness yields 15 mm³ ideal volume per token, excluding any support, brim, waste or actual material error. No such geometry has been printed: the minimum useful feature size and machining/printing tolerance remain unknown; those dimensions are examples, not specifications.

- Resources: existing computer with Python 3 (standard library, execution in seconds), free 2D drawing or paper layout alternative. No printer, physical material or additional cost for this analysis.
- Future illustrative non-safety-critical token only: ordinary thermoplastic, compatible independently available desktop material-extrusion machine and dimensional measuring instrument would be required to investigate actual performance; material type, amount, instrument uncertainty, machine availability, printer time and incremental cost are unknown. No purchase or operation is recommended.
- A desktop printer's in-plane rotation may affect anisotropy, path planning, adhesion, support, clearance, heat accumulation, quality or measurement. These are not calibrated here. Reserved area is not print speed, energy, yield or actual waste. Research-grade micro/nanofabrication is distinct and not inferred from this model.

Alternative: larger layout region, different padding, offset nesting, no rotation where performance depends on direction, flat paper layout or simply fewer parts. Falsifier: a witness overlaps, exceeds a boundary or violates the padded size, or model-specific physical transfer fails when qualified geometry/spacing evidence contradicts the assumption. A physically achieved part dimension cannot be inferred from integer-grid fit. No critical structural, medical, electrical, pressure or safety-related use.

## Reproduction and references

Python 3 standard library; six finite cases, at most 1045 memo states per board, independently verified placement certificates and area bounds, three test groups, deterministic replay. Not empirical metrology or expert peer review.
- Oh, Y., Witherell, P., Lu, Y., Sprock, T. (2020). Nesting and Scheduling Problems for Additive Manufacturing: A Taxonomy and Review. Additive Manufacturing 36, 101492. https://doi.org/10.1016/j.addma.2020.101492 ; open author manuscript https://pmc.ncbi.nlm.nih.gov/articles/PMC13235277/ — dimensionality and rotation taxonomy.
- Ministry of Defence, MASAAG Paper 124 Issue 2, section 7.3.5.4.3 (part location), https://assets.publishing.service.gov.uk/media/6380b093d3bf7f153eedbe8e/MASAAG_Paper_124.pdf — public general material-extrusion context only, no safety-critical design transfer.
