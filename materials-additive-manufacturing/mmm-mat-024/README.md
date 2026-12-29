# Orientation-sensitive vertical-adjacency proxy for connected miniature decorative pixel motifs

**SHS release MMM-MAT-024 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAT-024 | Materials science and accessible additive manufacturing | 2026-12-28 | Digital geometry methods research note.

## Abstract
A finite 3×3 planar pixel-mask model isolates orientation sensitivity in a simple vertical-adjacency score. Of 511 nonempty masks, 218 are four-neighbor connected. Across four orthogonal orientations, 170 connected masks change score, and 152 have at least one zero-score orientation. This is an exact digital comparison, not validated support demand, slicer output, printability or material strength.

## Context
Su et al. (2025), “Additive manufacturing-by-design for support structures: a critical review,” International Journal of Extreme Manufacturing 7 052002, DOI 10.1088/2631-7990/add4d2, https://iopscience.iop.org/article/10.1088/2631-7990/add4d2; Langelaar (2018), “Combined optimization of part topology, support structure layout and build orientation for additive manufacturing,” Structural and Multidisciplinary Optimization 57, 1985–2004, https://link.springer.com/article/10.1007/s00158-017-1877-z (abstracts consulted 2026-12-28). These establish orientation and support as relevant design constraints, not the validity of the proxy here. Actual processes vary by material, gravity, bonding, allowed overhang, bridging, layer height, printer and slicer. Alternative interpretations include treating the score as a purely combinatorial run-start count, or using a validated process-specific estimator instead.

## Method
Enumerate every nonempty subset of a 3×3 square grid. Retain four-neighbor-connected masks. Orient each in four cardinal directions; shift the notion of bed to its lowest occupied row. Count occupied cells above that row that lack an occupied immediate predecessor in the same column. No support volume is computed. Independent oracle merges adjacent components and counts starts of vertical contiguous runs excluding bed-contact runs. All arithmetic integer, no stochastic seed or external dependency.

## Results and independent check
218 of 511 masks are connected. 170 have distinct minimum and maximum scores; 152 admit zero at one or more orientations. Histogram of (min,max): (0,0):36; (0,1):48; (0,2):68; (1,1):11; (1,2):54; (2,2):1. Maximum spread two. Four-cell L mask at (0,0),(0,1),(1,0),(2,0) gives scores 0,0,2,1 under repeated 90-degree rotation. Same digital area and adjacency connectivity, different directional score. The independent component-merge/run-start oracle checks the histogram and witness, and a solid mask verifies zero. Replays identical.

## Near-term feasibility, resources and limitations
Free computational comparison using an existing general-purpose computer, Python 3 standard library, source and test files; runtime below one second in this bounded reference run (measured test wall time included, total machine resources unknown). A unit cell pitch p can be specified digitally; for an illustrative p=1 mm, envelope 3 mm and smallest nominal cell width 1 mm, neither demonstrated printable nor a measured tolerance. The model has exact digital coordinates only; minimum achievable physical feature, tolerance, fabrication time and material cost unknown. No printer ownership assumed. A digital-only alternative costs no additional material or hardware under existing compute access. A possible later benign decorative coupon comparison would require separately available qualified printer, ordinary approved material, slicer and dimensional measuring resource; no purchase, fabrication instruction, unsafe process, safety-critical use or empirical result proposed. Desktop process limitations are not nanofabrication. The score ignores lateral support, bridging, thermal effects, layer geometry, physical resolution and actual strength. A zero score is not a printability certificate. Falsifier: discrepancy between direct adjacency and run-start oracle, or measured process-specific validation showing the proxy lacks predictive utility. Scientific novelty not established. Reproduce with Python 3 standard library CODE.py and TEST.py.
