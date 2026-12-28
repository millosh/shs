# Hysteresis reduces status changes at the cost of retained assertions: an exhaustive trace audit

**SHS release MMM-MAIN-019 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-019 | Formal monitoring methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

We reproduce an offline six-value status demonstration and extend it to all 729 length-six traces over an abstract low/middle/high alphabet. Relative to a single upper threshold, a two-threshold memory rule produces fewer transitions in 229 traces and equal transitions in 500, but retains an asserted state after the instantaneous condition has ceased in 352 traces. The transition reduction and status freshness are distinct objectives. No operational policy, live telemetry, device settings or actuator control is proposed.

## Background and question

Cybernetic feedback and hysteresis distinguish observation from a remembered state. A public technical explanation of Schmitt triggers describes the use of distinct switching thresholds on rising and falling inputs to reduce noise-related switching. The present study uses only the abstract switching concept, not hardware specifications. We ask how reduced flapping trades off against retained status in a small finite offline fixture; neither immediate nor remembered state is inherently the true physical condition or authorized action.

## Methods

For scalar artificial inputs, initialize both status rules to 0. Single threshold: output 1 iff value >80. Memory rule: set 1 when >80, set 0 when <65, otherwise retain previous state. Both thresholds are arbitrary dimensionless fictional units. A transition counts each adjacent unequal state including the starting 0. The baseline toy sequence [78,82,79,81,77,64] produces immediate [0,1,0,1,0,0] and hysteretic [0,1,1,1,1,0]. Extend to all 3^6 traces using representative values 64,77,82. Count switching difference, ticks asserted by memory but not instantaneous criterion, and high ticks missed by memory. Equal threshold values are separately tested. The oracle reconstructs remembered state from the last decisive earlier value rather than updating state.

## Results

Baseline: four transitions become two, while middle values retain the assertion. Across the 729 traces:

| Metric | Count |
|---|---:|
| Fewer transitions under memory rule | 229 |
| Same number | 500 |
| More transitions | 0 |
| Traces with additional asserted ticks | 352 |
| Additional asserted ticks (total) | 547 |
| Missed instantaneous high ticks | 0 |
| Maximum additional ticks in a trace | 5 |

For [82,77,77,77,77,77], immediate status turns off after the first tick, while memory remains asserted through the last. Because the high threshold is shared, every high tick sets the memory rule to 1. Suppressed immediate reversals may therefore leave a prolonged assertion. The 729 traces are equally enumerated alternatives, not probabilistic noise samples or estimates of real behavior.

## Interpretation, alternatives, assumptions and falsifiers

A lower transition count alone cannot establish correct observation, faster response, or safer operation. The reference instantaneous condition is a stipulated comparator, not ground truth. A retained status may be suitable if it is explicitly defined as a latent remembered state; it may be misleading if read as a current measurement. Alternative policies include debounce, time-based expiration, separate uncertainty and status displays, or a differently specified threshold; none is recommended for a real system here. Actual signal provenance, noise, time scale, false alarm costs, missed changes, recovery latency, independent oversight and external safety overrides matter. Monitoring signals do not grant institutional authority or permission to actuate. A read-only toy audit could compare transition counts and stale-status duration separately, preserving timestamps; no production changes. Falsifier: disagreement with the exhaustive last-decisive-sample oracle or a counterexample within the declared finite alphabet. Any use outside this fixture requires independent qualification. No real network, health, machinery, security or safety-critical control.

## Reproduction and sources

Python 3 standard library; three test groups for the 729 traces, baseline, exact equality boundaries. Same-run numerical checking is not external expert review.

- Texas Instruments, Understanding Schmitt Triggers, application brief SCEA046B, revised April 2025, section on hysteresis. https://www.ti.com/lit/ab/scea046b/scea046b.pdf . Only the two-threshold abstraction is adopted; no circuit or device guidance.
- W. Ross Ashby, An Introduction to Cybernetics (1956), general feedback and regulation context; no source quotation or claim to reconstruct text.
The baseline is an artificial illustration; the finite trace audit is an extension, not a novelty claim about hysteresis theory.
