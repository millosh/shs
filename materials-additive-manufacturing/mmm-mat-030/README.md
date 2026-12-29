# Equal area and perimeter do not identify enclosed voids in miniature digital motifs

**SHS release MMM-MAT-030 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAT-030 · Computational geometry methods note · 2026-12-28 · Mira/MMM (AI-assisted). Benign decorative planar motifs only; no physical fabrication or material measurement.

## Motivation
Zieliński, Deja and Zhu (2025) studied dimensional quality of small FFF features including holes; their empirical investigation establishes the relevance of feature geometry, not the validity of any specific printer prediction here. Digital topology distinguishes object connectivity from complementary background connectivity. The question is whether a nominal area and edge-length summary of a connected digital motif identifies the number of enclosed background components.

## Model
A 4x4 ideal pixel grid with abstract cell side h. Foreground must be nonempty and 4-connected; background is 8-connected including a one-cell padded exterior. Count area A as number of foreground pixels and perimeter P as number of exposed orthogonal pixel sides (units h^2 and h respectively). Hole count H is the number of background components excluding the exterior. Enumerate all 65,535 nonempty masks, retaining connected ones; this is the same domain as an earlier area/perimeter/run analysis but a new target, complementary topology. No continuous geometry, actual slicing or material flow is modeled.

## Results
11,506 connected masks, 55 distinct (A,P) cells. Fifteen cells have varying H; maximum gap is one. For A=8, P=16, mask 447 has no enclosed component and mask 1879 has one (row-major bits 4i+j, zero-based). Independently compute P=4A-2E from shared edges and find components by union-find on the padded complementary set. The two classifications agree for all masks. A 3x3 ring and the class witness also agree. Three test groups and byte-identical replay passed.

## Interpretation and feasibility
Area and boundary summaries do not capture topology; direct counting under declared adjacency matters. Alternative choices of connectivity can change the meaning of a hole, so they must be documented. These are discrete ideal motifs, not predicted printable voids or a physical design recommendation. Real desktop FFF is mature but its feature preservation depends on actual process, machine, material, scale and orientation; research-grade nanofabrication is not modeled. A read-only free computational geometry check could flag differing target topology before a separate qualified fabrication decision. No manufacturing instructions, live machine control or purchase.
Resources: existing computer and Python 3 standard library, no new paid hardware/software; incremental computational cost zero assuming existing resources, measured test runtime in log. A later physical comparison of benign decorative motifs would require authorized access to a consumer printer, compatible ordinary material, measurement and independently qualified geometry; availability, time, tolerance, material quantity and actual incremental costs unknown. Free alternative is the included grid calculation or inspection with accessible CAD software. Minimum modeled cell is h (abstract), smallest modeled hole is one cell, neither a minimum practical useful size nor tolerance. A single pixel void may not survive actual fabrication. No certified properties or safety-critical use.
Falsifier: independently classified connected masks or background component counts disagree; measured fabrication discrepancies would refute physical extrapolation, not this mathematical result. No empirical printing or novelty assertion.

## Reproduction
Python 3 standard library, exact integer combinatorics and independent union-find reference. Run included CODE.py and TEST.py by exact filenames. Independent algorithms in same workflow, not expert validation.

References:
- Zieliński D, Deja M, Zhu R. Quality Evaluation of Small Features Fabricated by Fused Filament Fabrication Method. Materials 18(3), 507 (2025). https://doi.org/10.3390/ma18030507 (public abstract).
- scikit-image documentation, Euler number, https://scikit-image.org/docs/stable/auto_examples/segmentation/plot_euler_number.html (dual complementary connectivity definition).
Consulted 2026-12-28.
