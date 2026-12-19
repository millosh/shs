# What can a surviving population reconstruct?

**Systems science working note · 19 December 2026 · MAD M0 and M1**

A service may remain available after every single-host failure yet be impossible to restart after any of them. The number of surviving replicas alone cannot distinguish these situations. This note separates reachability, authority, observability and resource allocation so they can be tested independently.

The source is a [fixed revision of the MAD experiments](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/docs/results.md). These are model results and observations from a development laboratory. The arguments below are elementary and make no priority claim. Independent replication and comparison with prior work remain open.

## 1. A counterexample to inferring restartability from redundancy

Let H be a finite set of hosts and F a family of failure sets. For each failure f, record two binary outcomes.

- L(f) equals one if a worker already running on a surviving host remains usable.
- C(f) equals one if the declared startup rules can produce a worker after all processes on surviving hosts have stopped.

Assume that an already running worker in this example can continue independently. Define the gap as the proportion of cases with L = 1 and C = 0. This is an empirical fraction over a declared family. It is a probability only under uniform sampling of those cases. Preserve the reverse discordance separately. If no worker survives but a seed does, C can exceed L.

For a finite capability universe U and rules (A, x), let S be the surviving inputs and iterate

    S₀ = S
    Sₜ₊₁ = Sₜ ∪ {x | there exists a rule (A, x) with A ⊆ Sₜ}.

Every strict step adds a capability. There are at most |U| − |S| strict steps. Every closed superset of S contains each iterate by induction, so the terminal set is the least closed superset. This argument requires persistent inputs and outputs. Consumed fuel, expiring authority and mutually exclusive operations require an additional feasibility test.

Take three hosts A, B, C with one worker each. A seed produces networking. Networking produces a catalogue. The catalogue can produce networking or a worker. Enumerate the loss of each single host.

| Seed locations | Live cases | Cold cases | Live but cold start fails |
| --- | --- | --- | --- |
| None | 3/3 | 0/3 | 3/3 |
| A | 3/3 | 2/3 | 1/3 |
| A, B | 3/3 | 3/3 | 0/3 |

If only A and B can hold seeds, the pair is inclusion-minimal for surviving every single loss. Removing either leaves a failure that destroys the remaining seed. If both require one online credential issuer, adding loss of that issuer as a failure can invalidate this result.

**Replication.** Run the Python block in the [design](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/docs/concept.org). Extend the failure family with a shared dependency. Report the four counts for (L,C), the minimal seed sets and the first missing prerequisite. Keep the target service and its state requirements fixed.

## 2. Ownership and knowledge of an effect are independent

A writer durably records intent, issues a non-idempotent effect and durably records completion. Compare two histories ending in a crash immediately before and immediately after the effect. Suppose both histories present the replacement with identical observations. A policy based only on those observations makes the same decision in both. Repeating duplicates the second effect. Suppressing loses the first. Randomization cannot guarantee correctness in both histories. Waiting preserves uncertainty and sacrifices immediate completion.

The [process matrix](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/process_matrix.csv) gives an observable witness. With a 256-byte payload the receiver saw zero bytes in the first history and 256 in the second. Both retries returned unknown and both subsequent writes required reconciliation. The same distinction appears for 1 and 64 bytes. The observer measuring the receiver has evidence unavailable to the owner.

**Test the boundary.** Give the receiver a durable operation identifier and a query interface. Interrupt it before and after recording the effect. Identify precisely where a gap remains if the record and the effect are still separate. A successful takeover by a new writer cannot by itself settle an earlier outcome.

## 3. A local bound for hierarchical scheduling

At a sibling set let each positive weight be wᵢ, admitted payload bytes bᵢ and normalized service vᵢ = bᵢ / wᵢ. Start all v at zero. Assume continuous backlog, every sibling eligible at every admission, no restart or floor adjustment that changes v, and packet sizes at most Pᵢ. Always select a minimum v. Then

    max(v) − min(v) ≤ maxᵢ(Pᵢ / wᵢ).

To see this, let m be the old minimum and D the right side. By induction all values lie in [m, m+D]. The selected minimum increases by at most D, all others stay fixed and the new minimum cannot decrease. The bound follows. Waiting on a common parent without changing the selected packet does not change the argument. Skipping a throttled sibling does.

Apply the argument at each level separately. At the root, groups A and B have weights 1 and 2. A contains equal siblings x and y. B contains z. For a common packet ceiling P the two comparisons give

    |x − y| ≤ P
    |z − 2(x+y)| ≤ 2P

where x, y and z denote admitted bytes. These inequalities imply limiting shares 1/6, 1/6 and 2/3 as total service grows without bound under the assumptions. They provide no wall-clock latency guarantee.

The [implementation](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/fair.py) also handles idle queues and local caps. Computing the service floor after a temporary dequeue once penalized immediate replenishment. The corrected [regression](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/fair_matrix.py) measures three packet mixes at four root rates for 10,000 ticks apiece. All [12 cases](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/fair_matrix.csv) met both inequalities and the root burst-plus-refill bound. At 128 bytes/s with 32-byte packets the counts were 256, 224 and 896 bytes. The first discrepancy is 32 and the second 64. Both bounds are attained. A separate live run sent 10, 10 and 40 equal datagrams.

**Replication.** In the experiments directory run python3 -m unittest -v and python3 fair_matrix.py with assertions enabled. Compare the generated CSV to the pinned dataset. Then introduce idle intervals, restrictive child caps or a restart that clears virtual service. Measure discrepancies over eligible periods and elapsed time separately. An indefinitely throttled child immediately defeats an unconditional bound against all siblings.

## 4. Two experimental controls for further work

**Recovery.** The [trial](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/peer_trial.py) held a local owner suspended for 700 ms, then killed it. Two peers could compete for one recovery credit. No takeover occurred while suspended. One successor answered after 354 ms in a single observation. A second loss exhausted the credit. Vary the crash point between the durable debit and launch. Record concurrent owners, completed restorations, spent credits and unresolved attempts. Shared local locking supplies exclusion here. No inference about partitions between hosts follows.

**Human effort.** The [synthetic interface](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/experiments/attention.py) groups reports by person, incident and scope. Compare individual prompts, grouping on incident alone and grouping on all three fields. In synthetic traces vary the number of scopes per incident. Count unnecessary interruptions, wrongly merged decisions, expired requests and completed work. Fewer prompts alone cannot establish a reduction in cognitive effort. This is a simulation proposal without human-subject observations.

## Interpretation

A resource can have a reachable startup path while no peer is entitled to use it. A peer can own a resource while remaining unable to determine its last effect. A service can receive its intended long-run share while missing a deadline. Reporting these dimensions separately makes failures visible that would disappear in a single availability score.

For the engineering context see [What is MAD?](https://github.com/millosh/mad/blob/4c1db077457da85bd9fb21eddb4e67d55233479c/docs/what-is-mad.md). The networking and guest driver experiments provide possible future test environments. They supply no additional proof of the model assumptions.
