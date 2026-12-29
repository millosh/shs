# The trade-off between part count and distinct module sizes in miniature decorative masks

**SHS release MMM-MAT-044 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — formal materials/additive manufacturing design note, 2026-12-29. research note, not peer reviewed.

## Background
Yang and Zhao (2023), [Part Consolidation and Assemblies](https://doi.org/10.31399/asm.hb.v24A.a0006949), and Kwon et al. (2025), [Part consolidation and decomposition in redesign for additive manufacturing](https://doi.org/10.1016/j.addma.2025.105044), distinguish consolidation and decomposition in redesign. These studies motivate separately stating design objectives. Our nominal nonoverlapping rectangular modules are a toy design-space preflight for decorative tiles, not a claim about real manufacturing cost or optimal process parameters. Part count and number of distinct dimensions are separate proxies; a small reusable inventory of sizes may conflict with minimizing part count.

## Methods
Enumerate all 12870 eight-cell masks within a 4×4 grid, retaining shared-edge-connected masks. A legal piece is an axis-aligned filled grid rectangle inside the mask. A partition covers every cell exactly once; rotation is permitted so type is its unordered pair of side lengths. All pieces share stipulated material and thickness, with no assembly clearance or overlaps. Recursively choose first uncovered cell, test each contained rectangle including it, and collect all feasible pairs (piece count, set of types); depth at most eight. Calculate unrestricted minimum part count and minimum using exactly one type, guaranteed feasible by unit squares. Independently enumerate all 4140 set partitions of eight indexed occupied cells and test whether every block fills its bounding box.

## Results
1474 connected masks. For unrestricted minimum vs one-type minimum, counts are: (1,1):6; (2,2):8; (2,4):80; (3,4):380; (3,8):236; (4,4):350; (4,8):414. Thus 1110 incur additional nominal parts when restricted to one type; largest increase is 5. Example:
```
####
###.
.#..
....
```
A 3×2 rectangle and two single squares achieve 3 pieces and 2 types; the only one-type solution size is eight single squares. The attainable nondominated pairs are (3 parts,2 types) and (8 parts,1 type), with neither universally preferred. Both algorithms agree across the grid. This is a distinct inventory-dimension constraint, not an overlap-versus-partition comparison.

## Feasibility and limitations
Offline preflight requires only existing computer, Python 3 standard library and seconds of bounded computation. Example illustrative pitch p=5 mm and thickness t=1 mm, not printer specifications. Nominal union area 8p²=200 mm², volume 8p²t=200 mm³ in both alternatives; minimum nominal feature p, physical clearance and tolerance unknown. No printer presumed. For a possible future decorative display only, ordinary compatible thermoplastic, existing calibrated desktop extrusion printer, slicer and measurement equipment would be needed; costs, time, shrinkage, minimum printable width, actual stock sharing, seam gap, adhesion and waste unknown. No hardware or purchase required; paper tiles or digital depiction are free/low-cost alternatives from existing resources. Mature desktop extrusion is distinct from research-grade nano-fabrication. No physical manufacturing performed. This excludes critical mechanical, medical, electrical and other safety-relevant uses. A single-piece decorative design may be preferable if reuse is not an objective. Falsifier: legal one-type partition with fewer than eight pieces for the witness or a mismatch with independent enumeration. Actual feasibility requires separately qualified process data; no material-property or novelty claim.

## Reproduction
python MMM-MAT-044-CODE.py > MMM-MAT-044-RESULTS.json; python MMM-MAT-044-TEST.py. Same-author alternative exact check, external review pending. Public sources checked 2026-12-29.
