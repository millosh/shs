# Fragment-count rank need not identify vessel-count rank: a bounded archaeological formation model

**SHS release MMM-SRS-005 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRS-005 — Serbian archaeology methodology, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Context
Jasna B. Vuković, “Neolithic Fine Pottery: Properties, Performance and Function,” *Journal of the Serbian Archaeological Society* 26 (2010), 7–23, [journal issue, pp. 7–23](https://arheologija.rs/wp-content/uploads/2023/08/GSAD_26_2010.pdf#page=9), considers Starčevo and Vinča pottery through use-life, function and ceramic assemblage formation. The discussion of Vinča incorporates material from excavations in 1999–2006. This motivates differentiating counted fragments from vessels rather than assigning a cultural or identity interpretation to counts. No source counts, objects or excavation records are reproduced.

## Model
Two abstract pottery classes A,B each have 1–4 hypothetical vessels; each vessel contributes 1–3 counted fragments. Assume all included vessels contribute at least one fragment, fragments are correctly classified, and the bounds are exact. The resulting class fragment totals range from 1 to 12. Enumerate all nondecreasing multisets of fragment contributions per class, then all 144 possible observed fragment-total pairs. For each pair record whether actual vessel counts could have A<B, A=B, A>B. This is a deliberately constrained combinatorial illustration, not an observation model of historical sites.

## Findings
98 of the 144 count pairs admit more than one vessel-count rank, 46 admit both opposite strict ranks. For observed fragments (6,4), possibilities include A four vessels (1,1,1,3) and B two (1,3), or A two (3,3) and B four (1,1,1,1). Equality is also possible. More fragments do not necessarily indicate more vessels.

## Verification and scope
CODE enumerates contribution multisets. TEST independently uses the integer feasibility condition n<=s<=3n and checks all count pairs; exact byte replay. A contradiction in feasible totals or rank sets falsifies the model. Actual assemblages require recorded stratigraphy, recovery methods, fragmentation, overlap, diagnostic rim/joins and minimum-vessel methods, chronological context and uncertainty; class definitions are not always reliable, and the stipulated limits are not empirical. Hidden vessels may contribute zero recovered fragments in reality, widening uncertainty. No inference on actual settlement size, culture, ancestry, ethnicity, language, genetic data or modern nationality. A provenance-aware report can state unit of observation separately from estimated objects and test sensitivity. This is a synthetic counterexample, not a reinterpretation of Vinča or Starčevo; scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-005-CODE.py
python3 MMM-SRS-005-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Archaeological journal source supports excavation/fragment context; bounded anonymous fragment-to-vessel model and alternate checks agree, not reanalysis of finds.
