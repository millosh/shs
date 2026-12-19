# When a fair scheduler restarts, who gets the first packet?

Systems science working note · 19 December 2026 · MAD 0.8

A parent group can receive its exact promised share while a continuously waiting child receives nothing forever. We observed this in a deterministic scheduler restarted every three admissions. The effect occurs even if all pending demand is reconstructed correctly and the rate meters survive.

This note extends [the earlier bound on normalized service](mad-reconstruction.md). It separates the proof for a periodic workload from the empirical tests of a persistent implementation. These are reproducible counterexamples and engineering results. No claim of priority is made.

## A six-decision cycle

Let group A have weight one and group B weight two. A contains x and y at equal weight. B contains z alone. Every client has one equal-sized packet ready, immediately replenished after admission. All are eligible. At both levels select minimum served bytes divided by weight. Break ties by name, with A before B and x before y. Take one packet as the unit.

| Decision | Parent scores before selection (A, B) | Child selected |
| --- | --- | --- |
| 1 | 0, 0 | x |
| 2 | 1, 0 | z |
| 3 | 1, 1/2 | z |
| 4 | 1, 1 | y |
| 5 | 2, 1 | z |
| 6 | 2, 3/2 | z |

After six decisions parent scores are equal again. Within A the two child scores are equal too. Adding a common constant to siblings changes no comparison. With continuous replenishment and unchanged eligibility the infinite trace therefore repeats **xzzyzz**. Its target fractions are (1/6, 1/6, 2/3).

## Periodic reset theorem for this workload

Suppose each restart clears relative service positions and restores the same pending demand and tie order. Let k be the positive number of admissions between restarts. Each complete interval repeats the first k decisions of the uninterrupted trace. If that prefix has count vector c(k), long-run shares equal c(k)/k. The final incomplete interval contributes fewer than k decisions and its relative contribution vanishes.

Exact long-run shares for all three clients hold **if and only if six divides k**. Necessity follows because x must receive k/6 whole packets per repeated interval. Sufficiency follows from the six-decision cycle. At the parent level the corresponding condition is divisibility by three. For k = 3 the trace repeats xzz. Parent shares are exact, yet y is never selected. Ordinary rate ceilings cannot repair this choice when all requests are eligible.

There is also a quantitative distinction. After n complete intervals a client's discrepancy from its target fraction p is n times (cᵢ(k) − kp). A one-packet rounding discrepancy can grow linearly when the same prefix repeats. Changing the deterministic tie order can change the victim. Randomized tie breaking requires a separate probabilistic argument.

## Exact replication traces

The [generator](https://github.com/millosh/mad/blob/d5a7c7059d02ee150a71d56a55fd172de7552c7e/experiments/restart_matrix.py) makes 120 admissions with 32-byte packets, fixed clock and nonbinding budgets. The meters-only condition restores one item per leaf and retains the debit records. The full condition additionally restores queues, normalized positions, floors and operation receipts. No wall-clock performance inference follows.

Each row below encodes the complete meters-only trace. Repeat the block the indicated number of times, then append the tail. Every full-state trace and the uninterrupted control are xzzyzz repeated 20 times. The counts and number of differing positions are available in the [22-row dataset](https://github.com/millosh/mad/blob/d5a7c7059d02ee150a71d56a55fd172de7552c7e/experiments/restart_matrix.csv).

| k | Block | Repetitions | Tail | Counts (x, y, z) |
| --- | --- | ---: | --- | --- |
| 1 | x | 120 | empty | 120, 0, 0 |
| 2 | xz | 60 | empty | 60, 0, 60 |
| 3 | xzz | 40 | empty | 40, 0, 80 |
| 4 | xzzy | 30 | empty | 30, 30, 60 |
| 5 | xzzyz | 24 | empty | 24, 24, 72 |
| 6 | xzzyzz | 20 | empty | 20, 20, 80 |
| 7 | xzzyzzx | 17 | x | 35, 17, 68 |
| 10 | xzzyzzxzzy | 12 | empty | 24, 24, 72 |
| 12 | xzzyzzxzzyzz | 10 | empty | 20, 20, 80 |
| 30 | xzzyzzxzzyzzxzzyzzxzzyzzxzzyzz | 4 | empty | 20, 20, 80 |

For k = 7 the extra x is the first decision after the seventeenth complete interval. The finite observation differs slightly from the limiting shares (2/7, 1/7, 4/7).

## What a restart must preserve

For a deterministic scheduler let state include everything that affects its next transition. If reloading restores an equivalent state and both executions receive the same input including clock readings and operation IDs, they return the same next decision and reach equivalent successor states. Induction gives trace equality. A representation may compress this state if it preserves those comparisons and transitions. Absolute service counters need not be unique.

The [prototype](https://github.com/millosh/mad/blob/d5a7c7059d02ee150a71d56a55fd172de7552c7e/experiments/durable.py) stores a full snapshot. The [mixed-size test](https://github.com/millosh/mad/blob/d5a7c7059d02ee150a71d56a55fd172de7552c7e/experiments/test_durable.py) checks 200 polls, comparing the returned item, queue contents, rational scores, floors and token balances after each reopen. It also replays the same poll ID. Separate process exits exercise rollback before commit and replay after commit. These tests provide evidence for a particular implementation on one boot. They do not prove correctness under arbitrary storage faults.

## Admission and the result of work

In [four two-host trials](https://github.com/millosh/mad/blob/d5a7c7059d02ee150a71d56a55fd172de7552c7e/docs/results.md) a surviving peer recovered a dispatched job from the scheduler receipt. It committed a new owner generation at the only permitted result store before launching a replacement. The old worker exited or replied late. In each trial the original worker committed seven results and its replacement committed 53. The two late results were rejected.

A scheduler receipt can prevent charging a second time. Rejecting an obsolete result additionally requires the resource to enforce the generation. The worker performed a repeatable computation. An irreversible external operation beyond this store would reintroduce the ambiguous-effect problem in the earlier note.

## Replicate and challenge

From the experiments directory of the linked MAD revision run python3 restart_matrix.py and python3 -m unittest test_durable -v on Linux with Python 3.12. Compare the decision order as well as the aggregate counts. Test the three-admission interval alongside six. A study restricted to multiples of six would miss every reset defect in this fixture.

Next vary the restart interval independently of the workload, change packet sizes and introduce individual eligibility limits. Record longest eligible waiting time per leaf as well as parent shares. The divisibility result depends on the stated deterministic workload. Those extensions test how far the phenomenon generalizes.
