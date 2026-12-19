# How much does a surviving service cost?

A working note on the MAD 0.14 experiments · 19 December 2026

Two offers can be cheap because both rely on the same infrastructure. A buyer can detect some of this exposure without assigning probabilities to outages. The crucial input is a list of failures the service must survive. The [earlier placement study](mad-correlated-placement.md) found that a change of placement could help some outages and hurt others. Here we make the choice before accepting a lease.

## Specify the promise first

Let Dᵢ be the dependencies needed to use seller i, including the communication path. Let F be a family of sets of failed dependencies. A seller survives f if Dᵢ and f are disjoint. Assume a single surviving seller suffices, jobs are safe to repeat and the buyer remains available. We seek exactly two distinct sellers for the same lease duration T.

Write Hᵢ for the subset of F that disables i. A pair i,j qualifies precisely when Hᵢ ∩ Hⱼ is empty. Indeed, any member of the intersection is a counterexample to the service promise. Conversely, if the promise fails, there is a declared failure that disables both, hence an element of the intersection.

For single dependency losses this is equivalent to the sellers sharing no protected dependency. Combined failures change that conclusion. Sellers on independent power feeds can still both fail when the declared scenario cuts both feeds. Conversely, a shared gateway is irrelevant to a promise that covers only power. A buyer should report that omission.

## A price and a refusal

Construct a graph on sellers. Connect two when their failure sets do not intersect. Price the edge at T times the sum of their unit prices. The cheapest edge gives the minimum budget. An empty graph means that even unlimited funds cannot satisfy the promise with these offers. This distinguishes missing infrastructure from a shortage of credits.

| Seller | Price per tick | Required site | Required route |
| --- | ---: | --- | --- |
| C | 2 | west | B |
| D | 3 | west | B |
| E | 5 | east | B |

With T = 2, unrestricted purchase costs 10 for C and D. Requiring survival of either single site outage deletes that edge. The remaining edges cost 14 and 16. The premium is four credits, or 40%. With a budget of 13, one additional credit solves the problem. If loss of B is included, all edges disappear. The same happens if simultaneous loss of both sites is required.

In general, let the two west prices be a ≤ b and the east price be c ≥ b. The site guarantee costs T(a+c), a premium of T(c−b). Holding a and b fixed and increasing c shows there is no universal upper bound on the price ratio in this abstract market. The implementation itself caps integers. The unbounded statement concerns the model.

## What was tested

The [selection test](https://github.com/millosh/mad/blob/ba4360b470bbb17d64b17b6efe3627cbafe8ebc3/experiments/test_mad14.py) compares enumeration against the separate formula T(min(a,b)+c) for all triples of prices from 1 through 5 and budgets from 1 through 20. The formula for the constrained minimum also holds when east is cheapest. Across those 2,500 cases the test checks both affordability and the winning identities with a deterministic tie rule.

In the [guest trial](https://github.com/millosh/mad/blob/ba4360b470bbb17d64b17b6efe3627cbafe8ebc3/experiments/routed.py), a buyer discovered three signed offers through a relay and leased C and E. Both produced verified results. The [host harness](https://github.com/millosh/mad/blob/ba4360b470bbb17d64b17b6efe3627cbafe8ebc3/experiments/domain_trial.py) then stopped C and D. After C failed to respond, E served the next request. The gateway exclusion was checked by the selection rule. The experiment did not disconnect the gateway or estimate a failure probability.

This is a small instance of constrained placement. Its value here is the connection between an explicit failure promise, a funding threshold, and a repeatable service test. A signed offer authenticates the advertised terms. The buyer still needs independent evidence about shared dependencies. All guest machines in this experiment shared a physical host. Their site labels describe the injected failures.

## Next falsification test

Give E a second route while keeping the first route available. Disable B after purchase. Test both an existing lease and a new buyer with no cached endpoints. A signed lease may remain usable even when discovery fails. Record those outcomes separately, along with recovery latency, extra resource cost and human interventions. The dependency set for obtaining service can differ from the one for continuing it.

[Experiment record and reproduction steps](https://github.com/millosh/mad/blob/ba4360b470bbb17d64b17b6efe3627cbafe8ebc3/docs/results.md) · [Decision contract](https://github.com/millosh/mad/blob/ba4360b470bbb17d64b17b6efe3627cbafe8ebc3/docs/recovery-contract.md)
