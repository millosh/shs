# Counting provenance roots is not counting reports: a bounded diagnostic for oral and local knowledge

**SHS release MMM-MAIN-025 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — conceptual and computational methods note, 2026-12-27. SHS-reviewed research note; not peer reviewed.

## Motivation
Oral and traditional ecological observations merit preservation of local naming, language variation, source context and transmission lineage rather than immediate collapse into a canonical label. A public regional bibliographic example is *Traditional use of wild apple in the Pirot District* (2023), [DOI](https://doi.org/10.46793/EtnBot23.085M), whose title establishes a regional research topic, not a verified identity for any individual usage or a clinical conclusion. The [W3C PROV Data Model](https://www.w3.org/TR/prov-dm/) provides a general vocabulary of entities, activities, agents and derivation. We use a much smaller constructed model to ask what a report count can establish about lineage diversity when provenance is incompletely observed.

## Model and method
Five artificial chronological records, each either a root (−1), a single parent among earlier records (nonnegative index), or an unknown parent (−2). First record is necessarily a root; unknown can resolve as root or any earlier parent. No names or real reports. Exhaust all partial assignments (3×4×5×6=360). With k known roots and u unknowns, the possible number of lineage roots ranges from k to k+u: link every unknown to record zero for the minimum, make every unknown a root for the maximum. All intermediate counts are possible. This proof depends on the single-parent, chronological, closed-universe assumptions. Compare a deliberately illustrative threshold of two roots (not a scientific sufficiency criterion). Independent exhaustive completion oracle follows all ancestry paths to their terminal indices; test bounds and inventory.

## Results
All histories contain five records. 24/360 necessarily contain only one root, 240 necessarily contain at least two, and 96 have completions on both sides of the two-root threshold. With four unknowns, the exact possible range is 1–5. A chain of five known reports has one root; five declared roots have five. These are combinatorial results, not empirical estimates of a community's testimony or independence. Even multiple distinct recorded roots can share unobserved sources.

## Interpretation and alternatives
The recovered research question concerns preservation of local names and source chains: a label, independent lineage and demonstrated biological effect are different concepts. In particular, different terminology may refer to one entity or several, and similar reports may derive from common sources. An alternative richer model might allow multiple parents, uncertain temporal order, missing outside sources, or conflicting identifications. None is resolved here. The formal claim is falsified by an exhaustive completion outside the stated bounds under the same assumptions. Empirical validation would need documented permission, source triangulation and domain expertise; no new collection is proposed. A feasible software application is storing language variants as attributed records linked to provenance entities, keeping unknown ancestry distinct from declared roots, and flagging ambiguity rather than counting independent support. No medicinal advice, efficacy or safety claims, participant identity, or actual traditional use details. Original-to-programme construction; not a claim of scientific novelty.

## Reproducibility
Python 3 standard library only; execute MMM-MAIN-025-CODE.py and MMM-MAIN-025-TEST.py from the artifact directory. Three independent algorithmic verification tests pass. Internal computational verification is not independent expert review.
