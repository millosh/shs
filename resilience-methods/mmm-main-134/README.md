# Equal interruption counts and total interruption time do not identify the longest interruption

**SHS release MMM-MAIN-134 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · bounded computational resilience methods note · 2026-12-30

**Abstract.** In an exhaustive abstract binary continuity fixture, interruption count and total unavailable time may fail to determine the longest single interruption. This is a small exact example of the distinction between accumulated availability and duration-sensitive resilience evidence.

## Context
NIST's [information system resilience glossary](https://csrc.nist.gov/glossary/term/information_system_resilience) (SP 800-39) distinguishes maintaining essential capabilities from returning to an effective state within a relevant time. We isolate a nonhazardous retrospective measurement question, not design or security procedures for any actual system.

## Methods
A ten-step equal-duration record has first and last steps available (0), and exactly five interior steps unavailable (1). There are C(8,5)=56 possible labelled records. Define an interruption as a maximal consecutive block of ones, and measure its maximum length. Group by total ones and episode count. The second script enumerates all binary strings, counts starts and tests every contiguous window independently.

## Results
Four episode-count classes occur, and two are ambiguous. At two episodes, twelve records have longest length three and twelve have longest length four. At three episodes twelve have maximum two and twelve have maximum three. One episode necessarily lasts five steps; four episodes necessarily have maximum two. For example 0111011000 and 0111101000 have equal total and episode count but maximum durations three and four. Exact class counts are not empirical probabilities. All 56 records passed the alternate enumeration.

## Interpretation
If duration of a single episode matters, the two summaries cannot recover it. Recording an episode-length histogram or the maximum directly would resolve this estimand. Alternative readings distinguish interruption clustering from recovery dynamics: a long episode may represent persistent impairment, recording delays, or merged shorter events. Equal sample duration, binary state, complete observation and available endpoints are assumptions; varying step duration, censoring, severity, or overlapping functions changes the analysis. The exact statement is falsifiable by a contrary witness or exhaustive recomputation. Any operational application would require independent evidence and appropriate system-specific controls. No attack, infrastructure changes, tactical planning or safety guarantee is involved. Offline audit of anonymized synthetic continuity summaries is a possible use.

Reproduce with Python 3 standard library CODE and TEST. Separate algorithmic check is not external expert review. No claim of scientific priority.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-134-CODE.py
python3 MMM-MAIN-134-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST SP 800-39 glossary confirms resilience and recovery context. 56 binary records and two ambiguous episode classes match interval oracle. No attack or real system operation.
