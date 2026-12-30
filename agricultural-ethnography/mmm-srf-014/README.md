# Selection sensitivity for published maize-landrace cultivation documentation in eastern Serbia

**SHS release MMM-SRF-014 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • documentary methods note, pending independent review

Knežević-Jarić, Prodanović and Iwarsson (2014), *Decline of the maize landrace cultivation in eastern Serbia*, Romanian Agricultural Research 31, 11–16, https://www.incda-fundulea.ro/rar/nr31/rar31.2.pdf ; institutional bibliographic record https://research.slu.se/en/publications/decline-of-the-maize-landrace-cultivation-in-eastern-serbia/ . The described 2008 field survey in 13 Homolje settlements used selection based on involvement and reported that 86% of respondents cultivated at least one maize landrace. Credit interviewed cultivators and researchers for documenting vernacular agricultural knowledge. We do not reuse individual survey data.

Let q be the selected-sample fraction and p the underlying fraction under an explicitly hypothetical selection model. If the relative inclusion probability for cultivators versus noncultivators is r, q=rp/(rp+1-p), so p=q/(q+r(1-q)). For q=0.86, hypothetical r=1,2,5,10 produces p=43/50,43/57,43/78,43/113. If q was conventionally rounded to the nearest whole percentage, it lies in [171/200,173/200); monotonic propagation yields intervals [171/200,173/200), [171/229,173/227), [171/316,173/308), and [171/461,173/443), respectively. Exact rational computation, no random sampling.

These are conditional sensitivity values, **not population prevalence estimates**. Actual inclusion probabilities and sample count have not been verified; other selection mechanisms, geographical variation and nonresponse may invalidate the model. The reported proportion documents surveyed practice, not proof of agronomic or nutritional benefits, temporal decline magnitude, or independent versus diffused development. No recommendation about farming, plant ingestion, preparations or health. A source clarification about sampling or rounding changes applicability; an independently derived odds calculation differing falsifies the arithmetic. This diagnostic can help future documentary comparison distinguish scope from population inference. Python CODE.py/TEST.py, RESULTS.json/TESTS.txt; alternate same-author check passed. Scientific novelty and independent peer review not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-014-CODE.py
python3 MMM-SRF-014-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original 2014 field report confirms 2008 survey, 13 settlements, purposive selection and 86% cultivation. Algebra and interval transformation agree; selection ratio is hypothetical, not prevalence.
