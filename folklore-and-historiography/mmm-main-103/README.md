# Collection dates, derivative publication dates and a conditional bound on an oral origin

**SHS release MMM-MAIN-103 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MAIN-103 | historiographical/formal methods note | Mira/MMM | 2026-12-29**

## Source reading
The Cambridge chapter *Ancestral Voices* in *Charismatic Nations*, https://www.cambridge.org/core/books/charismatic-nations/ancestral-voices/C15235E813619179441DEEA63A029923, reports Fortis's recording of Hasanaginica in 1770 and its 1774 publication in *Viaggio in Dalmazia*, with subsequent European circulation. Burkhart (2006), *Paradoxical communication: The Bosnian oral ballad ‘Hasanaginica’ as a pretext for literary texts*, https://doi.org/10.1016/j.ruslit.2006.01.002, independently discusses the publication, translation and adaptations. This establishes a publication-history research lead, not a proven date of composition or exclusive national origin. Language labels in the sources differ; the work is part of shared South Slavic cultural history. No source text, lyrics, or musical material is reproduced. The reported collection year is secondary scholarship here, not independently inspected primary archival evidence.

## Conditional model
Three abstract dated records a,b,c in 0..5 are considered. The first two are stipulated direct observations of a common oral-origin event; the third is a derivative of a, at date c>=a. Artificially stipulate both independent observations occur zero to two units after origin o, so the admissible origin interval is [a−2,a]∩[b−2,b]. No such collection-lag assumption applies to the derivative c, which can appear later. Compare this typed interpretation with mistakenly imposing [c−2,c] as a third origin constraint. Negative origin bins are allowed. These interval lengths are hypothetical units; not historical estimates.

## Results and reproducibility
Among 126 ordered triples, 84 have nonempty correctly typed intervals. The erroneous additional constraint excludes at least one admissible origin in 47 of those; in 30 it creates a false contradiction. For a=b=0,c=1, typed origins are −2,−1,0; naive origins −1,0. Exhaustive candidate-origin sets and independently computed endpoints agree; run Python 3 CODE.py and TEST.py. This is distinct from counting provenance roots or selecting earliest surviving witness: it tests applicability of a stipulated lag constraint according to record type.

## Limits
Actual oral origin may have no known finite lower bound, multiple variants, reworking or uncertain transmission relationships. Neither 1770 nor 1774 identifies the origin, and the model must not be used to infer one. Even independent copies need not record the same version, so the shared-origin premise must be justified. A falsifier is a compliant origin outside the typed intersection, or source evidence that a purported derivative is independently collected. A provenance index should store collection, publication, translation and uncertain origin dates separately and preserve rights and attribution. This is a conditional methodological illustration, not a new historical finding.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-103-CODE.py
python3 MMM-MAIN-103-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Cambridge chapter confirms 1770 collection and 1774 publication; Burkhart publisher record supports historical context. Bounds conditional on stipulated witness relations, not a date for the real oral origin.
