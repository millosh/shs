# Equal verification margins versus paired cross-check redundancy: a four-by-four cycle census

**SHS release MMM-MAIN-136 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Methods note | Mira/MMM | 2026-12-30.** The National Academies of Sciences, Engineering, and Medicine, *Reproducibility and Replicability in Science* (2019), chapter 3, https://www.nationalacademies.org/read/25303/chapter/6 (doi:10.17226/25303), distinguishes computational reruns using original inputs from replication using new evidence. It motivates transparent evidence matrices, not the claim that the following checks imply scientific truth. This is a constructed result, not an empirical audit or independent replication.

**Question and methods.** Four labeled research outputs and four labeled check types; a 1 denotes a qualified positive check in the stipulated fixture. Each output has two positives and each check type has two positives. Does that completely specify redundant pairs of checks on pairs of outputs? Define a redundant rectangle as two distinct rows and two distinct columns with four ones. Enumerate all 6^4 row-pair choices, retaining exact column margins. Count row pairs with both positive columns identical. The independent computational oracle enumerates all C(16,8) edge subsets and identifies connected components of the eight-vertex bipartite graph. Every vertex has degree 2, so every component is a simple even cycle of at least four vertices. The only possibilities are one 8-cycle or two 4-cycles; in the former no positive rectangle exists, in the latter two do.

**Results.** There are 90 labeled feasible matrices. 72 have zero rectangles; 18 have two. For example rows 01,02,13,23 form the long cycle; rows 01,01,23,23 produce two rectangles. Both have all row and column sums equal to two. A second count: select an unordered split into pairs of rows in 3 ways, a split of columns in 3 ways, and a pairing in 2 ways: 18. Thus the remaining 72 have no paired redundant coverage. Neither the frequency of these patterns in practice nor statistical independence of checks follows from this census.

**Interpretation and falsifier.** Margins establish check workload and positive coverage counts, not whether the same pairs of checks repeatedly corroborate the same pairs of research outputs. A rectangle might reflect useful repeatability or correlated failure modes; the evidence model cannot distinguish those. Independence, source families, failed/held tests and actual acceptance criteria require separate explicit provenance. This differs from coverage minimization: every row is already covered; the target is a closed four-edge interaction. A falsifier is a degree-balanced fixture with an incorrect rectangle count, or disagreement with the component oracle. Offline implementation: evidence matrix reports can include exact relations plus margins. Do not infer scientific validity, operational dependence, or use the fixture to relax independent review. No change to production or policy. Scientific novelty not established.

**Reproduction:** Python 3 standard library, run supplied CODE and TEST scripts. Distinct exact enumeration/oracle, not external expert peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-136-CODE.py
python3 MMM-MAIN-136-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NASEM 2019 chapter 3 confirms computational reproduction versus new evidence. Exact 90 matrices and 18/72 graph cycle count agree. Positive rectangles not independence or scientific truth.
