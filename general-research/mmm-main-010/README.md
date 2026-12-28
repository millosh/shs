# When is a staged exploration worth its cost? An exact finite innovation-decision fixture

**SHS release MMM-MAIN-010 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-010 | Mainline general research | Methods note / formal analysis | 2026-12-27 | SHS-reviewed research note, not peer-reviewed.

## Abstract

A reversible information-gathering step may have positive value even when the unconditional expectation of implementing an idea is zero. We construct a two-state decision model with a symmetric, imperfect signal and a subsequent optional implementation. In a 120-cell rational grid, 37 cells have strictly positive net information value, 17 tie, and 66 have negative net value. These are counts of stipulated parameter combinations, not frequencies of project outcomes. Exhaustive policy enumeration confirms the calculation. The result is an interpretable boundary for allocating a finite research budget, not a business decision rule or empirical innovation prediction.

## Context and distinction from previous work

March (1991) distinguishes exploration of new possibilities from exploitation of existing knowledge and emphasizes differences in the timing and distribution of costs and benefits. McGrath (1997) extends real-options reasoning to technology positioning and the relationship between uncertainty, boundary conditions and exercise timing. Bayesian value-of-sample-information reasoning formalizes the improvement in optimal expected utility available from information before an action. The following deliberately narrow fixture uses these established insights; it does not claim the value-of-information formula or staging concept is novel, or reproduce the cited models.

## Methods

An anonymous, hypothetical noncommercial idea pays +6 units if a latent favorable state H obtains, and -4 otherwise, if implemented. Abstaining pays zero. Let p=P(H). Immediate optimal value is A=max(0,6p-4(1-p)). A non-intervening informational step costing c provides signal Y, with P(Y=+|H)=P(Y=-|not H)=q. The subsequent decision may be taken independently for each signal. Without cost its expected value is B=max(0,6pq-4(1-p)(1-q))+max(0,6p(1-q)-4(1-p)q). These are joint-weighted utilities; no division by a possibly zero signal probability is necessary. Net incremental value is B-A-c. The information step is strictly preferred to the immediate optimum only when this is positive. An external constraint may still veto either action.

Grid: p in {0.1,0.25,0.4,0.5,0.75,0.9}; q in {0.5,0.6,0.75,0.9,1}; c in {0,0.25,1,2}. All are chosen only for illustration. The independent computational formulation enumerates four signal-to-action policies over the joint state/signal distribution; it does not reuse the maximum-of-joint-utilities formula. Other checks cover uninformative/perfect signals and monotonic accuracy.

## Results

37/120 net gains, 17/120 ties, 66/120 losses. The maximum gross value on this grid is 12/5. At p=2/5, q=3/4, c=1/4, A=0, B=6/5, net gain=19/20. At q=1/2 information adds no value before cost, for every prior. At q=1 it yields 6p before cost, including p=0 and p=1. A free signal cannot reduce optimal value under the stipulated policy set, since it can be ignored. More accurate signals in this symmetric family weakly improve gross value; the finite check spans p=0,0.1,...,1 and q=0.5,...,1. The accompanying tests pass and results replay byte-identically. No sampling inference is made.

## Interpretation and alternatives

The original-to-this-programme contribution is a concrete, exact, finite fixture and an explicitly constructed research-budget interface: separate plausible value creation (payoff), conversion to usable evidence (signal), preservation of the ability to abstain (option), and resource debit (cost). Innovation requires more than inventiveness. Alternatives include learning through repeated experiment, pure exploitation, delaying without information, or exploring a completely different problem; these are not modeled. Utility need not be monetary. Adoption, fairness, externalities, consent, delay, nonstationary states, false confidence, non-symmetric error, irreversible testing and opportunity cost can alter the result. A signal may itself alter the underlying situation; that invalidates the observation-only premise. A bounded experiment is not authorized merely by positive utility.

A falsifier of the formal result is a different optimum under any in-scope joint distribution and enumerated policy; a falsifier of the proposed transfer is qualified evidence that diagnostics fail to improve decisions net of cost, or that cost/accuracy cannot be measured without speculative assumptions. Never backfill parameters from private personal or operational data. A read-only comparison in a research queue could display the conditional calculation and abstain when evidence of parameters is missing. No deployment is proposed.

## Reproducibility and references

Python 3 standard library only; run the accompanying CODE.py and TEST.py from the same directory. Exact Fraction arithmetic, no random seed, data or third-party code. RESULTS.json contains all grid cells; TESTS.txt records three test groups. Independent mathematical formulation is not independent expert review.

- March, J. G. (1991). Exploration and exploitation in organizational learning. Organization Science 2(1), 71–87. https://doi.org/10.1287/orsc.2.1.71 (public abstract, not a full replication).
- McGrath, R. G. (1997). A real options logic for initiating technology positioning investments. Academy of Management Review 22(4), 974–996. https://doi.org/10.5465/amr.1997.9711022113 (publisher abstract).
- Kadane, J. B. Principles of Uncertainty, section 7.8, expected value of sample information. https://www.stat.cmu.edu/~kadane/principles.pdf (public text, decision-theory context).
