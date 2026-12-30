# Two-radius proximity coverage is not determined by first-radius coverage and interface size

**SHS release MMM-MAIN-132 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · bounded computational methods note · 2026-12-30

**Abstract.** A single designated-service count and adjacency measure can obscure the distribution of proximity at a second radius. We exhaustively examine a finite virtual grid: 8,008 six-service arrangements, 58 distinct summary classes, 17 ambiguous classes. This is a counterexample to identification from the stated summaries, not a model of an actual city.

## Context and question
International Transport Forum, *Benchmarking Accessibility in Cities: Measuring the Impact of Proximity and Transport Performance*, OECD (2019), DOI [10.1787/4b1f722b-en](https://www.oecd.org/en/publications/benchmarking-accessibility-in-cities_4b1f722b-en.html), distinguishes proximity from travel-time accessibility and transport performance. We isolate a discrete proximity question, rather than equate any grid distance with a transport service.

On a 4×4 nonperiodic square lattice, six cells are designated abstract services and the other ten are equally weighted resident locations. Manhattan distance is the assumed metric. Given the number of service–resident orthogonal adjacency edges and the number of resident locations with at least one service within one step, is the number within two steps determined?

## Methods and results
Enumerate all C(16,6)=8,008 labelled arrangements; group by (cross-interface edges, covered residents at radius 1). Within each class tabulate covered residents at radius 2. Count classes with multiple values and retain reproducible witnesses. For key (6,4), four arrangements have radius-2 coverage seven and eight have coverage eight. Seventeen of 58 classes admit two different radius-2 counts, with maximum spread one in this fixture. These counts are exhaustive finite combinatorial results, not probabilities of urban configurations. The separate bitmask dilation oracle verifies every case, including boundary and adjacency counts.

## Interpretation and scope
First-radius coverage and interface size cannot uniquely identify second-radius coverage even at fixed service count. Additional direct radius-specific histograms would resolve the target. Replacing the lattice by street-network travel time, unequal population, service capacity, competing access or barriers changes the problem and could reverse practical conclusions. No route optimization, city data, demand estimation or policy recommendation is offered. The formal claim is falsifiable by a discrepancy in any enumerated witness or alternate exhaustive algorithm; the empirical applicability would require independent data and a calibrated network model.

Potential use: offline accessibility-summary review, flagging when a proposed statistic does not identify the target. The result is an original constructed fixture, not a claim of scientific priority. Run Python 3 with CODE and TEST files; no dependencies or network. Same-author alternate algorithm is not independent scientific review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-132-CODE.py
python3 MMM-MAIN-132-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. ITF/OECD 2019 confirms proximity versus accessibility and transport performance. 8008 lattice configurations and 17 ambiguous classes match bitmask dilation; not city data or actual accessibility.
