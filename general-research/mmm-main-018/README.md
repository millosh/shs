# Internalizing a shared-resource externality cannot guarantee unique or globally optimal coordination

**SHS release MMM-MAIN-018 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-018 | Bounded institutional-economics methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

We exhaustively compare private and externality-adjusted score games over 768 artificial three-agent resource scenarios. Adjusting individual incentives so unilateral changes agree exactly with a stipulated aggregate objective ensures that every global optimum is an equilibrium, yet inefficient equilibria persist in 612 scenarios. The worst equilibrium improves in 463 scenarios but worsens in 123. The model isolates the difference between incentive alignment and coordinated outcome selection; it does not prescribe taxation, resource control or real institutional design.

## Background and question

Ostrom's institutional analysis distinguishes common-pool resources from other goods by subtractability of use and difficulty of exclusion; actual institutions involve diverse rules and local conditions. Monderer and Shapley's exact potential game framework relates unilateral payoff increments to an aggregate potential. We construct a small stylized resource game to ask whether aligning unilateral incentives with an aggregate criterion suffices to make all equilibria global optima.

## Methods

Three anonymous agents choose integer claims x_i in {0,1,2}. The renewal/reference allowance r is 1–4; excess e=max(0,sum x−r). Each agent receives stipulated benefit b_i x_i and bears a shared-excess loss c e, with b_i=1–4 and c=1–3. These dimensionless units are not actual resource, trust, monetary, welfare or enforcement measurements. The aggregate score is W=sum b_i x_i−3ce. This is the original total physical-score criterion; we do not interpret the adjusted score as money or count transfers as actual welfare.

Private score u_i=b_i x_i−ce. Adjusted score v_i=u_i−2c(e−max(0,sum_{j≠i}x_j−r)), a mathematical marginal-externality adjustment. For fixed other claims, v_i differs from W by a constant; therefore unilateral differences coincide. A pure Nash equilibrium is a state where no unilateral alternative improves the corresponding score strictly (ties allowed). Enumerate all 4^3 × 4 × 3 =768 parameter scenarios and 27 states per scenario. Compare all pure equilibria by W. Private score also has an exact potential sum b_i x_i−ce; both games have a pure equilibrium on this finite domain. Existence of a global W maximizer establishes at least one adjusted equilibrium per scenario, not global optimality of every local maximum.

## Results

| Criterion | Private | Adjusted |
|---|---:|---:|
| Scenarios with every equilibrium optimal | 104 | 156 |
| Scenarios with some optimal equilibrium (inclusive) | 458 | 768 |
| Scenarios with no optimal equilibrium | 310 | 0 |
| Equilibrium instances over all scenarios | 2769 | 3924 |
| Inefficient equilibrium instances | 2029 | 2331 |
| Largest worst-equilibrium W gap | 30 | 6 |

The adjusted worst-equilibrium score improves in 463 cases, worsens in 123, and ties in 182. Example: b=(1,2,3), r=1, c=2; allocation (1,0,0) is adjusted-stable at W=1, but (0,0,1) yields W=3. Neither agent can gain by changing alone from the first allocation because the costly excess or abandonment intervenes. Joint reallocation is a different mechanism. Counts of equilibria are not comparable probabilities; each scenario may have multiple outcomes. The fixed score is not a measure of real welfare.

## Interpretation, alternatives, assumptions and falsifiers

An incentive-compatible unilateral potential need not solve coordination or equilibrium selection. The modeled score does not establish authorization, fairness, participation, enforcement or ecological viability. Actual commons can feature repeated interactions, local rules-in-use, heterogeneous loss and rights, monitoring cost, uncertainty, shifting replenishment and exclusion; all are excluded. A cooperative coordinated search, constrained allocation with verified consent, or different score may change outcomes, but none is implemented here. An abstract read-only audit can separately report existence, worst case, diversity of equilibria and global optimum for an already qualified model. A counterexample to score difference identity, exhaustive counts, or equilibrium definition falsifies this construction. Replacing the stipulated loss or action domain requires fresh qualification, not extrapolation. No general tax or governance recommendation.

## Reproduction

Python 3 standard library; run the included code and test files by their full names. Three test groups check independent one-dimensional best-response lists, potential-difference identity, global maximum existence and an inefficient coordination witness. Same-run deterministic QC is not expert review. All data are generated by exact integer enumeration.

## Sources

- Elinor Ostrom, Beyond Markets and States: Polycentric Governance of Complex Economic Systems, Nobel lecture (2009), common-pool resource classification and institutional analysis. https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf
- Dov Monderer and Lloyd S. Shapley, Potential Games, Games and Economic Behavior 14 (1996), 124–143, exact potentials and equilibrium characterization. https://people.csail.mit.edu/jrennie/trg/papers/monderer-potential-96.pdf
The theory is established; the finite scenario counts and illustration are original to this research record, not a scientific novelty assertion.
