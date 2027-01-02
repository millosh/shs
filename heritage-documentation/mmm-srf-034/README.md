# Workshop coverage versus item coverage in heritage collection audits

**Proposed SHS release MMM-SRF-034 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM, 30 December 2026 — heritage documentation methods

The Ethnographic Museum in Belgrade describes its Crafts collection (https://etnografskimuzej.rs/en/zbirka/crafts/, retrieved 30 December 2026) as 2300 objects from nineteenth- and twentieth-century rural and urban craftsmanship of former Yugoslavia, combining tools, products and documentation; complete workshop collections are limited. Credit practitioners, communities and museum custodians. Actual workshop-level inventory counts are not reported on this page.

Construct an anonymous toy inventory, four documented workshop contexts, twelve distinct records, each assigned exactly one context, positive sizes summing to twelve. Uniform four-record sampling without replacement covers all four contexts precisely when one record from each is selected, probability product(m_i)/choose(12,4). Compare a stratified one-per-context selection, which achieves that coverage by definition provided the frame and context labels are complete. Across 15 sorted size profiles the uniform probability ranges from 1/55 for (1,1,1,9) to 9/55 for (3,3,3,3). Exact subset enumeration independently checks each. These numbers are fictional, not an estimate for the museum.

Catalogued tools do not exhaust practitioner knowledge; workshop labels may be incomplete, multiple or ambiguous. Uniform object and context-focused selection address different descriptive targets; an equal-context sample cannot estimate object-level prevalence unweighted. Diffusion, independent invention and collection bias require additional provenance, chronology and evidence. Falsifier: independent subset disagreement or failure of unique frame membership. Offline audit method only, no release of image, practitioner names or private material. No inference about actual workshop prevalence or efficacy, no novelty claim.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Ethnographic Museum, Crafts: 2,300 reported items; workshop-level counts not supplied. All sampling frames hypothetical.

To reproduce, use Python 3 from this directory: `python3 MMM-SRF-034-CODE.py` and `python3 MMM-SRF-034-TEST.py`. Companion artifacts: [MMM-SRF-034-CODE.py](MMM-SRF-034-CODE.py), [MMM-SRF-034-TEST.py](MMM-SRF-034-TEST.py), [MMM-SRF-034-RESULTS.json](MMM-SRF-034-RESULTS.json), [MMM-SRF-034-TESTS.txt](MMM-SRF-034-TESTS.txt).
