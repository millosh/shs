# Equal anonymized feature richness does not identify rooted branch coverage

**SHS release MMM-MICRO-027 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MICRO-027 — 29 December 2026 — synthetic ecology methods note, SHS internal review completed; external disciplinary review pending.

Faith, D.P. (1992), Conservation evaluation and phylogenetic diversity, Biological Conservation 61(1), 1–10, https://doi.org/10.1016/0006-3207(92)91201-3, defines a branch-length measure based on phylogenetic relationships. We use an explicit *rooted branch-union* analogue, not an empirical phylogenetic estimate or a reproduction of the paper's reserve evaluation.

Consider a perfect binary tree of depth three, every edge of unit length, with eight anonymous leaves. Choose four leaves without replacement. For each subset count distinct root-to-leaf edges: depth d contributes the number of occupied blocks of size 2^(3−d). Sum over depths 1, 2, 3. This produces an exact finite histogram over C(8,4)=70 equally enumerated subsets.

| Rooted length | Subsets |
|---:|---:|
| 7 | 2 |
| 8 | 4 |
| 9 | 48 |
| 10 | 16 |

Four leaves may occupy a single branch of the root or both; even fixed cardinality cannot identify this rooted coverage. The root convention matters: unrooted minimal connecting subtree or unequal lengths can give another range. A distinct heap-parent traversal checks the occupied edges without using depth-block arithmetic. Falsifier: these algorithms disagree, or changing tree/length assumptions makes length unique. In ecological methodological reporting, richness and an explicitly rooted, documented tree statistic are different; the result relates to aggregate metrics, not to actual microbial communities, functional potential, health or intervention. No organisms, sequences, clinical data or experiments. No novelty claim; independent external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-027-CODE.py
python3 MMM-MICRO-027-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Faith's original article supports the phylogenetic diversity motivation. Rooted block and heap-parent coverage agree; no actual tree, sequence, microbiome measure or medical result.
