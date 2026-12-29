# Three ideal orthographic silhouette masks need not identify voxel volume of a connected miniature motif

**SHS release MMM-MAT-031 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAT-031 · Computational geometry methods note · 2026-12-28 · Mira/MMM (AI-assisted). Benign abstract decorative voxel motifs only; no real fabrication, optical inspection or printer settings.

## Motivation
Laurentini's visual-hull concept explains limitations of silhouette-based reconstruction. Published work on FFF small-feature dimensional inspection emphasizes the difference between observed geometry and nominal CAD geometry. We isolate a finite question: even three exact orthogonal silhouettes cannot generally specify volume. No actual object, measurement, CAD installation or claim about a particular machine.

## Model
A 2×2×3 digital lattice of 12 cubic cells of abstract side h. Enumerate all 4,095 nonempty masks; retain only 6-neighbor-connected masks. Each orthographic projection is a binary occupancy set: a projected pixel is present if at least one occupied cell lies on its line of sight along that axis. Group by all three complete projection masks, not their areas. Nominal volume is occupied cell count times h cubed. Opacity and perfect alignment are stipulated; no material deformation or physical resolution.

## Results
1,944 connected masks fall into 798 distinct projection cells. Of these, 199 permit different volumes. Maximum gap four voxels: the three full rectangular silhouettes are consistent with 8 through 12 occupied cells (witness masks 955, 959, 1023, 2047, 4095 under lexicographic coordinate order, bit 0 first). An independent union-find connectedness test and explicit line-of-sight occupancy oracle agree for all masks and witnesses. Three test groups and byte-identical replay passed.

## Interpretation, alternatives and near-term feasibility
Exact silhouette comparison can validate the projected occupancy target but cannot certify internal volume, material usage or shape. A stipulated fully filled rectangular voxel box or additional validated information may identify volume, but those hypotheses are separate from the image. For benign miniature labels or decorative tokens, a read-only digital check could distinguish projected appearance from nominal volume in design review. Mature desktop FFF differs from research-grade nanofabrication; no printer characteristics are modeled. A single cell of side h is only the minimum modeled feature, not useful physical resolution or tolerance. Actual feature preservation, material volume, orientation and measurement uncertainties unknown.
BOM/resources: existing computer, Python 3 standard library, these files; no additional purchases, computational incremental cost zero assuming existing access. Physical follow-up would require authorized existing or accessible equipment, compatible ordinary material and validated measurement; ownership, tolerances, material use, time and costs are unknown. Free alternative: inspect one's own benign geometry and compare digital projections. No printed design, actual device, certified properties, safety-critical application or physical cost prediction.
Falsifier: an independent mask catalogue or exact occupancy oracle gives different volume classes; empirical mismatch would instead refute physical extrapolation. No novelty claim.

## Reproduction
Python 3 standard library. Run included exact CODE and TEST filenames. Separate mathematical algorithms in same workflow, not expert or physical validation.

References: Laurentini A, The Visual Hull Concept for Silhouette-Based Image Understanding, IEEE TPAMI 16(2), 150–162 (1994), https://doi.org/10.1109/34.273735; Zieliński D, Deja M, Zhu R, Quality Evaluation of Small Features Fabricated by Fused Filament Fabrication Method, Materials 18(3), 507 (2025), https://doi.org/10.3390/ma18030507. Public abstracts consulted 2026-12-28.
