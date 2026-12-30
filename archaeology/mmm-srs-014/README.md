# Disjoint modeled end-date intervals and conditional duration bounds: Stublina (Supska)

**SHS release MMM-SRS-014 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • archaeological chronology methods note, pending independent review

Marić, Bulatović, Bogosavljević-Petrović and Marković (2025), *Dating the Late Neolithic of the central Morava region ... Stublina (Supska, Serbia)*, https://doi.org/10.1017/RDC.2025.10113, reports dated archaeological context and modeled results (28 dates, 27 Late Neolithic). Using the modeled end of Stratum 3 as the adjacent Stratum 2 start boundary in the published sequence, the start interval is 4742–4678 cal BC (68.3%); end has two stated components, 4705–4648 (62.1%) and 4641–4634 (6.1%). We use only these public aggregate numerical statements. No sample-level radiocarbon data, private genomic data, cultural-identity or ancestry inference.

Treat displayed endpoints and rounded marginal masses as exact only for this bounded arithmetic. The end interval hull spans 71 years, the two components together span 64 years, leaving a 7-year gap (continuous span convention, not inclusive count). Conditional on the start and end lying in the stated intervals and correct chronological ordering, feasible duration envelopes are 0–94 years and 37–108 years respectively. These are extrema from endpoints, not posterior credible intervals or actual occupation periods. The chronological model could exclude some interval pairs. Without assuming independence, the probability of the intersection of stated start and end-union events is bounded by max(0,68.3+68.2−100)=36.5% and min(68.3,68.2)=68.2%, conditional on exact rounded masses. No uniform distribution within intervals is assumed.

## Interpretation and limits
A hull obscures the omitted interval and a marginal range is not a duration posterior. Alternatives include the actual joint chronological model and calibrated posterior samples if available and authorized. Archaeological preservation, sample context, outliers, excavation history and phase-model assumptions affect inference; this arithmetic neither revises the publication's chronology nor estimates contemporaneous population or identity. Source correction or different endpoint conventions would change the numerical envelope; separate enumeration of ordered integer endpoint years and joint-event bounds checks the arithmetic. An actual joint posterior might narrow it. Useful offline audit of archaeological summary reporting only. Python CODE.py/TEST.py, RESULTS.json/TESTS.txt; same-author alternate algorithm passed, not expert peer review. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-014-CODE.py
python3 MMM-SRS-014-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Cambridge published chronology confirms Stratum 3 end/Stratum 2 start boundary and split end intervals and masses. Editorial clarification identifies boundary interpretation. Conditional interval extrema and Fréchet bounds agree, not a duration posterior.
