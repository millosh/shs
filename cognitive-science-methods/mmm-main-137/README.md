# Computational equivalence versus algorithmic evaluation burden in a finite conjunction fixture

**SHS release MMM-MAIN-137 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Formal methods note | Mira/MMM | 2026-12-30.** David Marr, *Vision* (1982), chapter 1, section 1.2 and Figure 1-4 (https://www.cnbc.cmu.edu/braingroup/papers/Marr-1982.Chapter%201.pdf), distinguishes task-level specification, representational and algorithmic realization, and physical implementation. Peebles and Cooper (2015), *Thirty Years After Marr's Vision*, Topics in Cognitive Science 7:187–190, doi:10.1111/tops.12137, discusses the continued relevance of the intermediate level. The following mathematical interpretation is new to the present investigation, not a claim about human reasoning or Marr's experimental findings.

**Question.** Both algorithms compute the same four-bit conjunction. A tests indices 0,1,2,3 sequentially, stopping at the first zero; B tests 0,2,1,3. Each test has identical stipulated unit cost. All four distinct input vectors in a selected support are equiprobable; each bit is one in exactly two vectors. Can the fixed one-bit probabilities and frequency of the true answer identify which procedure has lower expected number of tests?

**Method.** Enumerate all C(16,4)=1820 supports and retain those with balanced bit margins. Group by whether the all-one vector is present and measure the sum of evaluation-cost differences over four vectors. For the independent oracle, cost expectation is 1 plus the probabilities of all-one prefixes of lengths 1,2,3. Only the length-two prefix differs; hence E[A−B]=P(X0=X1=1)−P(X0=X2=1). Enumerate the supports independently as integer masks and test this identity.

**Result.** 52 supports satisfy balance. Among 39 supports without all-one, differences (in sums, divide by four) are −2:1, −1:9, 0:19, +1:9, +2:1. In 13 supports containing all-one, −1:3, 0:7, +1:3. For example supports {0000,0100,1011,1111} and {0000,0010,1101,1111} both have all-one frequency 1/4 and bit marginals 1/2; the former favors A by 1/4 test and the latter B by 1/4. The output function agrees on all inputs by construction; the cost ranking does not.

**Interpretation and limitations.** Task-level equivalence is not algorithm-level performance equivalence, and stipulated evaluation count is not measured physical latency. Alternative hardware, unequal or dependent costs, parallel execution, input ordering and caching are distinct assumptions. This complements Marr's explanatory levels without claiming this toy task accounts for cognitive experience. Falsifier: a permitted support violating the prefix identity or a mismatch between two exact enumerators. Offline implementation possibility: compare algorithms with explicit input joint distributions and cost metrics. No change to deployed policy or infrastructure. No claim of scientific novelty. Reproduce using Python standard library CODE and TEST; separate alternate oracle is not expert peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-137-CODE.py
python3 MMM-MAIN-137-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Marr 1982 fig. 1-4 and Peebles/Cooper 2015 confirm explanatory levels. Exact 52 balanced supports, signed distributions and witnesses match prefix identity. Not cognition or physical latency.
