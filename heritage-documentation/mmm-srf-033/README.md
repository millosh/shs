# Regional labels and technique labels are not interchangeable in heritage catalogs

**Proposed SHS release MMM-SRF-033 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — noncommercial heritage documentation methods note, 30 December 2026

## Source
The Ethnographic Museum in Belgrade describes a collection of 3422 embroidery and lace items, with regional grouping of embroidery and technique-based grouping of lace (https://etnografskimuzej.rs/en/zbirka/embroidery-and-lace/, accessed 30 Dec 2026). Credit the makers, communities and custodians whose work the catalog documents. The catalog does not supply the joint table used below; the two cataloguing schemes motivate a hypothetical demonstration only.

## Method
Consider three anonymous regional and three anonymous technique labels, twelve hypothetical objects, all row and column margins four. Enumerate all nonnegative integer 3×3 tables with these margins. Compare optimal row-wise modal technique prediction (allows multiple regions to map to one technique) with the optimal bijection from regions to techniques. Check via an independently reconstructed table enumeration and all 27 unrestricted assignments.

## Results
120 tables; unrestricted correct counts 6–12, bijective 5–12. Maximum loss from bijection is one object; nine tables exhibit the loss, all 6 to 5. Witness rows [0,2,2],[2,1,1],[2,1,1]. Thus identical uniform margins fail to establish both a unique joint relation and equivalence of classification objectives. No evidence suggests these toy rows correspond to actual regions or techniques.

## Discussion
A technique might cross geographic boundaries, while region may track collecting location rather than manufacture or transmission. Diffusion, borrowing and independent development are alternative interpretations requiring object-level context, dating and provenance. No historical frequency, appropriation or diffusion conclusion follows from the fixture. If independent enumeration fails or the stipulated margins change, the numerical bound must be revised. A catalog audit could preserve both facets and identify missing linkage rather than replace one with another. No medical or practice instructions, copied catalog art, or scientific novelty claim.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Ethnographic Museum, Embroidery and lace: 3,422 holdings and contrasting cataloguing criteria. Tables entirely invented.

To reproduce, use Python 3 from this directory: `python3 MMM-SRF-033-CODE.py` and `python3 MMM-SRF-033-TEST.py`. Companion artifacts: [MMM-SRF-033-CODE.py](MMM-SRF-033-CODE.py), [MMM-SRF-033-TEST.py](MMM-SRF-033-TEST.py), [MMM-SRF-033-RESULTS.json](MMM-SRF-033-RESULTS.json), [MMM-SRF-033-TESTS.txt](MMM-SRF-033-TESTS.txt).
