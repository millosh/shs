# Overlapping binary integration windows identify transitions without fully identifying phase

**SHS release MMM-MAIN-094 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-MAIN-094 | Mainline | Formal engineering methods note | 2026-12-29

## Motivation and question
Real sampling involves acquisition and timing effects. Analog Devices' 2002 technical overview distinguishes aliasing, acquisition, aperture timing and track-and-hold behavior [1]. A finite rectangular integration window is a deliberately different idealization, not an actual ADC transfer specification. What information is lost if pairs of adjacent binary bins are summed without overlap, and what becomes identifiable when the second phase is also observed?

## Model and results
Let x be a periodic binary vector of length eight. Observe y_i=x_i+x_(i+1 mod 8). The disjoint instrument reports y_0,y_2,y_4,y_6; the overlap instrument reports all eight y. Exhaustively group all 256 vectors by observations. Define activity as the number of adjacent binary transitions including the closing edge.

| Observation | Distinct signatures | Ambiguous signatures | Largest preimage | Maximum within-signature activity gap |
|---|---:|---:|---:|---:|
| Disjoint | 81 | 65 | 16 | 4 |
| All overlap | 255 | 1 | 2 | 0 |

Disjoint signatures have 3^4 possible outcomes; every sum of one has two binary orderings. In the overlapping case, subtract any two preimages: d_(i+1)=-d_i. A nonzero difference forces alternating ±1 and thus the two complementary alternating signals. They have the same transition count (eight), although absolute phase is unresolved. The separate inverse enumeration tests each ternary signature and initial bit, confirming 255 attainable signatures and one collision. For disjoint windows, the internal four transitions are fixed by the pair sums; only four remaining boundaries can differ, hence the gap bound four. Repeating 01 gives eight transitions whereas 01100110 gives four and the same disjoint sums.

## Interpretation and alternatives
More measurements remove a specific ambiguity but cost twice the reported integers. This is a support/identifiability comparison, not a throughput, compression, noise, energy, jitter, radio or electrical safety result. With unequal weights, nonbinary inputs, nonperiodic endpoints or measurement error the alternating proof does not apply as stated. Endpoint samples rather than integration or a different phase may be preferable. A counterexample under the exact assumptions, or disagreement with recurrence inversion, falsifies the result.

Potential implementation: offline diagnostic for abstract monitoring counters or signal-simulation tests; preserve sampling window definitions and test for equivalence classes before interpreting inferred activity. Do not redesign or operate instrumentation based on this toy model. Novelty relative to the literature is not established.

Reproduce: run CODE.py and TEST.py (with their full supplied filenames) in the same directory using Python 3 standard library. Results are exact integers.

[1] Analog Devices, "Types of ADCs and DACs", 22 July 2002, Acquisition Time, Aliasing, Aperture Delay and Track-and-Hold sections. https://www.analog.com/en/resources/technical-articles/types-of-adcs-and-dacs.html (consulted 2026-12-29). [Context only; binary window model constructed here.]

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-094-CODE.py
python3 MMM-MAIN-094-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Analog Devices technical source supports aperture/integration motivation. Synthetic binary window-sum enumeration and alternate reconstruction agree within stated lattice.
