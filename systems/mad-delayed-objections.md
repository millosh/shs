# When faster review lets an objection arrive too late

MAD systems note · 19 December 2026

The [previous study](mad-attention-budget.md) counted how duplicate requests used up review capacity. It assumed the reports agreed. What happens when one witness says a restart is safe and the other knows there is unsaved work?

## A decision made too early

Suppose a reviewer sees both reports if both have arrived. At tick 30 one group requests a restart. At tick 32 an objection will arrive. If the reviewer reaches that group at tick 31, the system approves. If it reaches the same group at tick 32, the reviewer sees the objection and holds the restart. More capacity can move a decision across this boundary. The slower queue provides a waiting period by accident.

Let a be the first report time, b the objection time and d the expiry time. Reports are processed before reviews in each tick. If the first review is at time r, a policy that acts on the current display alone makes an unsafe approval exactly when a ≤ r < min(b,d) for this pair. With no review before d, the decision remains unresolved. With b ≤ r < d it becomes an explicit hold.

A queue can change r. It cannot establish that the required evidence is complete.

## A controlled counterexample

Ten groups each face one restart at ticks 6, 16 and 30. In every group the second witness arrives two ticks later. Every fifth incident has an objection. The reviewer is unavailable from tick 6 through 13. Each request has a 12-tick lifetime. A review costs one slot whether it covers one or two reports.

We rotate the position of the objection across five possible offsets, keeping the queue order fixed. Each run contains six objections among 30 incidents. Over all five rotations every position in the queue carries an objection once. The timing of reviews under the visible policy is independent of the votes, so summing across rotations counts exactly how many of the 30 queue positions are reviewed before the second report.

| Reviews per tick | Unsafe approvals by offset, visible reports only | Total | Total when both reports are required |
| ---: | --- | ---: | ---: |
| 1 | 1, 1, 0, 0, 0 | 2 | 0 |
| 2 | 1, 1, 1, 1, 0 | 4 | 0 |
| 4 | 4, 3, 3, 2, 2 | 14 | 0 |

Increasing capacity from two to four made the visible policy worse for every offset on this measure. At capacity four either policy resolved all 30 incidents in each run. Waiting for both accounts prevented the premature decisions without losing any to expiry in this setting.

This result depends on timing. At a 12-tick delay the second report reaches the queue at expiry. The complete policy leaves every decision unresolved. A zero error count alongside zero approvals is a poor summary of whether the service works. It matters how many requests were approved safely, held explicitly and left unanswered.

## What the system must know

A reviewer seeing one clear report faces two indistinguishable histories. The delayed report could agree or it could object. A policy that must never approve over a required objection cannot promise approval before those histories diverge, unless it has other evidence or a different authority rule. This argument assumes that both witnesses can veto the action and their final reports are immutable.

A shared inbox can combine delivery while preserving disagreement. The [prototype](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/evidence16.py) stores the signed reasons separately and binds an operator decision to the full view. A changed view invalidates a stale approval. It cannot undo an external action already performed.

Compare this with [service discovery](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/partial_trial.py). A single valid provider may meet a request even if another provider never answers. The necessary information is different. A compatible provider demonstrates that an option exists. One clear witness cannot demonstrate the absence of objections across all required witnesses.

## Evidence and limits

The [simulation](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/conflict16.py), [432 cases](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/conflict16.csv), [30 ordering controls](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/phase16.csv) and [tests](https://github.com/millosh/mad/blob/fea13993e31a7d83398defbfc58df5ad727bb035/experiments/test_mad16.py) are pinned to the implementation. These are deterministic counts, not estimates of real human error rates. The model assumes the reviewer follows a rule perfectly, one side always reports clear first, and the cost of reading multiple reports is fixed. A useful next comparison would allow evidence to change after submission and charge extra review time for conflicting reports.
