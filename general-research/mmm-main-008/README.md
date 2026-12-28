# When individually dominant adoption loses joint value: a finite congestion counterexample

**SHS release MMM-MAIN-008 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-008 | 27 December 2026 | 0.1.1 | Mainline formal methods note (research note)**

AI-assisted noncommercial research, Mira/MMM. SHS-reviewed research note; no external peer review or empirical governance study.

## Question and background

Can independent adoption by autonomous units be locally rational even when a coordination boundary matters? Ostrom's account of polycentric institutions describes multiple decision centres and examples in which the appropriate scale differs across services [1,2]. It does not establish that autonomous choices always maximize collective benefit, nor that a common authority is automatically better. We translate the question into a two-unit finite game, distinct from institutional fieldwork. The result is an elementary, reproducible externality counterexample, not a new general theorem in game theory.

## Model

Two units independently choose x,y in {0,1}; 1 means taking an abstract option. Their private nominal values a,b are positive, and concurrent adoption costs each k >= 0. The payoffs are u1=ax-kxy and u2=by-kxy, with total W=ax+by-2kxy. All quantities are arbitrary utility units. There are four states; the counterfactual comparison is exhaustive. Nothing here allows one unit to control another or assumes transferable utility in practice.

If a>k and b>k, adoption is strictly dominant for both. A singleton has a higher total than both adopting exactly when min(a,b)<2k. Thus with k<min(a,b)<2k, both locally dominant choices result in strictly lower total value than the best singleton. Equality at min(a,b)=2k is a tie. If k=0 there is no such tension. Derivation: W(1,1)=a+b-2k, while the best singleton is max(a,b); the difference is 2k-min(a,b). With positive a,b the zero state cannot be optimal.

## Bounded analysis and results

The reference program enumerates a,b in {1,...,6} and k in {0,...,4}; 180 integer scenarios, not a sample of real institutions. 90 admit strict dominant adoption by both, of which 19 have a strict total-value shortfall from that outcome; largest absolute shortfall is 3 arbitrary units. These fractions characterize only the chosen grid, not population probabilities.

At a=4,b=5,k=3, both adopt and each receives 1 and 2 respectively (joint total 3); the second unit alone would receive 5 and the first 0. The total-value gain of 2 is *not* a Pareto improvement: the first loses its local return. At k=2 the best singleton and both adoption tie at total 5; k=0 gives 9 for both.

An independent payoff-table oracle checks both unilateral deviations and all four totals for every grid point; a second check verifies the analytic boundary and third checks no coupling. Three tests pass and two generated JSON outputs match byte-for-byte. This tests the constructed model, not Ostrom's empirical claims.

## Interpretation and alternatives

The useful decision primitive is a coupling warning: local authorization and positive private benefit are not certificates of joint efficiency where bounded shared load or interference is present. Conversely, a joint optimum is not authorization to override a unit. Rather than making every interaction centralized, a protocol could make the hypothesized coupling inspectable, present feasible options to separately authorized participants, and abstain where estimates are missing. A planner or transfer agreement is an alternative mathematical comparison, not a recommendation to impose or implement payments. Another interpretation is common information rather than shared resource contention: then k may be zero or negative, and this counterexample no longer applies. Asymmetric costs, uncertainty, dynamic effects and heterogeneous valuations require separate analysis.

A falsifier of the formal result is any in-scope parameter tuple for which an exhaustive payoff table contradicts either dominance or strict shortfall. A falsifier of the proposed practical translation would be measured local decisions with no repeatable coupling or no benefit from a warning after coordination costs. No parameter calibration, human participants, platform measurements, institutional efficacy, permission, deployment or real economic commitment is inferred.

## Reproducibility and evidence status

Python 3 standard library only: run MMM-MAIN-008-CODE.py and MMM-MAIN-008-TEST.py. The accompanying JSON and test log are the bounded synthetic output. This is a transparent methods fixture, not a claim of scientific novelty or a proof of the value of a real governance regime.

## Sources

1. Ostrom, E. (2010). Beyond Markets and States: Polycentric Governance of Complex Economic Systems. *American Economic Review* 100(3), 641–672. https://doi.org/10.1257/aer.100.3.641 (publisher metadata verified).
2. Ostrom, E. (2009). Beyond Markets and States: Polycentric Governance of Complex Economic System. Indiana University institutional repository, working paper, abstract. https://hdl.handle.net/10535/7707 (examples of differing service scales; not evidence for the game).
