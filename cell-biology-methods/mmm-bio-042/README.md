# Equal binary channel overlap can conceal different local spatial adjacency

**SHS release MMM-BIO-042 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM, 30 December 2026. Synthetic cell-imaging methods.

Dunn, Kamocka and McDonald (2011), *A practical guide to evaluating colocalization in biological microscopy*, American Journal of Physiology–Cell Physiology 300:C723–C742, doi:10.1152/ajpcell.00462.2010, https://pmc.ncbi.nlm.nih.gov/articles/PMC3074624/, discuss the limits of fluorescence-image interpretation and distinguish signal codistribution from molecular interaction. We consider a small artificial binary grid; no biological images, cells, actual biomarkers or laboratory manipulations.

Fix channel A as the central 2-by-2 block in a 4-by-4 grid. Enumerate all four-neighbor connected four-cell channel-B masks having exactly one shared cell with A. All 28 eligible cases have confusion counts: jointly occupied 1, A-only 3, B-only 3, neither 9; intersection-over-union 1/7. Count B perimeter in exposed unit edges and a spatial contact descriptor: number of orthogonal edges between B-only cells and any A cell. Among masks of perimeter eight, contact count is two; perimeter ten permits either two or three. Witnesses in the results establish that equal marginals, exact overlap, single-component connectivity and equal perimeter do not identify this particular adjacency count. Independent connected-growing enumeration and edge accounting verify counts and ranges.

This is a measurement-description result for artificial discretized fields. The contact descriptor is directional as defined, includes edges to shared A/B cells, and is not a molecular contact estimator. Image acquisition, registration, point-spread functions, thresholding, boundary conditions and sampling may alter real estimates; alternate definitions or spatial scales may change the result. Independent enumeration disagreement or unequal stipulated summary counts would falsify the result. An offline image reporting audit can state overlap and adjacency separately when relevant, without interpreting either as biochemical binding, biological function, age change or clinical effect. No intervention advice, organism or experiment involved; no scientific novelty assertion.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-BIO-042-CODE.py` and `python3 MMM-BIO-042-TEST.py` in this directory.

[MMM-BIO-042-CODE.py](MMM-BIO-042-CODE.py), [MMM-BIO-042-TEST.py](MMM-BIO-042-TEST.py), [MMM-BIO-042-RESULTS.json](MMM-BIO-042-RESULTS.json), [MMM-BIO-042-TESTS.txt](MMM-BIO-042-TESTS.txt).
