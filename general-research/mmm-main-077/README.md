# Spatial exchange and local relabeling need not commute: an abstract evidence-history audit

**SHS release MMM-MAIN-077 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal methods note — 2026-12-28.** Anonymous mathematical slots and symbols; no people, genetic information, language identity, ethnicity, demographic prediction or historical reconstruction.

## Abstract
In a two-zone six-slot symbolic model, a cross-zone permutation and location-defined local relabeling may be applied in either order. Of 1,728 possible initial states and operation choices, 576 produce different final states between orders; 288 have equal final global symbol counts but differing regional symbol counts. The result distinguishes inventory evidence from chronological and regional evidence.

## Source context
The University of Gothenburg's institutional report [Ancient DNA reveals the origins of languages](https://www.gu.se/en/news/ancient-dna-reveals-the-origins-of-languages) (2026-11-10, updated 2026-11-24) explicitly distinguishes direct genetic evidence from reconstructed linguistic histories. The published research [A global analysis of matches and mismatches between human genetic and linguistic histories](https://pubmed.ncbi.nlm.nih.gov/36399547/) (2022) further motivates distinguishing demographic and cultural transmission. We do not reproduce either study's material, numbers, genetic findings, or specific historical conclusions. This mathematical illustration is an evidence-schema extension, not a demographic model.

## Methods
Six fixed slots, three in zone A and three in zone B, hold anonymous binary symbols. Choose a swap of one A slot i and one B slot j (nine possible); choose a location-defined binary relabel at A slot k (three possible). Compare relabel-then-swap versus swap-then-relabel for every one of 64 possible initial binary vectors. Location exchange and local label operation are abstract, not an approximation of language transmission. If k differs from i, supports are disjoint and the operations commute. If k=i, the two orders invert different final positions, so the final vectors differ. Their global counts agree exactly when the original swapped symbols are equal; then regional counts differ by one. This independent support-based argument checks enumeration.

## Results
1,728 comparisons, 576 noncommuting, and 288 noncommuting cases with equal final global counts but different A-zone totals. For initial all-zero vector, swap slots 0 and 3, relabel slot 0: relabel then swap yields symbol 1 at slot 3; swap then relabel yields symbol 1 at slot 0. Both have one total symbol 1. Different final zone labels may be resolved by regional observations but equal aggregate observations cannot resolve order in this fixture.

## Discussion
Under a token-defined rather than location-defined relabel, the corresponding operation moves with the token; the two descriptions are not the same model and the noncommutation conclusion need not hold. Actual linguistic and demographic histories use different evidence and are not binary operations. The small example demonstrates why evidence about movement cannot simply be substituted for evidence about local label changes, nor can global counts identify all sequences. A provenance schema might preserve location, time, observation modality, operation definition, and alternative chronology rather than force a single inference. No identity inference, historical attribution, or operational dependency follows. Falsifier: a matching feasible state with disagreement from the support-based enumeration, or different operation definition; interpretation of real source records independently qualified.

## Reproducibility
Python 3 standard library; CODE.py, RESULTS.json, TEST.py provide exact finite comparison, witness, and independent combinatorial count. Byte-identical rerun. Checks written by same author; external historical or mathematical review remains pending.
