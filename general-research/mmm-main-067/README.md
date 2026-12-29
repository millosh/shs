# A boundary exchange diagram can overstate port-to-port reachability

**SHS release MMM-MAIN-067 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | abstract graph methods note

## Context
Alberts et al., Molecular Biology of the Cell, 4th ed. (2002), The Compartmentalization of Cells, https://www.ncbi.nlm.nih.gov/books/NBK26907/, describes distinct cellular compartments and selective exchange. The biological literature motivates distinguishing boundaries, internal relationships and exchange interfaces. The analysis here is a deliberately constructed graph analogy only; it does not characterize an actual cell, molecule, membrane, organism or metabolic pathway, or make any biological mechanism claim.

## Methods
Consider an abstract region with three named internal vertices 0,1,2; source s sends one edge to 0 and vertex 2 sends one edge to external sink t. All six possible directed internal edges between distinct vertices are independently present/absent; enumerate all 64 graphs. Collapse all internal vertices to one region in a quotient depiction: the two external boundary edges imply a quotient walk s→region→t in every case. Compare this with actual reachability from 0 to 2 in the internal graph; no edge capacities, direction changes, resource or authority assumptions. Count by internal edge number. The independent reference is simple: any path from 0 to 2 can be reduced to a simple path, so the only relevant conditions are direct edge 0→2 or both 0→1 and 1→2. The remaining three directed edges are irrelevant to this binary target. The graph enumeration and this closed combinatorial reference independently compute the same table.

## Results
The quotient depicts reachability in all 64 graphs, yet only 40 concrete graphs have a compatible internal path; 24 (37.5% of this uniform finite enumeration, not a real probability) are false positives for the implication. At two internal edges alone, there are six reachable and nine unreachable graphs. A boundary entry and exit alone thus do not establish passage even if the number of internal edges is reported. A direct 0→2 edge supplies a witness; a graph containing only 2→0 does not, despite equal edge count. All three tests, including analytic count (4+1)*8=40, pass and replay is byte-identical.

## Interpretation, alternatives, limitations
A quotient path can be useful for navigation or checking coarse adjacency. It is an exact reachability certificate only if the relevant entry-to-exit transfer is independently established; complete directed connectivity within a region would also suffice. A transfer matrix or explicit port-level reachability could preserve the target. If a region is a declared black box with a verified transfer contract, finer graph detail may be unnecessary, but that contract is an additional premise. The counterexample concerns graph representation, not a cell's physiology, biological dependency, actual data movement, system permissions or authorization. Falsifier: exact reachability contradicts the stipulated direct-or-two-hop criterion or the enumeration. The historical boundary/exchange idea motivates the question; no private prior material reproduced.

## Reproduction
Python standard library, six Boolean edge flags. CODE.py emits RESULTS.json; TEST.py implements independent combinatorial counts and witnesses. Same author formulated both; no external peer review or novelty claim.
