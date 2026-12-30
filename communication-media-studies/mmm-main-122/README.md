# Equal outlet and topic margins do not identify within-outlet topic diversity

**SHS release MMM-MAIN-122 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · media and communication methods · candidate SHS internal review completed; external disciplinary review pending.

Philip M. Napoli (1999), "Deconstructing the Diversity Principle," Journal of Communication 49(4), 7–34, [DOI 10.1111/j.1460-2466.1999.tb02815.x](https://doi.org/10.1111/j.1460-2466.1999.tb02815.x), distinguishes source, content and exposure diversity. McCombs and Shaw (1972), [DOI 10.1086/267990](https://doi.org/10.1086/267990), investigate agenda-setting in mass media. Here the question is narrowly mathematical: whether equal outlet and topic totals suffice to determine the within-outlet mixture of content. It does not model or predict opinion, actual news exposure, persuasion, partisan behavior or editorial policy.

## Method
Two labelled hypothetical outlets each publish six anonymous equal-weight items, with exactly four items in each of three topic categories systemwide. All admissible two-by-three integer tables are enumerated by their first row a; second row is 4−a. Define conditional Shannon entropy H(T|O) for the topic of a uniformly drawn item conditional on outlet. It equals log2(6) − log2(P)/12, where P is the product of each nonzero cell count raised to itself. This integer product gives exact ordering; floating-point bit values merely display it. The separate check chooses all six-item subsets of twelve labelled items and deduplicates contingency tables.

## Results
Nineteen labelled tables satisfy the margins. Marginal outlet and topic entropies are fixed at 1 and log2(3) bits. H(T|O) ranges from 0.918295834054 to 1.584962500721 bits, hence mutual information I(O;T) from zero to exactly 2/3 bit. The first extremum is achieved by rows (0,2,4) and (4,2,0); the other by (2,2,2) twice. The four exact product classes have multiplicities 1,6,6,6. Thus a balanced collection can conceal different topic distributions within each outlet.

## Interpretation
A reader restricted to a given outlet might encounter its conditional content mix, but this is not measured exposure. Audience selection, prominence, duration, multiple-topic classification, ownership and actual content require direct evidence. Other diversity definitions or item weights can change results. A benign offline aggregate reporting audit should preserve outlet-by-topic joint counts and separately label exposure evidence. Falsifier: alternate labelled-item enumeration or product computation contradicts the extrema. No rankings of real outlets and no claim of novelty beyond this explicit finite demonstration. Python 3 standard library; independent mathematical formulation by same author passed, external external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-122-CODE.py
python3 MMM-MAIN-122-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Napoli 1999 distinguishes source, content and exposure; McCombs and Shaw 1972 investigates agendas. Exact 19 tables and entropy extremes agree with alternate integer product computation. Not actual opinion or exposure.
