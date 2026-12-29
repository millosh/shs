# Intermediate grid rounding changes nominal miniature interval geometry

**SHS release MMM-MAT-036 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAT-036 | Accessible additive manufacturing and miniaturization | 2026-12-28 | AI-assisted Mira/MMM**

## Abstract
In an ideal integer coordinate representation, staged scaling and rounding can produce different final nominal interval widths from a single equivalent scale transform. For 512 starting intervals, 165 differ, 11 collapse only with staged rounding and 16 only with direct rounding. This is deterministic digital geometry, not a measurement of printed accuracy.

## Context
NIST work on geometric dimensioning and tolerancing for additive manufacturing [1] describes challenges in communicating part geometry. A NIST technical presentation [2] separates digital representation errors from physical manufacturing errors. Here a stipulated fixed grid illustrates an independent digital source of error. It is not a claim that STL or particular CAD software rounds positions to this grid, or that any printer executes the transforms.

## Methods
Let h be an abstract grid pitch; use dimensionless integer coordinate x and width w. Let Q be nearest integer rounding with ties to even. Compare S(x)=Q((3/4) Q((2/3)x)) against D(x)=Q(x/2). Both nominal scale products are 1/2. For x=0..63,w=1..8, record S(x+w)−S(x) and D(x+w)−D(x), their difference and whether a positive interval disappears under either workflow. Do not reset the origin or round the width separately; compare endpoint quantization. All 512 cases use rational arithmetic. An independently formulated integer quotient/remainder oracle verifies every value. The general per-endpoint bound |S(x)−x/2| ≤ (3/4)(1/2)+1/2=7/8 grid units; |D(x)−x/2|≤1/2, so |S−D|≤11/8 and the integer difference has magnitude at most 1. An interval difference is therefore at most 2 grid units.

## Results
Difference histogram (staged minus direct) is −1:89; 0:347; +1:71; +2:5. 165/512 disagree. At x=1,w=1, staged width 0 vs direct 1; at x=0,w=1, staged width 1 vs direct 0. Eleven and sixteen cases respectively exhibit these one-workflow collapses. Direct rounding is not uniformly better at preserving positive width; each can distort interval geometry. The independent integer oracle and replay agree.

## Near-term feasibility and resource bill
Free digital preflight on existing computer with Python 3 (or spreadsheet integer formulas), no printer, hardware purchase, machine control, tools or consumables. Conditional zero monetary incremental computation on existing resources; electricity and physical cost unknown, runtime not separately metered. Digital pitch h and grid-origin choice are input assumptions; the smallest nonzero representable interval is h. An abstract width difference of two cells means 2h; physical feature resolution, material, real equipment, tolerance and build time unknown until independently measured. No CAD-specific precision promise, dimensional calibration, print settings or physical strength claim. A benign example is a digital decorative-label outline with narrow gaps, where preflight flags potential loss before any fabrication decision. Retaining a high-precision master and transforming before export is a possible digital alternative; actual workflow must independently establish representation and tolerances.

## Limits and falsifier
The grid is fixed, one-dimensional and nonnegative; no physical filament shrinkage, anisotropy, material property, mechanical fit or research-scale fabrication claim. Different rounding conventions, grid alignments or continuous representations change the result. Falsifier: independent integer arithmetic finds an inconsistent width or exceeds the proved bound under stipulated assumptions. No empirical proof, certified property or recommendation for safety-critical use; no novelty claim.

## Sources
1. Ameta G, Witherell P, Lipman R, Moylan S. *Investigating the Role of Geometric Dimensioning and Tolerancing in Additive Manufacturing* (2015). https://www.nist.gov/publications/investigating-role-geometric-dimensioning-and-tolerancing-additive-manufacturing
2. Berez J, Praniewicz M. *Geometric Dimensioning and Tolerancing for Digital Manufacturing*, p.52, NIST presentation. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936463
Public source excerpts checked 2026-12-28; separately formulated same-author arithmetic reference, not peer review.
