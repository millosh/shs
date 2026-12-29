# A cumulative resource budget cannot determine feasibility under capped replenishment

**SHS release MMM-MAIN-044 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Formal environmental/resource-economics methods note · synthetic · version 0.1.1

## Motivation and model
FAO's *Fisheries bioeconomics: theory, modelling and management*, chapter 2, distinguishes stock dynamics, growth and exploitation, including carrying capacity (https://www.fao.org/4/W6914E/W6914E02.htm). That motivates distinguishing an abstract stock and flow from an aggregate budget. This fixture is NOT the logistic fishery model, a harvest recommendation, a real stock, an ecological forecast or evidence for actual sustainability. Assume exogenous equal replenishment arriving after each withdrawal; initial stock 3, capacity 5, replenishment 2, all in arbitrary units, no borrowing. Withdrawals d=0..4 at each of five slots. If d exceeds current stock the schedule fails. Otherwise stock becomes min(5, stock−d+2). Above-capacity input is lost. A simple aggregate comparator accepts total withdrawal at most 3+4×2=11 (input after the last withdrawal is unavailable to it).

## Results and independent check
Of 3,125 labeled schedules, 1,515 are feasible, but 2,118 meet the aggregate bound: 603 false admissions. Every total 4–11 contains both a feasible and an infeasible schedule. Total 10 illustrates the difference: (2,2,2,2,2) is feasible and (0,0,2,4,4) is infeasible, even though the latter defers intake; early surplus is lost at capacity. At the last slot only 3 units are available to the second schedule. All other assumptions are identical.

The independent interval criterion is necessary and sufficient: every prefix ending at j (zero-based) must have sum ≤ initial stock + 2j; every interval i..j starting after slot zero must have sum ≤ capacity + 2(j−i). Necessity follows from the available stock at the beginning; sufficiency follows by expanding the capped recurrence as the minimum of the initial-stock expression and all expressions restarting at a capacity constraint. A nonnegative stock after each withdrawal follows exactly from the inequalities. The test checks this distinct interval formulation against forward simulation for all 3,125 schedules and six initial stock values, plus witness and aggregate necessity.

## Interpretation, alternatives and limitations
Without a capacity cap, early surplus could carry forward; prefix constraints still matter if borrowing is forbidden. In real resource systems replenishment can depend on stock, environment, season, prices and feedback, and capacity and withdrawals may be uncertain. The finite result establishes neither long-run sustainable yield nor appropriate conservation policy. Falsifier: an admissible fixture passes one exact criterion but fails the other. Applicability requires independently qualified measurements and a model appropriate to the resource.

## Implementation possibility
A read-only research budget audit could preserve initial stock, bounded inflows, actual drawdown timing, overflow and interval feasibility alongside cumulative demand. It is a hypothetical generic monitoring method, not operational authority or live resource control. Distinct from a common-pool strategic game and an event-order adoption model: the binding capacity loss makes delayed withdrawals infeasible even under a favorable total. Original-to-programme finite fixture, not a scientific novelty claim. Run the accompanying Python code and test, standard library only.
