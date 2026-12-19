# How much overlap survives a change of voters?

Systems science working note · MAD 0.10 · 19 December 2026

A three-member group can keep two members and still admit an old majority and a new majority with no member in common. This note counts such pairs, gives a small example and explains what the accompanying experiment does to transfer authority. The counting argument is elementary. It makes no priority claim or claim to a new consensus algorithm.

## The smallest example tested

Start with A, B and C. Replace C with D. Each configuration needs two votes. The old majority AC and the new majority BD are disjoint. The same holds for BC and AD.

| Old majority / new majority | AB | AD | BD |
| --- | --- | --- | --- |
| AB | A, B | A | B |
| AC | A | A | none |
| BC | B | none | B |

Each entry lists the shared voters. Each group considered separately has pairwise majority intersection. The two groups together have two exceptions among nine ordered choices. An old majority could approve one value while a new majority approves another without any individual voter observing both decisions. This is a counterexample to relying solely on overlap of the membership lists.

The example counts logical voting identities. Reusing the machine that once hosted C for a new voter D does not cause D to remember C's promises. Conversely, two identities with durable shared coordination may act under an additional constraint that this model deliberately omits.

## General count

Let each configuration contain n = 2f + 1 voters, let q = f + 1 be a minimal majority, and let r old identities be replaced by r fresh identities. There are n − r retained voters. We count ordered pairs of minimal majorities, one from each configuration.

Write C(a,b) for the binomial coefficient, with value zero when b exceeds a. Partition old majorities by the number k of retired members they contain.

1. Choose k retired members in C(r,k) ways.
2. Choose the other q − k members from the retained set in C(n − r,q − k) ways.
3. The new majority must avoid all q − k retained members already chosen. It has C(n − q + k,q) possibilities.

Multiplying within each case and summing gives

    D(n,r) = sum over k = 0,...,min(q,r) of
             C(r,k) C(n-r,q-k) C(n-q+k,q).

The total number of ordered pairs is C(n,q) squared. When r is zero, D is zero. When all members change, every pair is disjoint.

For one replacement, the k = 0 term vanishes. The k = 1 term gives D(2f+1,1) = C(2f,f). Equivalently, both majorities must use their unique nonshared voter and partition the remaining 2f voters into complementary sets of size f. This immediately constructs a disjoint pair for every f.

| Voters per configuration | Majority size | Disjoint pairs after replacing one | All pairs |
| ---: | ---: | ---: | ---: |
| 3 | 2 | 2 | 9 |
| 5 | 3 | 6 | 100 |
| 7 | 4 | 20 | 1,225 |
| 9 | 5 | 70 | 15,876 |
| 11 | 6 | 252 | 213,444 |

The fraction shrinks even as the absolute count grows. Neither quantity estimates a real failure rate. A protocol may systematically prohibit all such pairs, or network conditions may preferentially expose one. A universal safety claim about intersection fails as soon as one pair exists.

## A threshold alternative

For fixed old and new threshold sizes a and b, every pair intersects exactly when a + b > n + r. Necessity follows by first taking as many retired voters as possible into the old set. That leaves n − max(0,a − r) eligible new voters disjoint from it. Sufficiency follows because the union of the membership lists has size n + r.

With three voters and one replacement the threshold sum must exceed four. Requiring all three old voters and any two new ones enforces direct intersection but prevents a handoff after an old voter has already disappeared. Requiring two old votes and all three new installations moves that availability burden to the new membership. Installation and voting are distinct events. This observation alone provides no proof that the installed state is correct or that the old group has stopped accepting work.

## Transfer in the MAD experiment

The [three-host fixture](https://github.com/millosh/mad/blob/ecf0b7c50445c37030e4036ba0782a6267648bdd/experiments/mesh_trial.py) uses a bounded handoff at an already replicated checkpoint.

- Both survivors may propose a plan. A terminal decision made by the old majority selects a recovery leader and a fresh identity.
- The survivors refuse further old work at the closed checkpoint. The elected peer checks both surviving copies and transfers the same state to all three sites.
- Each new voting process loads its copy before participating. The first result in the new group requires the fresh voter and the elected peer. A third copy is then verified.

In [six runs](https://github.com/millosh/mad/blob/ecf0b7c50445c37030e4036ba0782a6267648bdd/experiments/mesh_results.csv), each site lost its voter twice. The same failed site A was succeeded first by C and later by B as recovery leader. Each run produced the same final 10, 10 and 40 packet allocation and three matching result snapshots. A won no live election in this sample. Different observed leaders demonstrate that the mapping from failure site to recovery leader was not fixed. The sample gives no assurance that all leaders are equally likely.

The host launchers and private links remained available. The trial started with all three copies, kept the workload paused during transfer and tested one failure per cohort. It did not test a second failure while installing state. The [contract](https://github.com/millosh/mad/blob/ecf0b7c50445c37030e4036ba0782a6267648bdd/docs/recovery-contract.md) describes which checks rely on cooperative sites. The [previous reboot study](mad-reboot-credit.md) concerns usable resource credit after recovery. Restoring the right balance and establishing who may spend it are separate requirements.

## Reproduction and falsification

Run python3 transition_matrix.py in the pinned MAD experiments directory. The [40 rows](https://github.com/millosh/mad/blob/ecf0b7c50445c37030e4036ba0782a6267648bdd/experiments/transition_matrix.csv) cover every replacement count for odd configurations from three through eleven members. Direct subset enumeration independently checks the expression for sizes three through nine. The eleven-voter rows use the formula. Run python3 -m unittest test_mesh -v for ordering, identity and overlap tests.

A useful next experiment would stop the elected installer immediately after the first new copy becomes durable. Record which old voters are still able to authorize work, whether an incomplete new membership can vote and whether another survivor can finish the exact plan. Distinguish indefinite waiting from contradictory decisions. Both matter, but only the second refutes agreement.
