# Degree sequence and triangle count do not identify spanning-tree multiplicity: an exhaustive six-vertex audit

**SHS release MMM-MAIN-078 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal graph-theory note — 2026-12-29.** No network availability, deployment, or empirical systems claim.

## Abstract
For labeled simple connected graphs on six vertices and seven edges, we exhaustively compare the number of spanning trees within classes sharing sorted degree sequence and triangle count. Among 6,435 graphs, 5,700 are connected, belonging to 15 summary classes. Two classes have multiple spanning-tree counts. An independent enumeration of five-edge tree subsets exactly verifies all classes. The result illustrates the limits of local summaries in identifying a global combinatorial invariant.

## Source and interpretation
David P. Williamson's Cornell [Spectral Graph Theory lecture 6](https://people.orie.cornell.edu/dpw/orie6334/Fall2016/lecture6.pdf) states Kirchhoff's matrix-tree theorem: the determinant of a principal cofactor of the graph Laplacian equals the spanning-tree count. This is established mathematics. We use it for a small reproducible classification, not a novelty claim about graph theory.

## Methods
Fix labeled vertices 0,...,5 and choose seven of the 15 possible undirected edges. Construct L with degrees on the diagonal and minus one for edges off the diagonal. Evaluate the 5×5 principal cofactor by the signed permutation formula using integer arithmetic. Retain exactly graphs with positive tree count (connected). Group by sorted degrees and number of triangles. Record within-group histograms; graphs are labeled, not isomorphism classes. Independently enumerate all five-edge subsets of each graph: a cycle-free five-edge forest on six vertices is a spanning tree. Union-find checks acyclicity. A separate adjacency-intersection formula counts triangles; compare the complete class histograms.

## Results
Of 6,435 edge sets, 5,700 are connected; the 15 classes include two that admit distinct tree counts. For degree sequence (1,2,2,2,3,4) and two triangles, witness graphs have eight and nine spanning trees. Their edges and the full histograms are supplied. Both numerical methods agree exactly; replay is byte identical.

## Discussion and falsifier
Tree multiplicity counts distinct spanning subgraphs, not edge-disjoint trees, reliability, throughput, route cost or actual failure resilience. Degree and triangle counts are useful descriptors but insufficient for this particular invariant. Additional graph summaries, constraints or explicit topology could identify it; the finite study does not characterize general necessary and sufficient summaries. A computational counterexample to either full histogram or matrix-tree count under the stated restrictions falsifies this audit. An offline graph QA tool can retain the actual adjacency structure where a tree count is required and avoid treating summary equality as graph equivalence.

## Reproducibility
Python 3 standard library. CODE.py emits RESULTS.json; TEST.py independently enumerates actual tree subsets, all classes and witness counts. Separate same-author algorithmic check; no external peer review or source data redistributed.
