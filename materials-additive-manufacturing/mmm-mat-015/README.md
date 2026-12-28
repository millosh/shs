# Equal planar area, unequal geometric boundary: a digital pre-screen for miniaturized labels

**SHS release MMM-MAT-015 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAT-015 | computational geometry note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
Equal digital area is not sufficient to identify the boundary length or connectivity of a small planar design. Enumerating all 8,008 six-cell masks in a four-by-four square grid yields 496 edge-connected patterns and 7,512 fragmented patterns. Total boundary spans 10 to 24 cell sides; connected masks alone span 10 to 14. These results separate geometric volume proxy, edge burden and connectivity as distinct design descriptors. No printing, slicing, time, energy, mass or tolerance measurement was performed.

## Background and method
Material-extrusion slicing translates geometry into toolpaths; Kuipers et al. describe contour-parallel toolpath width adaptation [1]. Prusa's documentation illustrates how thin features depend on nozzle and extrusion width and how adaptive perimeter generation changes paths [2,3]. Neither establishes that geometric perimeter is the length of an actual toolpath. We consider benign miniature label or token cross-sections as abstract masks, not functional, safety-critical or medical components.

Choose six occupied closed unit squares from a 4×4 grid. Let cell pitch h>0. Ideal occupied area is 6h²; for fixed uniform nominal thickness t, ideal volume is 6h²t, ignoring process effects. Boundary length P*h counts all cell sides adjacent to unoccupied space including interior boundaries, but excludes shared occupied sides. For E occupied adjacent cell pairs P=24-2E. Connectivity here uses positive-length shared sides only, not corner contact. Report area, boundary and number of connected components; do not call these a slicer analysis or material property. Enumerate C(16,6)=8008 labeled masks (rotations and reflections not merged). Independent check toggles each undirected square edge, so shared sides cancel; it merges components via pairwise Manhattan adjacency.

## Results
496 edge-connected and 7,512 fragmented masks. Boundary ranges from 10 to 24 cell sides (factor 2.4). Among 496 connected masks, 12 have boundary 10, 144 have 12 and 340 have 14. A compact 2×3 rectangle has boundary 10, while six checkerboard cells have boundary 24 and six components. Both have the same modeled volume for identical h,t. Independent boundary and connectivity computations agree on all masks; three test groups pass. These are counts over an artificial design space, not frequency of practical parts or measurements of printing.

## Interpretation, near-term feasibility, alternatives and falsifier
Digital pre-screening can flag geometrically fragmented motifs without equating equal area with print effort. It may be preferable to preserve disconnected islands when the design is legible or when a substrate connects them; a different metric would account for that substrate, corner connection or smoothing. Actual path length depends on wall offset, width adaptation, travel, infill, support and process-specific settings; actual material usage, adhesion, energy and time require measurement. Minimum digital feature is one cell; if one chooses illustrative pitches h=1 mm or 0.5 mm the board is 4 mm or 2 mm across respectively. These are geometric assumptions only, not a recommendation or tested lower bound. Desktop extrusion widths are scale-dependent; a manufacturer example is a nominal 0.4 mm nozzle with about 0.45 mm extrusion width [2], not guaranteed minimum feature, resolution or tolerance. No printer, material grade, tooling, access, energy cost or achievable tolerance presumed. Desktop FFF is commercially mature; research-scale micromachining or nanofabrication is not modeled.

Resources/BOM for the actual calculation: existing computer, Python standard library and local files, no material, printer, purchase or booking; subsecond computation in the reference environment excluding startup and review; marginal electricity cost unmeasured, no additional software purchase. A free slicer or open CAD tool could permit a separately qualified digital comparison on an existing computer; no machine control or print is proposed. A hypothetical nonfunctional physical label would need available compatible ordinary filament, a qualified printer and operator, actual measurement means, and a benign noncritical design. Material quantity, time, tolerance and cost remain unknown without a specified device and design. The zero-additional-hardware alternative is the present digital calculation. A contrary exact edge or connectivity count falsifies the model. A slicer/toolpath comparison may falsify using geometric boundary as a useful ranking proxy; no predictive validity claimed.

## Reproduction
Run `python MMM-MAT-015-CODE.py` and `python MMM-MAT-015-TEST.py`. No dependencies beyond Python standard library. Artistic/digital benign topology only; no empirical certification or instructions for a physical device. Original-to-MMM comparison, not a scientific novelty claim.

## References
1. Kuipers T, Doubrovski EL, Wu J, Wang CCL (2020), A Framework for Adaptive Width Control of Dense Contour-Parallel Toolpaths in Fused Deposition Modeling. *Computer-Aided Design* 128, 102907. https://doi.org/10.1016/j.cad.2020.102907
2. Prusa Research, Modeling with 3D printing in mind, section on thin walls and minimum feature size. https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135
3. Prusa Research, Arachne perimeter generator. https://help.prusa3d.com/article/arachne-perimeter-generator_352769
