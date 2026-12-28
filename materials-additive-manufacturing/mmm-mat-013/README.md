# Pairwise fit feasibility does not guarantee batch interchangeability

**SHS release MMM-MAT-013 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — digital miniaturization methods note, 2026-12-27. research note, not peer reviewed.

## Motivation and scope
Moylan et al., *An Additive Manufacturing Test Artifact* (2014, [NIST](https://doi.org/10.6028/jres.119.017)), show the importance of measuring actual process capabilities and error sources. This paper does not reproduce their test artifact or use their measurements. We consider only abstract one-dimensional digital compatibility of benign, non-load-bearing label tokens and openings; no physical object is designed or printed. Hall's matching condition ([Cornell lecture notes](https://pi.math.cornell.edu/~levine/18.312/alg-comb-lecture-16.pdf)) supplies an independent mathematical criterion.

## Model
Three tokens and three openings; dimensions are artificial integer codes 1–4, each side a sorted multiset with replacement (20 possibilities each). Edge (i,j) exists iff 0≤opening_j−token_i≤1. The interval, including zero, is purely a declared numerical relation, not a recommended real clearance. Enumerate 400 multiset pairs and all six bijections. Compare global complete matching, full interchangeability (all nine edges), and local non-isolation (each object has at least one counterpart). Check every nonempty token subset against Hall's cardinality condition independently, and test sorted pairing. No deformation, interference, roughness, orientations, material swelling, measurement error or assembly forces.

## Results
84 cases admit a complete matching, of which 19 admit all pairwise fits. Another 38 have no isolated vertices but no complete matching; 278 have an isolated vertex. The three exclusive categories sum to 400; universal fit is a subset of complete matching. Example tokens (1,1,2) and openings (1,3,3): both size-1 tokens can use only the size-1 opening, and the size-2 token can use either size-3 opening. Each side is locally covered but the two size-1 tokens have only one neighbor, so no bijection exists. This is a digital feasibility demonstration and not a measured manufacturing reject rate. Sorted matching agreed throughout the limited grid; general nonuniform compatibility need not obey sorted matching.

## Limits and feasible next digital step
Actual clearance, usable feature size and tolerance depend on geometry, printer, process, material, measurement uncertainty and desired function. Numerical labels are unitless; even treating them as fractions of millimeters would not establish a real tolerance. A free offline diagnostic can report isolated components, complete matching, subset conflicts and universal interchangeability separately once independently qualified dimension/compatibility data exist. An alternative is a common nominal geometry checked with measured tolerance distributions; no physical instructions or certified properties are offered. Near-term feasibility: existing general-purpose computer and free Python 3 standard library, no printer or consumables, no purchase or live machine control. 400 finite cases; actual operator time and electricity unmeasured, zero additional material cost conditional on existing computer. Physical cost and minimum feature size unknown, not estimated; free alternative is manual compatibility matrix or open-source spreadsheet. Desktop printing capability is not nanofabrication. Falsifier: disagreement of exact matching and subset-cardinality oracle in this grid; transfer to actual benign assembly requires qualified metrology and fit testing. No safety-critical use or commercial commitment. Original-to-programme analysis, no scientific novelty claim.

## Reproducibility
Run python3 MMM-MAT-013-CODE.py and python3 MMM-MAT-013-TEST.py. Three mathematical cross-checks pass. No real-world measurement or expert peer review.
