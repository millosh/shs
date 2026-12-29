# Nominal connectedness can fail under a digital erosion allowance for miniature decorative motifs

**SHS release MMM-MAT-022 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Digital geometry methods note · version 0.1.1 · no fabrication

## Motivation and model
Scikit-image's erosion documentation defines a neighborhood minimum operation, which reduces foreground extent (https://scikit-image.org/docs/stable/api/skimage.morphology). We use a discrete geometric erosion as a deliberately artificial robustness screen, not a printing error model. Two 5×5-cell squares are joined by a centered rectangular decorative bridge of width w=1..5 cells and span g=1..5 cells. The background is empty. Apply square Chebyshev neighborhoods of radius r=0,1,2 cells; a cell survives only if the whole neighborhood is occupied. Check edge-connectedness of the two original square centers. All 75 width/span/radius combinations are synthetic. No actual manufacturing process or strength criterion is represented.

## Results and independent check
All 75 nominal masks connect the square centers; 45 retain that connection under the respective erosion (25 of 25 at r=0, 15 of 25 at r=1, 5 of 25 at r=2). An exact criterion for this family is w≥2r+1. A path must cross a bridge column, which retains a contiguous interior of width w−2r when positive; when the criterion holds, the central row of the two pads remains connected along the bridge. Different spans do not change this topological condition under the stated erosion. The independent cross-section oracle checks all cases against neighborhood enumeration and flood fill. This differs from equal-area or nominal component-count comparisons: the question is persistence of a defined connection under geometric perturbation.

## Near-term feasibility and resources
Free digital pre-screen using Python standard library on existing compute (actual test time in log). No printer, hardware purchase, consumable, booking, wet work or machine operation. Illustrative cell pitch h=0.5 mm, radius-one allowance is 0.5 mm in this digital metric, with minimum nominal bridge width 3h=1.5 mm under the stipulated criterion; radius two gives 5h=2.5 mm. These are model values, not minimum printable resolution, measured process tolerances or certified feature sizes. For actual benign visual markers, compatible equipment and ordinary approved thermoplastic plus measured dimensional deviations would be needed; available resources, amount, prices, energy, time and achievable accuracy unknown. Zero extra hardware cost for this digital study if an existing computer is available; electricity cost unknown. Free alternatives are change the graphic to use separate motifs on a backing, or evaluate the motif on a digital screen. Neither is a safety-critical design.

## Limits and falsifier
Actual material extrusion may have nonuniform offsets, positive rather than negative errors, anisotropy, curvature, layer interactions or bonding to a substrate. Square erosion may be unduly conservative or inappropriate. The modeled topological connection says nothing about mechanical integrity or physical print success. Falsifier: a mask within the stipulated family violates the analytic criterion or the independent oracle disagrees. An observed process not bounded by the assumed digital erosion would invalidate application to that process. No nanofabrication or certified property claimed. Possible read-only CAD raster pre-screen for benign decorative motifs; original-to-programme finite geometry, not a scientific novelty claim. Accompanying Python code and test reproduce all cases.
