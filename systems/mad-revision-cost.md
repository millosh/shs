# When saved attention changes a decision

MAD systems note · 25 December 2026

A reviewer reads two accounts of a service interruption. One account changes before the restart takes effect. What can the reviewer safely keep? The first account might still be useful. The authorization belonged to a different body of evidence.

The [earlier delayed-objection experiment](mad-delayed-objections.md) assumed a review costs the same whether the reviewer reads one report or two. Here the reports can change, the set of witnesses can grow, and reading conflicting accounts costs extra effort. The question is whether a unit of reading saved during revision changes what the system actually resolves.

## Separate memory from authority

The [review prototype](https://github.com/millosh/mad/blob/2cad1d3701c2d12c5e0cf52f54972e253e97fbac/experiments/witness17.py) gives every signed authorization a particular roster and set of reports. Revising a report cancels the authorization. Changing membership requires fresh clearances while preserving outstanding objections. This prevents a roster change from silently discarding a veto. It also makes an unavailable witness consequential. If that witness has not cleared the action, the roster authority cannot simply remove them.

A separate [queue model](https://github.com/millosh/mad/blob/2cad1d3701c2d12c5e0cf52f54972e253e97fbac/experiments/cognitive17.py) compares two treatments of already-read material. Both cancel a pending effect when the evidence changes. Both start over when the roster expands. When just the second account changes, one policy rereads both accounts and the other credits one unit if the unchanged first account has already been read. This credit is a modeling assumption. A real reader might need to revisit the first account to interpret the second.

## Three different savings

For a run, let U be the total units spent. Let D be units discarded when a revision supersedes earlier reading. Let R be spending retained in each case's latest version, including work on expired cases. The simulator checks **U = D + R**. This is a bookkeeping identity. It does not assign value to an outcome.

The [810 runs](https://github.com/millosh/mad/blob/2cad1d3701c2d12c5e0cf52f54972e253e97fbac/experiments/cognitive17.csv) contain 270 matched settings for each of three policies. Five offsets rotate the timing of objections and expansions across positions in a queue. The same incident schedule and review budget apply within each comparison. The [experiment record](https://github.com/millosh/mad/blob/2cad1d3701c2d12c5e0cf52f54972e253e97fbac/docs/results.md) defines the input grid and the flat-cost reference.

| Compared with rereading, when did reuse help? | Matched settings out of 270 |
| --- | ---: |
| Fewer units discarded on revision | 136 |
| Fewer units spent in total | 48 |
| Fewer expired decisions | 3 |
| Fewer objections arriving after an effect | 0 |

In two of the three deadline improvements the reviewer spent exactly the same total effort and recorded one additional explicit hold. In the third, one extra restart took effect. Counting all three as speedups would miss the difference between declining a request and carrying it out.

## One trace worth reproducing

Use ten groups, two units per tick, an eight-tick delay, one extra unit for conflicting reports and offset three. Both policies spend 52 units across 30 incidents. Rereading discards two units and reuse discards one. The reviewer spends the recovered unit elsewhere.

| Outcome | Reread | Reuse |
| --- | ---: | ---: |
| Applied | 17 | 17 |
| Explicit holds | 2 | 3 |
| Expired | 11 | 10 |
| Objections arriving after the effect | 2 | 2 |

The late objections are a subset of applied cases. They identify a separate limitation. If the update has not yet arrived, a check against the local record cannot take it into account. The simulation treats an update at the exact effect tick as arriving first. The implementation instead serializes concurrent writers at the database.

## A testable implication

If a reviewer has a backlog, credit for earlier reading may be spent immediately on another case. A workload monitor could show unchanged utilization even when more cases receive a decision. Measure superseded work, total effort, explicit holds, expiries and late objections separately. A useful next experiment would vary how much rereading a contradiction demands and measure mistaken interpretations as well as time.

The results describe a deterministic grid with one reviewer, synthetic costs and idealized evidence updates. They do not estimate human error rates or actual reading times. The modeled expansion supplies fresh reports immediately. A silent incoming witness would add a delay that this grid omits.
