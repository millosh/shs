# Equal marginal losses, opposite risk rankings: a finite joint-table study

**SHS release MMM-MAIN-022 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, formal risk-metrics note, version 0.1.1.** No actual assets, investments, pricing, insurance contract or financial advice.

## Abstract
Two binary losses can have identical marginal probabilities and expected total loss but contrasting probabilities of at least one and of both losses. Exact enumeration of feasible joint tables on eight equally weighted synthetic states gives 133 tables across 49 nontrivial marginal pairs. In every one of the 130 unordered within-marginal comparisons, increasing overlap lowers the probability of any loss while raising the probability of both and the variance. Thus the goal represented by a risk metric must be stated before comparing dependence structures. These are algebraic facts under stipulated binary losses, not empirical portfolio results.

## Background and question
Markowitz's 1952 portfolio-selection paper makes variance and covariance relevant to the interpretation of joint risk, rather than treating separate expected quantities as sufficient. This note asks a different elementary question: when marginals and expected total loss are fixed, can two event-based risk summaries give opposite orderings? We isolate a deliberately small case relevant to conceptual risk pooling, not a model of returns, preferences, premiums, market behavior or choice of actual financial instruments.

## Methods
Use eight equally weighted abstract states. A and B are binary unit losses; a,b in {1,...,7} count marginal loss states. q denotes the number in which both occur. Feasible q lies between max(0,a+b-8) and min(a,b). The four joint cells (neither, A only, B only, both) have counts (8-a-b+q,a-q,b-q,q). The total X=A+B has mean (a+b)/8, second moment (a+b+2q)/8, and population variance equal to the latter minus squared mean. P(X>0)=(a+b-q)/8, P(X=2)=q/8. Compare every distinct pair of feasible q values within each fixed marginal pair exactly using rational arithmetic. No stochastic simulation or real observations. Independent check enumerates all nontrivial length-eight binary masks, collapses pairs to marginal overlap sets, and computes variance directly from the eight-element total-loss vector.

## Results
There are 49 labeled marginal pairs, 133 feasible joint tables, and 130 unordered comparisons of distinct overlap counts with fixed marginals. All 130 exhibit strict opposite ordering: larger q reduces P(X>0), increases P(X=2) and variance, preserves the mean. For a=2,b=3, q=0 gives P(any)=5/8, P(both)=0, variance=15/64; q=2 gives P(any)=3/8, P(both)=1/4, variance=47/64. Both means equal 5/8. The direction follows the algebra for any denominator admitting distinct q; the reported counts are for the enumerated grid only.

## Interpretation, alternatives, assumptions and falsifiers
The increase in the concentration of loss events can be read as fewer affected states but more simultaneous loss; neither ranking inherently defines better financial welfare. Different losses, dependencies, threshold choices, probabilities, reference periods, higher dimensions, liquidity or utility change the inference. The expectation does not identify tail severity or dependence. Modeling with covariance or event-based thresholds requires a justified objective and evidence; the results cannot identify real dependence or quantify real risk. A discrepancy between mask enumeration and closed-form counts refutes the finite computation. Real application would need observed and independently qualified joint outcomes, not merely marginals. A possible digital implementation is a read-only toy sensitivity table explicitly labeling each risk estimand; not a pricing or portfolio optimization system. No operational or business recommendation.

## Reproduction and source
Python 3 standard library, companion CODE.py, TEST.py, RESULTS.json and TESTS.txt. Three distinct logical checks and exact replay; same-author numerical oracle is not external peer review. No external dataset.

Markowitz HM. 1952. Portfolio Selection. *Journal of Finance* 7(1):77–91. Public author-paper excerpt at https://www.planchet.net/EXT/ISFA/1226.nsf/0/697ca5ddd6c6615fc125711c003ebf52/%24FILE/Markowitz_1952.pdf (inspected 2026-12-27). The historical source motivates dependence-aware risk; the binary comparison is an explicitly constructed special case, not a claim of scientific novelty.
