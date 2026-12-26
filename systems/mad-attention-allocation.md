# Which decisions should receive scarce attention first?

MAD systems note · 26 December 2026

The [revision study](mad-revision-cost.md) asked whether retaining part of a review could save work. Here we keep that credit rule fixed and change the queue. In the same 270 settings, a policy that preferred visible conflicts spent 1,471 fewer effort units but recorded 35 more objections after action.

## Two controls

The first control changes allocation. FIFO follows the queue. The [adaptive rule](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/experiments/adaptive18.py) estimates which cases still fit before expiry. It gives priority to known objections, then earlier deadlines and shorter work. It can spend effort on a new case if the preceding one no longer fits. It has no access to future reports.

The second control changes the earliest time of action. Let s be the opening tick, r the tick when review finishes and w the minimum age. An approval takes effect at max(r + 2, s + w) unless superseded or expired. A new objection arriving at the effect tick is processed first. Holds are immediate. We compare w = 0 and w = 8.

Suppose every relevant update arrives by s + 8. With w = 8, none can arrive after an effect. This follows from the timing rule alone. Zero late objections in that experiment test the implementation of the rule. They cannot establish a bound on real-world reporting delay.

## What the replay showed

The [paired data](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/experiments/adaptive18.csv) reproduce all 270 FIFO reference traces. The [window comparison](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/experiments/window18.csv) contains 1,440 rows, including a separate challenge with updates ten ticks after opening. The table pools 29,970 incident instances per row from the matched settings with delays of one, four or eight ticks.

| Allocation | Minimum age | Attention spent | Holds | Expiries | Actions | Late objections |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FIFO | 0 | 17,588 | 890 | 24,493 | 4,587 | 320 |
| Adaptive | 0 | 16,117 | 2,353 | 24,502 | 3,115 | 355 |
| FIFO | 8 | 18,488 | 1,020 | 24,895 | 4,055 | 0 |
| Adaptive | 8 | 17,106 | 2,583 | 24,878 | 2,509 | 0 |

With no minimum age, the adaptive rule settled many more cases as explicit holds. It also produced fewer actions, and a larger absolute number of those actions were followed by objections. The proportion changed from 320/4,587 (7.0%) to 355/3,115 (11.4%). Neither fraction is an estimate of human error. The policy changes which cases reach action.

At a ten-tick reporting delay both windows gave the same late-objection counts of 316 under FIFO and 324 under adaptive scheduling across 90 settings each. An eight-tick wait expires before this evidence arrives.

## One counterexample to a single score

For ten groups, two effort units per tick, delay four, disagreement penalty one and offset zero, adaptive allocation lowers expiry from 17 to 12 and effort from 51 to 42. Late objections rise from one to two. If expiry costs one unit and a late objection costs L, ignoring all other differences, the change in loss is L − 5. The preferred policy changes at L = 5. This threshold belongs to one illustrative comparison. The simulation supplies no defensible universal value of L.

The model uses deterministic synthetic workloads, equal group sizes within a setting, one reviewer and a strict deadline. Large groups dominate pooled counts. An operational trial would need separate consequences for delay, explicit refusal and acting too soon, as well as measurements of actual review effort and fairness. See the [experiment record](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/docs/results.md) for the complete scope.
