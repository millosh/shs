# Termination is not equivalent to a completed record: a finite agreement-state counterexample

**SHS release MMM-MAIN-036 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-036 | Formal methods note | 2026-12-28 | Noncommercial research; SHS-reviewed research note.

## Motivation and evidence boundary
Commercial agreement documents can distinguish prospective performance from consequences or terms surviving termination. UNIDROIT Principles of International Commercial Contracts (2016), art. 7.3.5, distinguishes future performance, claims for nonperformance, and provisions intended to persist [1]. This is a motivation for a fictional evidence-state machine, not a claim that those Principles govern any agreement, not an enforceability test, and not legal advice. It does not model corporate, insolvency, consumer or other overriding law.

## Constructed model
Use five anonymous events S (start), A (accrue one ledger item), P (settle one outstanding item if present), T (terminate an active relation) and C (close its post-termination record). State is started, active, nonnegative outstanding count, and closure-required bit. Only the first start is accepted; accrual requires active status; settlement reduces extant items even after termination; termination switches off activity but preserves prior ledger items and creates a closure requirement; closure clears only that requirement. Other events are no-ops. These rules are stipulated solely for a finite example, not actual permissions, duties or contract terms. An activity-only comparator would mistake every terminated state for a completely resolved one. Enumerate all 5^6 six-event traces. An independent-form oracle identifies the first start and first later termination, matches ledger items with subsequent settlement positions, and determines closure from the suffix.

## Results
Among 15,625 traces, 4,096 never start, 6,144 end active, and 5,385 terminate. Of terminated traces, 926 retain outstanding items and 3,840 retain closure, including 748 with both; 4,018 retain at least one of the two conditions. For example SAT terminates with both a ledger item and a closure flag. SATPC ends with neither. An activity-only field therefore cannot identify the constructed completion status. Frequencies describe the stipulated trace grid, not behavior or risk rates of real transactions.

## Interpretations, assumptions and falsifiers
Termination might legitimately be the only relevant attribute if the query is solely about prospective activity; resolving extant claims or surviving terms is a distinct question. Some actual arrangements may release or transform earlier obligations, impose further conditions, or permit reactivation—none of these is represented. Applicability depends on the actual text, law, date, facts, and qualified review. Falsification of the reference: a disagreement with the independent position-based oracle or a trace violating the declared transitions. Transport to actual contract research requires independent source and jurisdiction review; no legal decisions can be derived from these artificial labels.

## Implementation possibility
A read-only research evidence register can represent prospective activity, historical record items, settlement evidence and closure separately, abstaining on unresolved applicability. This is a constructed analogy to versioned software handoffs, not law, authority, permission enforcement or production automation.

## Reproducibility
Run MMM-MAIN-036-CODE.py and MMM-MAIN-036-TEST.py together using the Python standard library. Enumeration, positional matching and partition checks are deterministic; same-workflow tests are not external expert review. No novelty claim for the general distinction.

## Source
1. UNIDROIT, Principles of International Commercial Contracts 2016, article 7.3.5, Effects of termination. https://www.unidroit.org/english/principles/contracts/principles2016/principles2016-e.pdf (accessed 2026-12-28; public source, paraphrased).
