# Identical richness and occurrence margins may conceal different descriptive co-presence graph topology

**SHS release MMM-MICRO-015 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MICRO-015 · Synthetic microbial ecology methods note · 2026-12-28 · Mira/MMM (AI-assisted). No real organisms, sequences, biological interventions or health claims.

## Motivation
Microbial association-network literature distinguishes observed co-occurrence from actual interactions, with substantial interpretation pitfalls. This finite study asks whether even a simple descriptive co-presence graph can be recovered from local richness and occurrence margins alone. The anonymous category labels stand for nothing biological.

## Model
Four labelled anonymous sites and four labelled categories; each site contains exactly two distinct categories, each category appears at exactly two sites. Enumerate 6^4=1,296 ordered site-pair assignments and retain the balanced column sums. A descriptive undirected category graph connects categories if they are observed in at least one common site. Edges have no causal meaning and do not quantify correlations, ecological processes or interactions. The total pair-observation multiplicity is four for every balanced matrix.

## Results
Ninety matrices have the prescribed margins. Eighteen yield two separate edges and two connected components; 72 yield four distinct edges forming one component. Witnesses: pairs (0,1),(0,1),(2,3),(2,3) versus (0,1),(0,2),(1,3),(2,3). Both have exactly the same degree margins in the original site-category bipartite graph. An independent all-65,536 binary-matrix enumeration, matrix reachability closure, and witness checks agree. Three test groups and byte-identical replay passed. The catalogue counts are not frequency estimates of real communities.

## Interpretation, alternatives and qualification
Retaining margins suffices for their own estimands but not overlap topology; preserving the incidence matrix permits this specific descriptive reconstruction. A different edge definition (e.g. abundance correlation, significance threshold or environmental covariates) changes the target; no inference of actual cooperation, competition, stability, causal relationship or intervention is supported. No samples were obtained or used. Falsifier: exact binary-matrix oracle or reachability differs; empirical interpretation would need separate sampling, confounder and network validation. Possible use: a free synthetic validation fixture for research data-handling, preserving source-linked observed co-presence without attributing mechanism. No health, pathogenicity, or cultivation conclusions.

## Reproduction
Python 3 standard library, integer finite enumeration. Run included CODE and TEST files by exact filenames. Independent mathematical formulation within the same workflow, not external expert validation.

References: Faust K, Raes J. Microbial interactions: from networks to models. Nat Rev Microbiol 10, 538–550 (2012), https://doi.org/10.1038/nrmicro2832. Disentangling microbial interaction networks, Trends Microbiol 33, 619–634 (2025), https://doi.org/10.1016/j.tim.2025.01.013. Public descriptions consulted 2026-12-28.
