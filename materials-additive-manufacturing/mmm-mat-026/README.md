# Local layer travel minimization can miss a global endpoint tie-break: a finite miniature decorative-grid fixture

**SHS release MMM-MAT-026 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAT-026 | Applied materials and miniaturization | 2026-12-28 | Digital methods research note.

## Abstract
Selecting an individually shortest visit order on each layer can miss a globally better two-layer travel sequence if its end location matters to the next layer. In 400 benign artificial two-layer fixtures, an exact globally optimized ordering improves upon a deterministic layer-local greedy rule in 25. The maximum saving is two grid units; a separate state dynamic program reproduces the optimum histogram. The results are a zero-additional-cost digital screen, not observed printing performance.

## Context and alternative interpretations
Additive-manufacturing travel-path research distinguishes deposition from travel and examines order optimization [1]. Physical machines also have acceleration, clearances, height transitions, obstacles, extrusion and process constraints. We deliberately exclude those constraints and use spatial points as abstract decorative islands, not printable components. Manhattan distance is a declared mathematical proxy; a real toolhead can follow different trajectories.

## Method
Each layer has three distinct points chosen from a 2×3 rectangular unit grid, yielding C(6,3)=20 possible point sets. Start at (0,0), visit each of the first layer's points, then each of the second layer's points, without return requirement. Accumulate Manhattan distance, with zero incremental vertical cost by definition. The greedy rule selects a shortest layer-1 path and breaks ties lexicographically, then selects a shortest layer-2 path from the actual preceding endpoint. The globally optimal reference enumerates all 3!×3!=36 joint orderings for each of the 400 ordered layer pairs. A separately formulated state dynamic program minimizes distance over current position and remaining points, constrained to finish the first layer before the second.

## Results
Greedy and global lengths match in 375 fixtures; 16 have savings of one grid unit and nine have savings of two. The exact maximum saving is two. The global length histogram for units 4,5,6,7,8,9,10 is 11,50,135,130,65,8,1. For layer sets A={(0,0),(0,1),(1,0)} and B={(0,1),(0,2),(1,2)}, greedy travel length is 7 whereas a different tied optimum first-layer path ending at (0,1) leads to global length 5. Geometry and visit count are unchanged. The dynamic-programming oracle checks the full optimum histogram; results replay exactly.

## Near-term feasibility and limitations
The code uses a computer and Python 3 standard library; no hardware, filament, license, purchase or actual print is required. To use distance units under a hypothetical uniformly scaled layout with pitch p, multiply the proxy length by p, but the minimum useful pitch, resolution, tolerance, material and collision feasibility of any physical version are unknown and would need measurement and actual slicer validation. This is not fabrication-ready geometry, G-code, a build-time estimate, a proven energy saving or a recommended manufacturing process. No bill of physical materials or equipment budget is implied; this digital comparison has zero incremental software/material purchase cost if an existing computer is available and actual processing time is limited to a small finite computation. A matched starting/ending-point criterion is a possible future read-only comparison of authorized public decorative samples. Falsifier: state dynamic programming disagrees with exhaustive global lengths or the witness is not a valid tied local path. The general lesson is endpoint state propagation, not proof of specific printer superiority or novelty.

## Reproducibility and source
Python 3 standard library, CODE.py, TEST.py, RESULTS.json and TESTS.txt. [1] Sridhar et al., A bioinspired optimization strategy: to minimize the travel segment of the nozzle to accelerate the fused deposition modeling process, Bulletin of the Polish Academy of Sciences: Technical Sciences 71(4) (2023), DOI 10.24425/bpasts.2023.146236, https://journals.pan.pl/Content/127843/PDF/BPASTS_2023_71_4_3500.pdf. Consulted 2026-12-28. Source is contextual; no replication of experimental claims.
