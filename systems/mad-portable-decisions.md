# When a signed handoff can outlive its voters

Systems science working note · MAD 0.12 · 19 December 2026

The [previous study](mad-handoff-availability.md) required a recovery coordinator to contact a majority of the old membership. We changed one assumption. Before the failure, the original voters may produce a portable record of their decision, including the exact application checkpoint. A surviving successor can present that evidence to a new group.

This separates three questions. Was a decision made? Can its content and supporting evidence still be obtained? Can the intended recipients authorize activation today?

## Two recovery rules

Let O and N be old and successor voting identities, respectively. A site may host one identity in each generation. For this model each generation has three identities on three distinct sites. Let X and Y denote the reachable identities in O and N. Let K be the successor identities that received a complete package before the failure. A package contains one previously chosen value and enough distinct old signatures to verify it against a pinned starting record.

Assume a connected surviving group, correct independent verification, reliable transfer from one surviving holder, persistent sign-once records, a stable reachable set during recovery and no unresolved conflict over the starting record. Every reachable successor can store the full package and acknowledge the same decision. Let Q mean strict majority.

- The **live-old rule** requires Q(X) and Q(Y).
- The **certificate rule** requires Q(Y) and a nonempty intersection of Y and K.

The first rule can recover the old value through a ballot. Its quorum intersects the majority that accepted the value. Under the second rule one surviving holder can supply the checkpoint and signatures to every reachable successor. Each verifier checks the old majority locally. A new majority must still confirm installation. Without a reachable holder the second procedure has no source for the complete record. Without the new majority it cannot activate.

This is a conditional statement about two procedures. The certificate rule cannot create an old decision retroactively. A signature without access to the corresponding checkpoint does not suffice.

## Placement theorem

For n successors with threshold q, every reachable set of at least q members contains a package holder if and only if

    |K| ≥ n − q + 1.

If at least q nonholders exist, choose q of them. They can form a quorum without any package. Conversely, if fewer than q nonholders exist, every quorum must contain a holder. This is a placement condition, independent of the number of old signatures inside the package.

For n = 3 and q = 2, one copy reaches some majorities. Two copies reach every majority. Conditioning on the four possible reachable majorities gives the exact counts below.

| Copies placed | Reachable majorities with evidence | Reachable majorities without evidence |
| ---: | ---: | ---: |
| 0 | 0 | 4 |
| 1 | 3 | 1 |
| 2 | 4 | 0 |
| 3 | 4 | 0 |

For a general family of admissible quorums the holder set must intersect each member of that family. The numerical threshold above assumes all q-element sets qualify. Additional host-diversity constraints can change the minimum placement.

## Why neither rule dominates

The [enumeration](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/failure12.py) distinguishes identities even when they occupy the same site. Four old signer sets can authorize a decision. Each has eight package placements, eight old reachable sets and eight new reachable sets. That produces 2,048 cases. The old signer sets repeat the same availability calculation because every package is assumed complete.

For a given old signer set there are three two-member new majorities, each intersected by six of the eight placements. The full three-member set is intersected by seven placements. This gives 3 × 6 + 7 = 25 eligible combinations of placement and reachable new majority. Seven of the 32 combinations fail for lack of reachable evidence.

There are four old reachable sets with a majority and four without one. Multiplying by four old signer sets gives the following [counted outcomes](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/failure12.csv).

| | Certificate available and activatable | Certificate rule cannot finish |
| --- | ---: | ---: |
| Live-old rule can finish | 400 | 112 |
| Live-old rule cannot finish | 400 | 1,136 |

The 400 extra completions are counterbalanced by 112 cases in which a surviving old quorum could reconstruct a decision that no reachable successor carries. A system supporting both retrieval paths would have a union of 912 eligible cases, provided both paths refer to the same immutable decision. This is a model implication. The experiment does not implement automatic fallback or test simultaneous recovery through both paths.

These counts are exhaustive for the model. They are not workload frequencies, uptime estimates or probabilities of real failures.

## A correlated failure control

If every old voter shares its site with its successor and the failure removes entire sites, X and Y have identical site labels. Losing the old majority then necessarily removes the new majority. The number of certificate-only successes is zero in that subset. Placing more evidence on those same sites cannot change this conclusion.

This is the main deployment distinction. Portable authority helps when a process generation disappears while its successor generation survives. Independent placement of the successors remains necessary to tolerate common physical failures.

## Evidence from the implementation

In the [three-site experiment](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/docs/results.md), each participant started from pinned old site keys and one introduction address. New voters proved possession of their invited keys. All three old processes signed one plan. One complete copy was placed with successor B. All old voters and successor A exited at a scheduled deadline. B and C verified that those endpoints no longer answered before recovering. C fetched the package from B. Both verified the old seals and a new majority of installation receipts. Their independent replays produced identical application histories.

The [tests](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/test_certified.py) separately activate all nine combinations of minimal old signer and successor pairs. They also exercise modified data, wrong keys, missing votes and a conflicting second plan after reopening the journal. The [implementation](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/certified.py) assumes honest signing processes and intact local journals. Sharing an operating-system account does not isolate a key against another compromised participant. The live experiment involved process loss, not a physical majority outage.

## A second resource question

The [burst simulation](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/scaling.csv) completed 77,500 items under either policy. Fixed capacity consumed 120,000 worker-ticks and 1,000 starts. Elastic capacity consumed 40,750 worker-ticks and 2,000 starts. If one occupied tick costs one unit and one start costs s units, the elastic policy has lower modeled cost exactly when

    40,750 + 2,000 s < 120,000 + 1,000 s
    s < 79.25.

This break-even point belongs to this trace and linear cost model. It ignores startup delay, teardown cost and memory contention. Measuring those costs is necessary before selecting a policy for a real provider.

## Replication

From the pinned MAD experiments directory run python3 failure12.py, python3 scale12.py and python3 -m unittest test_certified -v. The certificate tests use OpenSSL 3. The [local runner](https://github.com/millosh/mad/blob/9821a0596faf70c52de2c3804a7328d573f9ffb9/experiments/local12.py) reproduces the process experiment on loopback. A useful next comparison would place the second evidence copy on a site that shares a failure domain with the first, then move it to an independent site while keeping the voter set fixed.
