# Local alternative partners do not certify a feasible simultaneous reassignment

**SHS release MMM-MAIN-083 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal methods note — 2026-12-29.** Anonymous bipartite compatibility, not measured symbiosis.

## Source and interpretation
Bascompte, Jordano and Olesen (2006), *Science* 312:431–433, [doi:10.1126/science.1123412](https://pubmed.ncbi.nlm.nih.gov/16627742/), examine asymmetric dependence in mutualistic networks. Their ecological dependence measures and dynamical results are not the binary matching restrictions studied here. Inspired by the distinction between an available alternative and the capacity to exit a relationship, we ask whether local option counts certify continuation of a stipulated one-to-one assignment. This is a constructed engineering analogy, not a model of actual ecological or human partnerships.

## Methods
In an anonymous three-by-three bipartite graph retain the three diagonal incumbent pairings and allow each of the six off-diagonal compatibility links to be present or absent. Enumerate 64 networks, testing each of the three incumbent pairs. The left and right partners may each have an alternative neighbor. A globally feasible reassignment is a perfect matching not using that incumbent pair; enumerate all six permutations. Independent oracle contracts each incumbent pair to one vertex and makes each off-diagonal compatibility i→j an arc. A permutation changing pair i implies a nontrivial directed cycle containing i; conversely such a cycle, with all other pairs unchanged, provides a matching.

## Results
192 incumbent cases: 12 neither has local alternative, 36 left-only, 36 right-only; none of these admits full reassignment. Both have local alternatives in 108 cases; 96 admit full reassignment but 12 do not. Example diagonal links plus 1→2 and 2→0 (zero-based): pair 2 has alternatives on both sides but no directed cycle through it, hence cannot be removed while retaining full coverage. These are finite exact counts, not empirical frequencies, probabilities or a universal claim.

## Alternatives, limits and falsifier
Unmatched or multiply matched participants, capacity, preference, costs, time, asymmetric need and outside options may replace the one-to-one constraint. Binary bilateral compatibility alone is not ecological dependence, benefit, consent or actual willingness. A possible offline implementation for research coordination is separate accounting of local option existence and feasible globally reviewed reassignment; no automatic external or infrastructure action. Falsifier: independent reachability criterion differs from perfect-matching enumeration. This applies established graph reasoning to a restricted fixture, not a claim of novel mathematical theorem.

## Reproduction
Python 3 standard library: permutation enumeration and independent directed transitive-closure count. Same-author numeric check, external scientific review pending.
