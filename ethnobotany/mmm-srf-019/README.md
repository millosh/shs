# Conditional family-richness bounds for a Kopaonik ethnobotanical comparison

**SHS release MMM-SRF-019 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — documentary and finite mathematical methods note, 2026-12-30.

## Evidence and interpretation
The published Kopaonik ethnobotanical survey (https://doi.org/10.1016/j.jep.2006.11.007) reports 83 wild species from 41 families. The national park flora overview (https://npkopaonik.rs/en/flora/) reports 825 species/subspecies and 80 families. Credit the survey's researchers, knowledge holders and communities and the park documentation; the two records do not establish a common date, spatial scope, species/subspecies unit or taxonomic frame. We do not claim a random sample of traditional knowledge or reproduce remedies.

## Deliberately hypothetical model
If 825 entries in 80 positive-size families were a common frame and 83 entries were drawn uniformly without replacement, expected covered families is sum over sizes n_i of 1−C(825−n_i,83)/C(825,83). The increments in this function decrease with n_i: an extra member adds less expected coverage in a larger family. Transferring one unit from a larger to a smaller family therefore increases expectation until balanced; transferring toward the largest decreases it until all others are singleton. Sharp extremes: one family of 746 and 79 singles yields 8.9478788; 25 families of 11 and 55 of 10 yields 53.3392816. The recorded count 41 lies inside the expected-value envelope, which is not a probability interval or a test of observed representativeness. The independent exact exclusion recurrence checks concavity and both values.

## Limits and falsifier
Selection by local practices, botanical diversity, availability, sampling strategy, knowledge transmission and source taxonomy are alternative explanations. A matched family-level frame and documented methods would be needed to test representativeness; no independent development or cultural diffusion inferred. Falsifier: correction to source margins or arithmetic contradiction in recurrence. No medical advice, pharmacological efficacy, preparation, ingestion or plant identification claim. Offline documentary audit only; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-019-CODE.py
python3 MMM-SRF-019-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Published survey abstract confirms 83 species and 41 families; national-park flora documentation gives 825 species and 80 families. Conditional extremal expectations agree; the survey is not assumed to be random from the park inventory.
