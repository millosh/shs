# Equal feed grade and bulk yield do not identify component recovery across heterogeneous packets

**SHS release MMM-MAIN-140 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mineral accounting methods note | Mira/MMM | 2026-12-30.** University of Alaska Fairbanks, AMIT 135 Lesson 2, *Circuit Mass Balancing*, https://millops.community.uaf.edu/amit-135/amit-135-lesson-2/ (accessed 2026-12-30), distinguishes mass yield C/F from component recovery Cc/Ff. We examine a finite idealized accounting case, not design or operation of a mineral process.

**Model.** Four equal feed packets with component fractions g=(1,2,3,4)/5; nonselective accepted mass fractions y=(1,2,3,4)/5 can be assigned in 24 permutations. Each packet is internally uniform for accounting purposes, with no creation/loss. Overall feed grade is 1/2 and mass yield 1/2 for every assignment. Component recovery is sum(g_i y_i)/sum(g_i). Accepted component mass plus rejected component mass equals feed component mass exactly. This is a postulated accounting model, not a claim that real equipment achieves nonselective splitting or these grades.

**Results.** Recovery ranges exactly 2/5 to 3/5 at fixed feed grade and yield, with eleven distinct values. The reverse pairing gives 20/50, aligned pairing 30/50; both extreme values occur once in 24 permutations. A simple exchange shows (g_i-g_j)(y_i-y_j) changes the unnormalized dot product when swapping yields; sorted and reverse-sorted pairings are therefore extremal. With equal masses the difference from bulk yield equals Cov(g,y)/mean(g), using population covariance. An independently coded recursive pairing and integer cell accounting verifies the entire histogram and conservation; counts are not measured recoveries or probabilities of an actual operation.

**Interpretation.** Aggregate assay and bulk mass yield are insufficient when grade and routing fraction covary; retaining matched packet records or product grade resolves the stipulated ambiguity. The case is complementary to conservation of components but distinct from net transformation extent or capacity-constraint exceedance. Alternative reading: if individual packet grade and routing are independent in a justified stochastic model, expected covariance is zero; independence is not implied by the marginals. Unequal packet masses, selective separation, assay error, moisture or transient storage require a different balance. Offline MMM evidence audit can retain linkage and explicit unit assumptions; no equipment control, extraction instructions or industrial validation. Falsifier: a qualifying permutation violates the extrema or the distinct cell oracle disagrees. Python 3 standard library. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-140-CODE.py
python3 MMM-MAIN-140-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. UAF AMIT135 lesson 2 supports grade/yield/recovery distinction. Exact 24 permutations and conserved accounting witnesses agree; abstract fractions only, no extraction operation.
