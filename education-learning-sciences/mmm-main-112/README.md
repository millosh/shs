# Equal study counts, divergent objective and retention-horizon schedules

**SHS release MMM-MAIN-112 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAIN-112 — 29 December 2026 — formal education and learning-science methods note, SHS internal review completed; external disciplinary review pending.

Cepeda, Pashler, Vul, Wixted and Rohrer (2006), Distributed practice in verbal recall tasks: a review and quantitative synthesis, Psychological Bulletin 132, 354–380, https://doi.org/10.1037/0033-2909.132.3.354 (public abstract https://pubmed.ncbi.nlm.nih.gov/16719566/), analyzed distributed-practice evidence and identified a joint role of interstudy and retention intervals. We ask in a distinct stipulated mathematical model whether equal study counts identify a schedule independent of the objective and evaluation delay. This is neither their model nor empirical educational advice.

Two anonymous items start with proxy score zero. At each of eight slots, multiply both scores by their stipulated decay factors dA=3/4, dB=1/2, then study exactly one item, replacing its decayed score x with (1+x)/2. Each item is studied exactly four times. The test proxy is the state after the last slot or after three more decay-only steps. Compare maximizing the sum of scores versus maximizing the smaller score. All C(8,4)=70 schedules are enumerated in exact rational arithmetic.

| Delay | Sum optimum (schedule) | Minimum-score optimum (schedule) |
|---:|---|---|
| 0 | 18083/16384 (BBAABAAB) | 277/512 (AABBBAAB) |
| 3 | 88483/262144 (BBBAABAA) | 85/1024 (AAAABBBB) |

Each displayed optimum is unique within its own objective and delay. Delayed evaluation favors different schedules in this fixture; notably the max-min schedule becomes blocked, not interleaved. The result does not contradict distributed-practice experiments because no empirical spacing effect is calibrated here. An independent oracle expands each study contribution as one-half multiplied by its subsequent decay factors and one-half for every later study of the same item. It reproduces all reported optima over the 70 sequences.

Alternative interpretations: pure additive increments, retrieval difficulty, error feedback or adaptive practice could change the objective and preferred schedule. The two arbitrary decay rates and saturation rule are entire model assumptions, not measured learning parameters; performance proxy is not actual recall, grades, comprehension or learner ability. Falsifier: an enumerated schedule exceeds its asserted optimum or an independent symbolic expansion differs. An offline educational scheduling evaluator can require explicit horizon, objective and model validity, not implement a teaching policy. No actual students, data or deployment; scientific novelty not established. Same-author alternate numerical check, independent domain review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-112-CODE.py
python3 MMM-MAIN-112-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Cepeda et al. 2006 supports joint interstudy/retention intervals. Both objective optima for two horizons and all 70 schedules match contribution expansion. Abstract decay proxies only, no learning advice.
