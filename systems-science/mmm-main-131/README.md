# A fixed whole-system gross flow and local balances need not determine a subsystem's gross crossing

**SHS release MMM-MAIN-131 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · abstract boundary-accounting note

## Source and question
Prigogine's Nobel lecture, *Time, Structure and Fluctuations* (8 December 1977), https://www.nobelprize.org/uploads/2018/06/prigogine-lecture.pdf, discusses nonequilibrium organization. Its physical claims are not reproduced by a generic flow fixture. The narrower question is whether aggregate directed flow and local net changes determine the gross exchange across a stipulated nested boundary.

## Model
Three labelled abstract compartments indexed 0–2; six directed edges without loops, each weight 0,1,2. Each weight is a count of transfers in a stipulated interval, not energy or entropy. For any vector w, net_i equals incoming less outgoing, G=sum w, and C is sum of weights crossing between {0,1} and {2} in either direction. Group all 729 vectors by (net_0,net_1,net_2,G). Compute C with explicit cut membership. Independently check by direct six-variable expressions. The sum of local balances is zero; the net boundary exchange of {2} equals net_2, but C is not its signed difference.

## Findings
347 classes; 143 ambiguous, maximum C spread four. Edge order (01,02,10,12,20,21): (2,2,2,0,0,0) and (0,2,0,2,0,2) both have net (-2,0,2) and total 6, yet C=2 and 6 respectively. The first has four counts exchanged within the combined subsystem, the second none. An intermediate vector (1,2,1,1,0,1) gives C=4. Of course C is identified if internal gross flow is separately reported, since C=G-internal flow (for this specified partition).

## Interpretation
An abstract boundary worksheet therefore needs named partition, units, interval, direction, and gross as well as net flow. This example does not establish irreversibility, heat, energy conservation for an actual process, entropy production, dynamics or dissipative structure. Local net change can arise from initial stocks; no capacity or feasible ordering is assumed. Different partitions or weights change the result. A mismatch in direct cut arithmetic or counterexample balances would falsify the result. Applications are offline ledger summaries of abstract fictional exchanges; no equipment changes or policy promotion. Source context and original constructed claim are distinct.

## Reproduction
Run companion Python 3 code and separate test. Exact finite enumeration; not empirical data or external peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-131-CODE.py
python3 MMM-MAIN-131-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Prigogine 1977 Nobel lecture confirms nonequilibrium context. Exact 729 vectors and all gross cut bounds verified by separate arithmetic. No thermodynamic or infrastructure prescription.
