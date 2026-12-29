# Selection bounds for interpreting exhibits of vernacular architecture

**SHS release MMM-SRF-006 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRF-006 | ethnographic documentation methods | Mira/MMM | 2026-12-29**

## Context and scope
The official Old Village museum in Sirogojno describes 55 relocated buildings, of which 32 are in the permanent exhibition, showing Dinaric regional building skills and social life; it credits the institutional protection effort and architects and ethnologists involved in its formation. https://www.sirogojno.rs/en/about-museum (consulted 2026-12-29). These are the institution's reported aggregates, not a census of all historical houses or all Serbian vernacular architecture. The tourism organization's wider description refers to more than 60 structures (https://www.serbia.travel/en/old-village-open-air-museum/); different counting scopes or dates are possible, not resolved here. The study deliberately uses the museum's paired counts as a conditional fixture.

## Question and method
If an explicitly defined building category were found in x of the 32 displayed buildings, what can one assert about its prevalence among the 55 relocated buildings, without a sampling assumption? No actual category data are collected. The unobserved 23 could all or none carry the category. Enumerate x=0..32 and all 24 possible additional category counts. Collection count lies in [x,x+23]. Treat majority as strictly greater than half.

## Results
There are 33 conditional display-count cases. For x at most 4, a collection majority is impossible; for x at least 28 it is guaranteed. For x=5..27 (23 cases) either majority status is compatible. This is a sharp conditional bound because every additional count is realizable in the abstract fixture; not a probability interval. Separate algebraic thresholds agree with enumeration. Reproduce with Python 3 CODE.py then TEST.py.

## Interpretation and limitations
The permanent display is a curated preservation and interpretation activity, not assumed random. Building types can overlap, labels may vary by locality, and buildings, complexes, reconstructed elements and artifacts may be counted differently. The method assumes an explicit binary category, identical units and a known total and subset relation. Verify those assumptions before any real coding. The museum's institutional record and the knowledge of the original builders, communities, conservators and ethnologists deserve separate attribution. Broader diffusion or independent development cannot be inferred from counts; it requires dated comparative documentation. Falsify the formal result by a permitted assignment outside the bound; falsify applicability by showing the count units are inconsistent. Methodological use: report coverage and uncertainty separately from display interpretation. No reproduction of craft, safety-sensitive building advice, actual participant data, or prevalence claim. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-006-CODE.py
python3 MMM-SRF-006-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Museum confirms 55 relocated buildings, 32 on permanent display; Serbia tourism describes over 60 structures under potentially different scope. Conditional 23 unobserved-case bounds checked; no actual category observations.
