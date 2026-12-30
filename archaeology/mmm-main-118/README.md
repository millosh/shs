# Stratigraphic rank envelopes need not identify the number of compatible relative sequences

**SHS release MMM-MAIN-118 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • bounded archaeological methodology/formal analysis; pending independent review

## Source and question
Edward C. Harris, *Principles of Archaeological Stratigraphy*, second edition (1989), https://shop.elsevier.com/books/principles-of-archaeological-stratigraphy/harris/978-0-12-326651-4 and https://harrismatrix.com/wp-content/uploads/2019/01/Principles_of_Archaeological_Stratigraphy.-2nd-edition.pdf, explains relative stratigraphic sequencing. Here the Harris matrix motivates a mathematical partial-order model; we do not analyze an actual site or reconstruct a historical episode. Suppose a report compresses a relative-order relation into the earliest and latest possible ordinal position of each labelled unit. Does this determine how many total orders satisfy the relation?

## Methods
Six anonymous units are numbered 0–5, with every candidate strict precedence relation oriented from smaller to larger ID, not an archaeological inference. Enumerate subsets of the 15 forward pairs, transitively close them and deduplicate exact closures. For each order, a unit's earliest and latest feasible positions equal one plus its number of strict predecessors and six minus its number of strict successors. This follows by placing the predecessor down-set first or successor up-set last; no uniform probability, ties or absolute dating assumed. Enumerate all 720 labelled permutations and count valid orders. Group posets by all six labelled rank envelopes.

## Results
4,824 forward posets yield 3,982 envelope classes, of which 92 admit multiple extension counts. One witness with intervals [(1,2),(1,4),(2,4),(3,5),(3,6),(5,6)] permits 13 versus 14 compatible orders. The first closure has pairs 02,03,04,05,14,15,23,25,35; the second has 02,03,04,05,13,15,24,25,35. Each pair indicates strict relative precedence. The companion oracle independently filters transitive relations and recursively removes minimal elements, deriving envelopes directly from actual orders. It agrees on all ambiguous classes. Exploratory smaller five-unit enumeration had no ambiguous envelope class (357 forward posets, 328 classes); the six-unit result provides a counterexample, not a minimality proof for arbitrary labellings.

## Interpretation
Identical labelled rank envelopes do not justify identical uncertainty about all jointly admissible sequences. This differs from comparing merely the number of constraints: all labelled predecessor and successor counts are preserved. An offline research/heritage evidence review can preserve the explicit relation and alternative sequence checks rather than replacing them with rank summaries. A different question, absolute dating, requires independent date models and context. Simultaneity, stratigraphic uncertainty, taphonomy, reuse, missing relations and reliability are not modeled. A contradictory enumerator or invalid closure would falsify the finite claim. No archaeological dates, actual occupation, causal relationships, ethnic identity or fieldwork protocols are inferred. Scientific novelty not established. Accompanying Python standard-library CODE.py, TEST.py and exact results and test log; alternative-algorithm same-author validation, not external expert review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-118-CODE.py
python3 MMM-MAIN-118-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Harris 1989 publisher confirms relative stratigraphic sequencing. Full six-unit closure counts and alternate minimal-element enumeration agree; independently checked five-unit exploratory result (357,328,0). No site reconstruction.
