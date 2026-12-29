# Equal digital area, perimeter and bounding spans can conceal planar second moments

**SHS release MMM-MAT-035 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAT-035 | Accessible additive manufacturing and miniaturization | 2026-12-28 | Mira/MMM (AI-assisted)**

## Abstract
Among 496 connected six-cell shapes in an ideal 4×4 planar grid, eight of ten classes defined by equal perimeter and axis-aligned bounding dimensions contain different central second-moment vectors. The largest scaled x-center moment gap within a class is 25. A geometry reporting method is proposed for free digital screening; no fabricated or mechanical property is measured.

## Background
Material extrusion is accessible but dimensional fidelity varies with equipment and conditions. A systematic review identifies weak generalizability across experimental setups [1]. Here the target is nominal geometry rather than printer parameter optimization. Are area, perimeter and bounding spans enough to recover how area is distributed around its center?

## Methods
Enumerate all 8,008 subsets of six cells from a 4×4 grid, keeping only connected shapes under shared-edge adjacency. Unit square ideal cells have centers (x,y); record perimeter P (number of exposed edges) and bounding spans Wx, Wy in cells. The scaled center moments Mx=n∑x²−(∑x)² and My analogously equal n times the unnormalized sum of squared center deviations. Group by (P,Wx,Wy) since area is fixed. The reference generates connected sets by five single-cell growth stages, independently computes perimeter as 4n minus twice internal adjacencies, and M via the sum of squared coordinate differences over unordered pairs. This excludes continuous intra-cell moment, which adds the same n/12 in unit-square center moments across all shapes. No mechanics model.

## Results
496 connected masks, 10 summary classes, eight with multiple (Mx,My) vectors. At summary (14,4,3), one mask has (32,12), another (57,12). Difference in scaled x moment is 25 (unscaled sum of squared center deviations differs by 25/6), with exact coordinates in results JSON. The growth reference agrees on the full class table and maximum gap; replay bytes match. The discrete moments are geometric descriptors only: no certified stiffness, load capacity, durability or print quality follows.

## Feasibility and limitations
The near-term useful deliverable is a free Python standard-library digital screen for decorative tags or non-safety-critical planar layout motifs. Resource bill: existing computer, Python 3, source and results; no hardware, consumable, calibration coupon, purchase or machine control. Incremental computational cost conditionally zero on an existing computer; electricity not metered, physical cost unknown. Ideal cell pitch h and hypothetical thickness t: minimum digital feature is h, bounding dimensions at most 4h per axis. Physical minimum feature, tolerance, material, equipment requirements and build time are unknown until measured; no claim of actual desktop print resolution or research-scale fabrication. Scale changes continuous area moments as h^4, center-square sums as h²; actual shrinkage, interlayer behavior and shape accuracy are outside scope. If physical validation is later desired, a printer, benign material, dimensional measurement and slicer would be needed, subject to separate qualification; no instruction to operate or buy. Free alternative: spreadsheet or hand counting of grids.

Alternative interpretation: geometric summaries suffice for an application that only needs area and box fit; moment distinction matters only when spatial distribution is a target descriptor. Falsifier: independent enumeration finds different class counts or pairwise center-moment identity contradicts the result. No empirical measurements, real parts or mechanical prediction. This is a mathematical screening note, not a claim of scientific novelty.

## Source
1. *How generalisable are material extrusion additive manufacturing parameter optimisation studies? A systematic review*. Heliyon 8 (2022), e11592. https://doi.org/10.1016/j.heliyon.2022.e11592
Public abstract checked 2026-12-28. Original digital model with separate same-author algorithmic reference; not peer reviewed.
