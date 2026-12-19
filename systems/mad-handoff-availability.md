# Can a fully copied handoff still be unavailable?

Systems science working note · MAD 0.11 · 19 December 2026

Yes, under a recovery rule that requires the survivors to recover the original decision from the old membership. Conversely, zero copies installed in the destination can suffice if enough old voters still retain the chosen value and enough destination voters can receive it.

The surprising part is the distinction between two kinds of copies. An **acceptance** records a vote for a value in the old decision journal. A **stage** is an inactive copy of the resulting checkpoint in the destination journal. We study what happens when the coordinator disappears between those events. The earlier [majority overlap note](mad-voter-overlap.md) examined which old and new majorities can be disjoint. This experiment asks a different question about the availability of a particular recovery procedure.

## Model

Let O and N denote the old and new voter sets. For a membership M, h maps each identity to a host. Let R be the set of reachable identities and S a subset of N that staged the checkpoint before the failure. Each participant has stable state. Identity reachability can vary independently within a host. A host outage removes all identities on it.

Define Q(M,R) to require both inequalities below.

    2 |M ∩ R| > |M|
    2 |h(M ∩ R)| > |h(M)|

The first condition gives pairwise voter intersection within a fixed configuration. The second is an additional policy requiring host diversity. It can reduce availability. It does not establish independence of hosts that share a power supply, network or administrator.

Assume one successor value was already chosen by an old quorum. The accepting voters retain their records. No later decision conflicts with that choice. The coordinator dies before activation. There is no transferable proof allowing the new membership to skip recovery from the old voters. Every reachable destination can stage the recovered value, and the reachable set stays fixed for the attempt. Communication within R succeeds and no competing proposals interrupt the recovery ballot.

## Conditional result

For this protocol, the handoff can finish exactly when

    Q(O,R) and Q(N,R).

**Necessity.** The recovery ballot checks an old quorum before returning the accepted value. Activation requires a new quorum of matching stage acknowledgements. Neither step permits locally stored bytes to substitute for missing votes.

**Sufficiency.** An old recovery quorum intersects the quorum that chose the checkpoint. In the enumerated histories the only nonempty accepted value is the chosen one. At least one responder therefore carries it. The recovery ballot can choose that value again. A destination already holding it returns the same acknowledgement on repetition. Every other reachable destination can store it. The new quorum then confirms activation.

The predicate contains no S. This independence concerns completion under the assumptions. It says nothing about the bandwidth, latency or energy needed to finish. It would change under a design with a portable decision certificate, lost vote records, corrupted stages or insufficient storage.

## A small counterexample

Let O = ABC and N = BCD with one identity per host. If only C and D remain reachable, a completely staged destination has a new majority but only one old vote. Recovery holds. If B and C are reachable, the same procedure can finish even with no staged copies. The two cases have the same number of reachable voters. The difference is which voters they are.

## Enumeration

The [deterministic experiment](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/experiments/handoff_matrix.py) starts with the four possible old acceptance sets of size at least two. For each destination it enumerates all destination stage subsets and all reachable subsets of the union. Hence there are 4 × 2^|N| × 2^|O ∪ N| cases per placement. Votes, staging, activation and replay run through the [SQLite journal implementation](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/experiments/epochs.py).

| Destination | Placement | Distinct reachable sets allowing completion | Resumed cases | Held cases |
| --- | --- | ---: | ---: | ---: |
| BC | B, C | 2 of 8 | 32 | 96 |
| BCD | B, C, D | 6 of 16 | 192 | 320 |
| BCD | B, C, B | 5 of 16 | 160 | 352 |
| ABCD | A, B, C, D | 5 of 16 | 320 | 704 |

The [2,176 cases](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/experiments/handoff_matrix.csv) contain 704 completions and 1,472 holds. The matrix checks the implementation against its configured quorum predicate. It is a regression test, not independent evidence that the predicate is the only sound design.

There is a useful exact comparison in the middle two rows. Moving D to B's host excludes exactly one reachable set that worked before, ABD. A and B satisfy the old rule. B and D are a majority of the new identities but occupy only one of its two hosts. One reachable set times four old acceptance sets times eight possible staged subsets accounts for all 32 additional holds. This is a count of configurations, not a probability estimate.

## Live tests and scope

In [three network runs](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/experiments/epoch_results.csv) an isolated peer retained an earlier unchosen value. The other two chose a later checkpoint. After healing, a ballot involving the rejoining peer recovered the selected history. The next coordinator then exited after zero, one or two stages of a contraction to two members. The survivors elected a coordinator, resumed the handoff and temporarily added an extra process on one of the two remaining hosts. A same-host pair was unable to decide. A cross-host pair including the new voter succeeded.

These trials removed the coordinator process and its working data. They left the physical hosts running and used an application-level partition. Their [limits and reproduction steps](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/docs/results.md) matter when comparing them with whole-host failures.

## Extension to effects

A similar distinction appears in the interrupted driver trial. A complete copy of a command cannot by itself establish whether its effect happened. In three Genode boots the first interruption left an incomplete frame. The second occurred after a host-side receiver committed the complete frame but withheld its receipt. A repeated command applied in the first case and returned a duplicate disposition in the second. The [receiver](https://github.com/millosh/mad/blob/ad9996087ac19f42962c242683d7f7e173c07055/experiments/interrupted.py) binds the operation identifier, payload and local counter update atomically. A device with irreversible effects outside that transaction needs separate evidence.

The next discriminating experiment would supply destination voters with independently verifiable evidence of the old decision. Hold the old reachable set below quorum and vary which destination replicas retain that evidence. Compare both completed handoffs and any conflicting authorizations against this baseline.
