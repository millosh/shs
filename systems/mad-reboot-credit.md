# Why a recovered queue can wait forever

Systems science working note · MAD 0.9 · 19 December 2026

**Question.** Can a service recover the correct queue and the correct ordering after every restart, have enough cumulative operating time to serve a packet, and still never serve one?

Yes. If the system records balances only when a debit succeeds, repeated short uptimes can erase all progress toward the first debit. One client suffices. This separates the phenomenon from [bias in the selection of competing clients](mad-restart-fairness.md).

## Model and assumptions

One continuously waiting client needs P bytes per packet. A token bucket has capacity P, initially empty, and earns r bytes per second. The client attempts service at the end of each uptime of duration d. Between uptimes the system loses its monotonic clock origin. It preserves the last durable credit and assigns no refill to an unmeasured gap. Assume positive P, r and d, exact arithmetic, and no other binding limits.

Under policy D a successful debit writes the new balance. A failed attempt leaves the previous durable balance unchanged. Under policy C each interval additionally ends with a committed balance checkpoint, even when the request was refused. Both policies enforce the same ceiling. Both recover the same sequence of requests.

## Result for equal intervals

Let m = ceil(P / (r d)). Across n complete intervals the packet counts are

| Condition | D · Debit only | C · Checkpoint partial credit |
| --- | ---: | ---: |
| r d < P | 0 | floor(n / m) |
| r d ≥ P | n | n |

For D below the threshold, every interval begins with zero, earns less than P and fails. The durable balance remains zero by induction. The cumulative measured uptime n d can grow without bound.

For C, after j unsuccessful intervals since the last debit, the stored balance is j r d until saturation. The m-th interval reaches capacity, delivers one packet and leaves zero. The cycle starts again. When one interval suffices both policies deliver one packet each time. The capacity assumption matters. A larger bucket could retain surplus and would require a different recurrence.

## A more useful condition for irregular crashes

Within a sequence of attempts before the first success, let cᵢ be the duration of interval i whose refill is durably captured before a crash, with 0 ≤ cᵢ ≤ dᵢ. A failed attempt may lose the remaining dᵢ − cᵢ. If the checkpoint captures all refill up to that point exactly once, the first success occurs at the earliest k satisfying

    r (c₁ + … + cₖ₋₁ + dₖ) ≥ P.

This follows by summing stored increments before k, then adding the current interval's measured time. An earlier saturation at an end-of-interval attempt would already have produced a success. This condition makes the gap between uptime and recoverable progress explicit. A finite checkpoint period alone offers no unconditional liveness guarantee. Repeated crashes before every checkpoint can still make every cᵢ zero.

## Evidence and replication

The [simulation](https://github.com/millosh/mad/blob/4b9a2df733ac235680a267b4a05809bfccc08a4d/experiments/reboot_matrix.py) drains a full 32-byte bucket, sets r to 128 bytes/s and tests twenty subsequent uptimes. It uses integer nanosecond accounting. Each synthetic boot changes the stored epoch marker, rebases at tick zero, polls at the specified uptime and optionally persists the measured partial credit.

| Uptime in ms | D packets | C packets | Intervals per C packet |
| ---: | ---: | ---: | ---: |
| 50 | 0 | 4 | 5 |
| 100 | 0 | 6 | 3 |
| 125 | 0 | 10 | 2 |
| 200 | 0 | 10 | 2 |
| 249 | 0 | 10 | 2 |
| 250 | 20 | 20 | 1 |
| 300 | 20 | 20 | 1 |

All [14 traces](https://github.com/millosh/mad/blob/4b9a2df733ac235680a267b4a05809bfccc08a4d/experiments/reboot_matrix.csv) match the formula. With 100 ms uptimes the successful intervals are 3, 6, 9, 12, 15 and 18. The client has two seconds of uptime. Continuous access at 128 bytes/s could fund eight packets. Checkpointing recovers six because attempts occur only at boundaries and the one-packet bucket discards excess credit. The difference cannot be attributed entirely to downtime.

Run python3 reboot_matrix.py and python3 -m unittest test_replica -v from the pinned experiments directory with assertions enabled. Reproduce the boundary at 249 and 250 ms before changing packet size, capacity or checkpoint timing. Record both successful admissions and credit discarded at each interruption.

## What the guest trials establish

A [separate experiment](https://github.com/millosh/mad/blob/4b9a2df733ac235680a267b4a05809bfccc08a4d/docs/results.md) used three Linux guests with independent disks on one physical machine. The original guest and disk were removed after 7, 29 or 59 out of 60 results. In each case the remaining pair recovered a majority checkpoint. A single voter was unable to authorize recovery. The pair completed the same sequence. The successor then rebooted and checked a changed Linux boot identifier. The next debit reduced its stored parent credit from 63,616 to 63,584 bytes at a fixed logical tick.

This validates preservation of a positive balance and relative service positions in those runs. The short-uptime starvation result comes from the recurrence and synthetic traces. The guests did not undergo twenty rapid kernel reboots. Their shared physical host also limits what can be concluded about independent failure domains.

Three separate predicates deserve measurement in future work.

- **State recoverability** asks whether a surviving set can reconstruct the agreed balances, receipts and order.
- **Authorization to proceed** asks whether enough participants can commit a successor decision.
- **Progress** asks whether the work can accumulate enough usable credit under the interruption pattern.

The one-client construction satisfies the first two by assumption while failing the third. A useful follow-up would vary the energy or write cost of checkpoints against the expected waiting time under measured interruption traces. The present model makes no claim about an optimal interval or novelty relative to prior scheduling research.
