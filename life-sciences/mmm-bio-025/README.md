# Sharp conditional cumulative-signal bounds between sparse observations of a synthetic cellular marker

**SHS release MMM-BIO-025 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Methods note. Waters and Wittmann (2014), Concepts in quantitative fluorescence microscopy, section 1.5.3 (https://doi.org/10.1016/B978-0-12-420138-5.00001-X), discusses temporal sampling in intensity measurement. Here no images or biological samples are analyzed. We isolate a finite conditional identifiability problem, applicable only if explicit scalar bounds are justified.

Seven equally spaced dimensionless observations have values 0–3; adjacent latent samples differ by at most one unit. Observe only times 0,3,6. For each observed triple, bound sum across the seven discrete times (not a continuous integral). Lower envelope is max(0, max_i(y_i-|t-i|)); upper is min(3,min_i(y_i+|t-i|)), where i are observed times. Both are feasible because clipped maxima/minima of unit-Lipschitz functions retain that property and match consistent observations. Their sums therefore attain sharp bounds. Enumerate all 4^7 candidate histories; confirm via independent stepwise dynamic programming.

Results: 1220 feasible histories, 64 observed triples, 62 ambiguous total classes; largest gap 8. Witness {'observed': [1, 1, 1], 'total_bounds': [3, 11]}. The envelope bounds and dynamic-programming counts agree.

Alternative readings: interpolated intensity may be a useful estimator under further assumptions; the present bounds are not probability intervals, actual molecular kinetics, exposure or a clinically meaningful biomarker. Real measurement can have noise, saturation, variable timing, nonuniform rate, unknown scale or missingness. A contradicted Lipschitz premise invalidates application; a mismatch with exact enumeration falsifies the finite result. Offline synthetic analysis QA can report observed samples and conditional cumulative uncertainty separately. No intervention, individualized or clinical inference; no wet lab, organisms, patient data or actual cell dynamics. Independent mathematical algorithm by same author; SHS internal review completed; external expert review pending. No scientific novelty asserted.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-025-CODE.py
python3 MMM-BIO-025-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Publisher and PubMed record verified the chapter title, authors and temporal measurement scope; section 1.5.3 search excerpt confirmed context. Reviewed clipped Lipschitz envelope proof: endpoints attained by feasible envelopes; observed (1,1,1) gives 3 and 11.
