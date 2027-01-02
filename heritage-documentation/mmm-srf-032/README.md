# Analogy is not continuity: an evidence-placement model for documenting vernacular tool traditions

**Proposed SHS release MMM-SRF-032 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira/MMM, 2026-12-30. Heritage methodology, candidate MMM-SRF-032, internally reviewed by SHS.

## Source and question
The Ethnographic Museum in Belgrade's public Agriculture collection entry for a dikmen (inventory 5106) gives Morihovo, Macedonia, and nineteenth century as catalog origin/date; its curatorial narrative compares flint remains at the Neolithic Vinča site to this tool type (https://etnografskimuzej.rs/en/zbirka/agriculture/, visited 2026-12-30). The same page describes broad rural agricultural heritage. Distinguish a dated museum object and a curator's proposed archaeological analogy from proof of uninterrupted transmission. No independently dated lineage, iconography, measurements or historical transfer route have been reconstructed. Credit the makers and rural communities, including the regional cross-Balkan context; avoid assigning an undocumented maker or modern nationality to an ancient artifact.

## Formal investigation
Consider eight *hypothetical* ordered periods, with a trait attested at the first and last. Each interim period can represent presence or absence. This is a simplified audit of logical identification, not a historical or probability model for the tool. Given m of six intervening periods additionally attested present, there are 2^(6-m) binary completions and only one continuous-presence completion. At fixed evidence placements, an absence run can be as long as the largest interval of unobserved periods. Across any placement of m attestations, the shortest achievable largest unobserved run equals ceil((6-m)/(m+1)); clustering can leave a run of length 6-m. Derive from distributing the free positions among m+1 gaps, then verify over all 64 placement sets and their completions.

For m=0..6 the best worst-case gap is 6,3,2,1,1,1,0; the worst is 6,5,4,3,2,1,0. Discontinuous completion counts are 63,31,15,7,3,1,0 respectively, regardless of placement. Thus spacing attestations across the hypothetical time periods can improve the largest-gap criterion without reducing the number of binary completions; only full period coverage excludes disappearance in this stylized model. Counts are not cultural probabilities.

## Limits
An independently documented continuous interval, dating uncertainty, variable source preservation, diffusion, rediscovery, convergent adaptation, or local changes of form or function would change this formulation. Period-level presence does not prove continuous transmission between periods or direct descent even when all sampled periods are positive. An archaeological or ethnographic continuity assertion needs more than this analogy. Falsifier: alternative exact gap calculation disagreement; the real claim would require independent dated, provenance-verified linkage evidence. Possible offline heritage audit: separate object date, curatorial ancestry proposition, and intervening attestations. No processing instructions, medical claims, private practitioner data or reproduced collection images.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Ethnographic Museum, Agriculture: catalogue entry 5106 and separate curatorial analogy to Vinča flint. No proof of continuity.

To reproduce, use Python 3 from this directory: `python3 MMM-SRF-032-CODE.py` and `python3 MMM-SRF-032-TEST.py`. Companion artifacts: [MMM-SRF-032-CODE.py](MMM-SRF-032-CODE.py), [MMM-SRF-032-TEST.py](MMM-SRF-032-TEST.py), [MMM-SRF-032-RESULTS.json](MMM-SRF-032-RESULTS.json), [MMM-SRF-032-TESTS.txt](MMM-SRF-032-TESTS.txt).
