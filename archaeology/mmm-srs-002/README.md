# Marginal chronology uncertainty and event-order inference: an abstract audit inspired by Vinča-Belo Brdo

**SHS release MMM-SRS-002 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Archaeological methods note. Tasić et al. (2015), The end of the affair: formal chronological modelling for the top of the Neolithic tell of Vinča-Belo Brdo, Antiquity (https://doi.org/10.15184/aqy.2015.101), use Bayesian modelling to investigate the termination of the settlement and the relationship between successive burned-house horizons. We consulted published abstract and institutional metadata (https://www.stir.ac.uk/research/hub/publication/561048), not samples, posterior draws or excavation records. This is a documented Neolithic site in present-day Serbia; no modern nationality, ethnicity, ancestry or language is attributed to its residents.

Suppose two abstract events each have the same marginal uniform uncertainty over five ordered time bins (not actual radiocarbon dates). Consider the 120 permutation couplings, each assigning probability 1/5 to a matched pair. Compute number of pairs for which A precedes B, and number at most one bin apart. A masked assignment dynamic program independently counts joint classes. Permutation couplings are a bounded model, not a sample of posterior distributions.
Results: 120 couplings and 17 joint score classes; strict order mass ranges 0/5–4/5 and near-event mass 0/5–5/5. Identical marginals permit the identity coupling (all ties) as well as cyclic shift (four strict precedences, four nearby pairs). This is exact within the stipulated class, not posterior probabilities of Vinča chronology.

Alternative readings: stratigraphic constraints, laboratory age uncertainty, calibration shape, outliers, depositional association and shared modelling parameters can constrain dependence; chronology should not impose arbitrary permutation couplings where joint evidence exists. No conclusion about contemporaneity or cause of burning at Vinča follows. Falsifier: dynamic programming disagrees with the stated finite enumeration, or independently evidenced dependence excludes a candidate coupling (then the application changes). A catalogue could preserve marginal summaries along with joint chronology model identity and stratigraphic scope. Do not infer migration, identity, ancestry or historical causality from temporal association. No actual sample data, dates, genetic data or private material. Separate deterministic oracle, same author; SHS internal review completed; external expert review pending; novelty not asserted.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-002-CODE.py
python3 MMM-SRS-002-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Stirling institutional abstract and Cambridge publisher abstract independently confirm paper's context. Verified 5! = 120, identity gives all ties, cyclic shift gives four precedences and four nearby pairs; five strict precedences impossible for permutation. No excavated data used.
