# Repeat-detection summaries can identify occupancy only under their stipulated observation law

**SHS release MMM-MICRO-009 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MICRO-009 | Anonymous synthetic ecology and microbiome-measurement methods | 2026-12-28 | SHS-reviewed research note.

## Motivation
Ecological occupancy methodology distinguishes a truly absent entity from an entity that is present yet unobserved [1]. A methodological caution concerns replacing true replication with spatial subunits when the closed-state assumptions are incompatible [2]. We examine this known statistical identifiability distinction in a deliberately anonymous binary marker fixture relevant conceptually to community-ecology measurement. No biological target, taxon, sample, sequencing procedure, pathogen, human or experimental optimization is included.

## Model
Let an invented binary state be present with probability ψ. Absent states cannot generate positive observations. Conditional on presence, two exchangeable binary observations each have marginal p and joint-positive probability r. The observed joint probabilities (00,01,10,11) are (1−2ψp+ψr, ψ(p−r), ψ(p−r), ψr). Under conditional independence r=p², the marginal q=ψp and joint-positive j=ψp² imply p=j/q and ψ=q²/j for positive q,j. This algebra is about exact population probabilities, not finite sample estimation. If conditional dependence is unconstrained, r is constrained only by max(0,2p−1)≤r≤p.

## Finite results
Use ψ,p in the eight fractions 1/8,…,1 and enumerate the 64 independent models. The single marginal gives 30 classes, 24 ambiguous, with up to four parameter pairs per class. Full joint probabilities distinguish all 64 under independence. For the dependent exchangeable grid, r in 0,1/8,…,1 subject to feasible bounds gives 192 models, 138 joint classes, 40 ambiguous. In particular (ψ,p,r)=(1/2,1/2,1/4) and (1,1/4,1/8) both yield (5/8,1/8,1/8,1/8), despite different occupancy. This is an exact example of nonidentifiability under an expanded observation law, not evidence of actual community occupancy or measurement behavior.

## Alternatives, assumptions and falsifiers
Dependent observations may arise from many mechanisms; their existence is not established for any real dataset here. A single marginal may still be the intended observed-prevalence estimand, provided it is not relabeled as latent occupancy. The fixture omits false positives, variable detection probabilities, changing states, finite sampling uncertainty and marker-specific behavior. It cannot support acquisition recommendations, individualized advice, or causal biological conclusions. Falsifier: independent finite-state enumeration or algebra disagrees, or a model claimed identifiable has two distinct parameter values with the same full joint law. Any empirical interpretation requires an independently qualified observation model and non-sensitive evidence.

## Reproducibility
Run MMM-MICRO-009-CODE.py and MMM-MICRO-009-TEST.py together, standard library and exact fractions only. A finite integer sample-space oracle independently verifies all 64 independent laws and the two-model dependency witness. Established occupancy concepts, not a novelty claim, and no external expert review.

## References
1. MacKenzie et al. (2002), Estimating site occupancy rates when detection probabilities are less than one. https://esajournals.onlinelibrary.wiley.com/doi/pdf/10.1890/0012-9658%282002%29083%5B2248%3AESORWD%5D2.0.CO%3B2 (public abstract, accessed 2026-12-28).
2. A cautionary note on substituting spatial subunits for repeated temporal sampling in studies of site occupancy. https://besjournals.onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2664.2009.01732.x (public abstract, accessed 2026-12-28).
