# Four-cell occupancy and single-cell-loss orientation distinguishability in miniature decorative grids

**SHS release MMM-MAT-038 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal digital design note — 2026-12-28.** No printed specimen, reader, mechanical part, or empirical performance.

## Abstract
Among all 1,820 four-occupied-cell masks on a 4×4 grid, 28 have rotational symmetry and 1,792 have four distinct quarter-turn orientations. Every nonsymmetric mask also retains distinguishable orientations under at most one lost occupied cell in the ideal known-grid model. Separate bitmask enumeration and exact observation-set comparisons verify the result. Equal occupied area does not identify orientation ambiguity.

## Sources and scope
Garrido-Jurado et al. (2014), *Pattern Recognition* 47:2280–2292, [doi:10.1016/j.patcog.2014.01.005](https://doi.org/10.1016/j.patcog.2014.01.005), use rotation-aware bit distances in fiducial-marker design. NIST's [additive manufacturing test artifact overview](https://www.nist.gov/el/intelligent-systems-division-73500/production-systems-group/nist-additive-manufacturing-test) distinguishes nominal geometry from actual measured build geometry. The finite inventory in this note is independently constructed, not a copy of a marker dictionary, and does not establish recognition under physical occlusion or manufacturing errors.

## Methods
Enumerate every size-four subset S of a 16-cell square grid, fixed and registered, with no translation or reflection. Let R denote quarter-turn rotation. Compute the minimum Hamming distance |S symmetric-difference R^k S| over k=1,2,3. Nominal orientation is unique iff this distance is positive. An observation may preserve the four cells or delete exactly one, with no additions. Two equal-weight distinct sets have overlapping one-loss observations iff they differ by exactly two cells; a minimum distance at least four suffices for unique orientation in this model. Test all masks with a separate bitmask matrix rotation and directly intersect the four orientation-specific observation sets. For a 90-degree turn every orbit has length four: a nonzero disagreement for a weight-four set must involve at least two partially populated orbits, each contributing at least two differences. For a half-turn each orbit has length two, and even total occupancy again requires an even number of partial orbits. Hence nonzero distance cannot be two in this particular size/weight fixture.

## Results
The minimum self-rotation distance histogram is 0:28, 4:768, 6:768, 8:256. All 1,792 nonsymmetric occupied masks have disjoint orientation-observation sets under at most one deletion; the 28 symmetric masks are already ambiguous before loss. These are counts of positioned masks, not inequivalent patterns modulo rotation or a dictionary distinguishing different pattern identities. The proof explains the absence of minimum distance two, and an independent oracle verifies the entire histogram and one-cell-loss condition.

## Near-term feasibility and falsifier
This is a digital screening tool for harmless decorative orientation labels on miniature nonfunctional objects, not a structural or safety label. Resources: existing computer, Python 3, code and result files; no extra digital material purchase. If a printer and compatible ordinary thermoplastic are already available, an unvalidated illustrative representation is a planar 4×4 motif with pitch g and nominal marked-cell width w≤g. For example g=2 mm gives 8 mm overall extent, w=1 mm gives a nominal 1 mm cell feature; neither guarantees printability or reliable reading. Thickness, color/relief choice, position tolerance, physical reader resolution, machine time, material and price are unmeasured/unknown. No machine use requested. Optional paper mockup or offline bitmap simulation is a free or low-cost alternative conditional on existing supplies. Falsification of the finite claim: any pair of rotations of a nominally nonsymmetric four-cell mask with identical allowed observation; physical validation would require independent measurement and can fail due to merging, missed registration, rotation, nonuniform shrinkage, extra errors or reader limitations.

## Discussion
Single-cell deletion is a stipulated error channel, not a physical occlusion model. Distinguishing among different markers, uncertain grid registration, orientation-independent appearance, reflection, and multiple defects would be separate problems. The result cannot certify any manufacturing resolution, customer-facing marker, or safety-critical identification. A simple offline preflight can enumerate a proposed decorative pattern's orientation ambiguity before CAD or printing.

## Reproducibility
Python 3 standard library; CODE.py produces RESULTS.json, TEST.py validates independent matrix rotation, bitmask histograms and all allowed observation sets. Byte-identical replay. Same-author independent algorithm, not external engineering review.
