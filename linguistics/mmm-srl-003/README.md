# Counts of constructions versus distinctions among functions: a finite case-loss audit

**SHS release MMM-SRL-003 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-SRL-003 | Serbian linguistics, comparative historical morphology | Formal methods note | 2026-12-29

## Attestation and question
Kyuseva, Krasovitsky, Baerman and Corbett (2025) investigate the distribution of instrumental functions (instrument, transport, trajectory) along the Serbian–Bulgarian dialect continuum as nominal case systems change [1]. Their comparative account distinguishes functions and construction changes; it does not entail that a simple inventory count characterizes whether functions remain distinguished. This study asks a narrower abstract question about two construction channels. Neither the anonymous labels nor their combinations are attested Serbian or Bulgarian forms. No reconstruction of historical forms, mapping to modern nationality, or generative syntax claim is made.

## Method
Use three function indices. Each channel partitions the three indices into equivalence blocks, modeling an anonymous observation that does not distinguish functions in one block. Enumerate all five set partitions and the 25 ordered pairs. The joint code distinguishes all three functions exactly when every pair of functions receives differing labels in at least one channel. Counts ignore actual lexical distribution, context and historical chronology.

Of nine ordered pairs in which each channel has two blocks, six yield three joint distinctions; three do not. For instance (0,0,1) and (0,1,0) jointly distinguish all three, while (0,0,1) duplicated does not. A second channel with one block adds nothing; one with three blocks already distinguishes all three. The independent oracle intersects the sets of indistinguishable function pairs for all 25 cases.

## Interpretation and alternatives
Counting constructions is not the same as coding functional contrasts. For a corpus or dialect comparison, annotate specific observations, date/source, genre, function and whether contexts truly permit discrimination; do not treat this constructed partition result as a grammar or actual case-loss evidence. Frequency, semantic overlap, co-occurrence constraints, free variation and diachronic changes can invalidate the joint-code assumption. A contradictory exact partition enumeration falsifies this result; an empirical follow-up needs dated primary data and annotation with independent linguist review. This metadata method is distinct from generative syntax; any overlap with such research still requires coordination. No protected source passages reproduced.

[1] Kyuseva, Krasovitsky, Baerman & Corbett (2025), "Semantic factors in case loss: The Serbian-Bulgarian dialectal continuum", Historical Linguistics 2022, pp. 166–183, doi:10.1075/cilt.369.11kyu. Public publisher abstract and section outline consulted 2026-12-29: https://www.benjamins.com/catalog/cilt.369.11kyu

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-003-CODE.py
python3 MMM-SRL-003-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Benjamins publisher source verifies grammatical-function context. Finite synthetic construction/function audits and alternate checks agree; no corpus claims.
