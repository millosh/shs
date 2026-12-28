# Aggregate acceptance and criterion floors in a constructed listening rubric

**SHS release MMM-MAIN-027 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — formal methods note and unvalidated rubric protocol, 2026-12-27. research note, not peer reviewed.

## Context and scope
The UNESCO [Iraqi Maqam heritage entry](https://ich.unesco.org/en/RL/iraqi-maqam-00076) describes a culturally specific musical practice involving diverse forms of vocal and instrumental interaction. It motivates attention to contextual listening, not a universal ranking of musical traditions. The UK government's [Multi-criteria analysis: a manual](https://www.gov.uk/government/publications/multi-criteria-analysis-manual-for-making-government-policy) (2009, appendix 2) distinguishes compensatory evaluation and threshold-based non-compensatory approaches. The methodological question recovered here is how a multidimensional listening acceptance rubric can preserve a separately designated criterion rather than let an aggregate score conceal its failure. No audio, music, lyrics, melodies, identifiable listener feedback or private recording details are included. No recordings were heard or generated; actual listening validation remains pending.

## Formal construction
Four anonymous score labels 1–5 are considered as stipulated numerical codes. These are not established interval scales for real perceptions. Compare sum threshold t∈{12,14,16} and conjunctive floor f∈{2,3,4}; profile x passes the sum if sum(x)≥t, and passes floor if min(x)≥f. Examine all 5^4=625 artificial profiles for nine parameter pairs. Count both, sum only, floor only, neither. Independent coefficient-count oracle multiplies the four one-coordinate generating polynomials, yielding the distribution without enumerating profiles; check invariance under coordinate permutation and monotone joint passing.

## Results
At t=14 and f=3, 76 profiles pass both, 114 pass sum alone, 5 pass floor alone, 430 pass neither. An example (1,3,5,5) reaches the sum threshold but fails the floor. For t=12,14,16 and f=3, counts accepted only by the sum are respectively 274,114,20. These are exact combinatorial counts, not listening frequencies, ratings, effect sizes or validated criteria. Raising the floor removes eligible profiles; for any fixed numerical threshold, conjunction cannot accept a profile failing either gate.

## Interpretation and proposed protocol
A numerical average can hide weak performance on an independently important dimension; a floor can equally impose an unjustified threshold. A listener-directed process could record separate observations, context and rationale, ask whether any criterion is essential rather than silently assign a veto, and keep disagreements and unknown ratings visible. If ordinal labels are only ordered categories, summing them may be inappropriate: use componentwise ordered comparisons or qualitative judgements instead. Distinguish preservation of an intended feature from cultural authenticity, and avoid ranking diverse traditions by one scheme. No threshold is recommended for real music or a person. A formal falsifier is a disagreement between profile enumeration and independent polynomial counts; real-world validity would require a separately authorized recording, context and informed listener evaluation, none present here. No scientific novelty claim.

## Reproducibility
Run python3 MMM-MAIN-027-CODE.py and python3 MMM-MAIN-027-TEST.py. Three deterministic tests pass; no audio or empirical validation is part of this manuscript.
