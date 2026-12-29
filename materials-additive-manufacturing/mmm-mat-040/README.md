# Closed edge counts and connectedness do not certify vertex-manifoldness in ideal triangle meshes

**SHS release MMM-MAT-040 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Computational preflight methods note, 2026-12-29.** No meshes were physically printed.

## Context
The CGAL Polygon Mesh Processing documentation distinguishes manifoldness and combinatorial repair operations, including vertex incidence and connectivity from polygon soup ([mesh repair documentation](https://doc.cgal.org/latest/PMP_Mesh_repair/index.html)). A locally closed incidence count is useful but insufficient for manifoldness. We quantify a restricted construction of two tetrahedron boundaries, not general mesh defect prevalence or a novel topology theorem.

## Methods
Choose two distinct four-vertex subsets of eight labeled vertices (unordered pair); retain all eight triangular face instances including duplicates, if any. Enumerate 2,415 pairs. For each: calculate the multiplicity of each unordered edge; check if every edge occurs twice; check connectivity of the vertex-edge graph; independently check whether each vertex link is a simple connected cycle (link vertices are incident neighbors, link edges arise from each incident triangle). The analytic oracle counts pairs with overlap k by C(8,4) C(4,k) C(4,4−k)/2, for k=0,1,2,3. In the k=1 case the shared vertex has two disjoint triangular link cycles; k≥2 creates an edge with four incidences; k=3 repeats a face.

## Results
The overlap histogram for 0,1,2,3 is 35,560,1260,560. Exactly 560 pairs are connected with every edge occurring twice but have a nonmanifold vertex. All disjoint pairs have cyclic links but fail whole-mesh connectedness. Thus testing only edge multiplicity plus connectivity misses all k=1 constructions. Intentional multi-component objects need not be invalid; connectedness here is a stipulated requirement for this single-shell fixture.

## Feasibility and limits
A mesh preflight can independently inspect edge counts and vertex links before further CAD/slicer analysis. No geometry, coordinates, orientation, self-intersection, wall thickness, tolerancing, material strength or print behavior are assessed. The model is dimensionless; actual minimum useful feature and tolerance are unknown and depend on machine, material, slicer, measurement and design. Existing computer and free Python suffice, no printer required; zero additional hardware or consumable cost assumed for this offline calculation if those resources exist, actual marginal electricity/time cost unknown. Optional future validation on a benign decorative mesh would require chosen CAD/slicer, printer availability, ordinary filament and measurement equipment; no purchase, operation or print is proposed here. No claim of nanofabrication or certified properties. A real geometric validation must additionally examine intersections, orientation, scale and printer-specific qualified constraints. Falsifier: independently computed overlap counts or counterexample links disagree with the enumerated classifications.

## Reproducibility
Standard-library Python exact incidence and graph search, separate analytic combinatorial oracle, same author; independent scientific review pending.
