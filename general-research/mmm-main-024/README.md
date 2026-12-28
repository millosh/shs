# Reference changes can reverse a fixed lottery ranking: a finite diagnostic

**SHS release MMM-MAIN-024 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — computational methods note, 2026-12-27. SHS-reviewed research note; not peer reviewed.

## Question and evidence
Kahneman and Tversky's *Prospect Theory: An Analysis of Decision under Risk* (1979), [public paper](https://faculty.econ.ucdavis.edu/faculty/nehring/teaching/econ106/readings/kahneman-tversky-prospect-theory.pdf), describes evaluation relative to gains and losses rather than final assets alone. We isolate one model component: reference-dependent piecewise-linear scoring. This is not a replication of their experiments, an estimate of human preferences, or a full prospect theory model (no probability weighting, fitted curvature or framing experiment). Question: can changing just a common reference alter strict rankings of fixed, equally probable two-outcome options?

## Method
Let outcomes and reference be integers −3 through 3; each option is an unordered pair with replacement, equally weighted. Define v(x,r)=x−r for x≥r and 2(x−r) otherwise. Compare sums of the two values (twice expected value). Exhaust all 28 options and 378 distinct unordered option pairs over seven references. A reversal means both strict signs occur; ties alone are not reversals. Exact integer arithmetic; no random seed or dependencies. This choice of slope is synthetic and not empirical.

## Results
3/378 pairs strictly reverse; 342 have one constant strict sign; 33 exhibit ties without strict reversal; none are tied throughout. 308 pairs are comparable by sorted componentwise dominance, none of which reverses. For A=(−3,2), B=(−1,−1), twice scores at references −3…3 are A=(5,2,−1,−4,−7,−10,−14) and B=(4,2,0,−4,−8,−12,−16): ranking signs +,0,−,0,+,+,+. Increasing the reference therefore need not change the rank monotonically. The finite prevalence is not a measured behavioral frequency. Monotonicity of v in x proves dominance preservation independent of enumeration. Translating both outcomes and reference equally is invariant, different from moving just the reference. With identical slopes the reference cancels from pairwise score differences.

## Interpretation, alternatives and falsification
The result isolates a representational sensitivity rather than an objective change in options or causal effect on behavior. A legitimate goal change could alter the relevant reference; a measurement convention should not silently change it. Expected linear utility, nonlinear final-asset utility, or different reference formation can yield other rankings. The formal claim is falsified by a reproduced contradictory strict sign or a dominance counterexample under identical assumptions; behavioral transfer requires separate prospective and ethically qualified evidence. A proposed implementation is a reference-sensitivity report for non-actionable synthetic decision evaluation: record the reference, sweep justified alternatives, flag ties separately, and keep authority independent. No financial advice, persuasion or policy promotion. Original-to-programme finite diagnostic, no scientific novelty claim.

## Reproducibility
Run python3 MMM-MAIN-024-CODE.py and python3 MMM-MAIN-024-TEST.py from this directory. JSON contains exact counts and witness. Independent formula oracle (hinge expression), translation and monotonicity/dominance verification are deterministic; three test functions pass. This is independent computational cross-check, not independent expert peer review.
