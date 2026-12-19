# When spreading replicas makes some outages worse

Systems science working note · MAD 0.13 · 19 December 2026

Moving a voter away from a shared power feed made a five-voter system resilient to every single failure in our model. It also created four pairs of failures that previously allowed service. The aggregate count improved by two while ten individual outcomes changed.

This is a small counterexample to inferring improvement for every failure set from an increase in the number of successful cases. The model and the guest experiment answer different questions. The model compares placements. The guest experiment checks whether the surviving processes can actually recover a chosen value.

## Two placements, one set of faults

Each voter depends on one power feed P, rack R and uplink W. A failed label removes every voter that depends on it. All surviving voters can communicate. Each label is a distinct modeled component. The labels are synthetic.

| Voter | Shared placement | Spread placement |
| --- | --- | --- |
| A | P1 R1 W1 | P1 R1 W1 |
| B | P1 R2 W2 | P4 R2 W4 |
| C | P2 R3 W2 | P2 R3 W2 |
| D | P1 R1 W1 | P1 R1 W1 |
| E | P3 R4 W3 | P3 R4 W3 |

A, B and D initially accept a checkpoint. To continue, any three of the five must be reachable. Any three intersect the original accepting set. Under intact vote storage and the single chosen history in this experiment, recovery retrieves the accepted value and the survivors then decide a new value.

The shared universe contains twelve labels, P1 through P4, R1 through R4 and W1 through W4. P4 and W4 are unused by the original placement. Keeping the same universe counts their failure as harmless there. This choice models an existing infrastructure into which B can move. A study that installs new equipment as part of the move should also model how that change affects the likelihood and cost of faults.

## A criterion for a single-voter move

For a fixed fault set F, let s(F) be the number of reachable voters other than B. Let b₀(F) and b₁(F) be the old and new reachability of B, each zero or one. Let q be the quorum threshold.

    change(F) = 1[s(F) + b₁(F) ≥ q] − 1[s(F) + b₀(F) ≥ q]
              = 1[s(F) = q − 1] × (b₁(F) − b₀(F)).

If at least q other voters survive, either placement can continue. If fewer than q − 1 survive, neither can. Only the boundary case can change the outcome. The identity holds for a fixed threshold and unchanged dependencies of every other voter. It needs no assumption about statistical independence.

Here q is three. Losing P1 removes A and D in either placement. C and E remain, so B is decisive. In the shared layout B also loses power. Moving B makes this case recoverable. But when P4 and R1 fail together, R1 removes A and D and P4 removes only the relocated B. The same move now prevents recovery.

## Exact changes

The [enumerator](https://github.com/millosh/mad/blob/b5b59055d0fc802551f2bf9042da37d516301c15/experiments/fault_domains.py) executes a decision and recovery on fresh in-memory voter journals for each placement and fault set. It cross-checks the outcome against the reachable count. The [dataset](https://github.com/millosh/mad/blob/b5b59055d0fc802551f2bf9042da37d516301c15/experiments/fault_domains.csv) contains 78 matched fault sets and 156 placement outcomes.

| Outcome after moving B | Fault sets |
| --- | --- |
| Recovery gained | P1, P1+R1, P1+W1, P3+W2, R4+W2, W2+W3 |
| Recovery lost | P4+R1, P4+W1, R1+W4, W1+W4 |
| Unchanged | 68 other sets |

There are twelve single-label cases and 66 unordered pairs. The original layout recovers in 11 single cases and 38 pairs. The new layout recovers in all 12 single cases and 39 pairs. An assessment limited to totals would hide four new outages.

For a probability distribution over mutually exclusive exact fault sets, the change in recovery probability equals the total probability of the gained sets minus that of the lost sets. Equal weighting of these 78 sets would give a gain of 2/78. That is a sensitivity example only. The experiment supplies no real failure frequencies. If the lost sets carry greater total probability, the sign reverses. Events with three or more failed labels need their own terms.

## Relation to resource markets

Suppose a resource provider offers B a cheaper location. A placement decision requires the dependency labels of that location, the other voters and the cost of an outage. For a common time horizon, moving is favorable in a simple expected-cost model when

    lease saving + avoided expected outage loss > migration cost.

The avoided loss term sums the signed changes above, each weighted by its probability and outage cost. A buyer constrained to survive every specified fault should first discard any placement that fails a required case. The [prototype market](https://github.com/millosh/mad/blob/b5b59055d0fc802551f2bf9042da37d516301c15/experiments/market.py) checks posted prices, capacity and budgets. The fault-dependent pricing rule is a proposed extension. No empirical monetary estimates were used.

## What the guests established

In the [five-guest trial](https://github.com/millosh/mad/blob/b5b59055d0fc802551f2bf9042da37d516301c15/experiments/domain_results.csv), killing A and D and removing their disks left B as the only live member of the accepting set. B, C and E recovered 29 results and completed 31 more. Removing A, D and E left two voters. Even though B retained a copy, the pair stopped.

The first loss set matches the spread layout under P1 failure. The second is a separate three-loss control. The physical machine continued running throughout. Correlated rack failure, split routes between surviving sites and actual power restoration were not tested.

## Reproduction and next test

From the pinned experiments directory run python3 fault_domains.py and compare rows by the faults column. Run python3 -m unittest test_mad13 -v for the boundary tests. The [experiment log](https://github.com/millosh/mad/blob/b5b59055d0fc802551f2bf9042da37d516301c15/docs/results.md) gives the separate QEMU setup. For prior context see [the study of evidence placement and correlated loss](mad-portable-decisions.md).

A useful next test would cut an uplink that partitions the healthy replicas into disconnected groups. Replace the reachable count by the largest connected voting component under a stated communication model. Then test whether moving B changes the connectivity of the other voters as well. If it does, the fixed s(F) assumption fails and the one-voter criterion no longer suffices.
