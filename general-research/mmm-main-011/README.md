# Progress counts are not resumable checkpoints: an exact six-task external-scaffold counterexample

**SHS release MMM-MAIN-011 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-011 | Historical-backlog lane | Methods note | 2026-12-27 | SHS-reviewed research note, not peer-reviewed.

## Abstract

An earlier research card proposed explicit, accessible external task state rather than reliance on implicit context or mental visualization. We recover the substantive hypothesis and supply a new finite counterexample to progress-count sufficiency. A six-task directed acyclic graph has eleven valid completion states; three of its seven possible completed-task counts fail to uniquely specify the eligible next actions. Seven valid states fall within these ambiguous count classes. Explicit identities of completed steps plus prerequisites resolve next-action eligibility in this model. A separate reachability oracle matches the enumeration. This formal result is not a measurement of cognition, disability, user satisfaction or memory.

## Context

Clark and Chalmers (1998) argue that resources outside an individual's body can play an active role in cognition. Their claim is stronger than the design premise used here: one can accept the utility of external notes without committing to a theory of mental boundaries. A research handoff that specifies current state, clear sequential tasks, and text with optional visual representation is a testable accessibility-oriented design idea. The present work addresses information sufficiency in a hypothetical task model, not the still-unverified usability claim. No participant data or personal medical information are used.

## Methods

Six anonymous tasks A,B,C,D,E,F have prerequisite relationships A→B, A→C, B→D, C→E, D→F, E→F. A valid completed set S must contain each prerequisite of each member. Its eligible set E(S) is the set of incomplete tasks whose immediate prerequisites are all in S.

We compare two representations: scalar progress |S|, and explicit completed-task identities plus a versioned prerequisite graph. The former is sufficient for next-action eligibility on the reachable state space only if E(S)=E(T) for every valid S,T with |S|=|T|. Enumerate all 2^6 subsets, rejecting any invalid prerequisite closure. Independently start at the empty set and use a separately specified edge list to enumerate each possible next completion until no further actions remain. This second computation checks reachability and the exact eligible sets. State identities, not elapsed time or task ordering, are the model's only context.

## Results

| Completed count | Valid states | Distinct eligible sets |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 2 | 2 |
| 5 | 1 | 1 |
| 6 | 1 | 1 |

For example, completing A,B permits C or D; completing A,C permits B or E. Both are 2/6 complete. At count 3, ABC allows D or E, ABD allows C, and ACE allows B. Across all eleven states the two algorithms agree. A fixed progress-count-only choice cannot recover the correct eligible set for all states in the three ambiguous classes. Seven of the eleven states belong to these classes; they are not a probability distribution or observed error rate. In the stipulated model exact identities and a known graph are sufficient by construction.

## Interpretation, alternatives and falsifiers

The original-to-programme extension is this particular checked counterexample, not a new order-theoretic result. A fixed linear chain is an alternative where count does identify the next step; so count summaries remain useful in restricted contexts. A concise eligible-action list alone might suffice for routing, but cannot in general reconstruct the complete checkpoint or evidence history. Real handoffs may also require failed attempts, partial work, revisions, authorization, uncertain completion, dependencies that change over time and semantic judgment. State labels are not evidence that work actually happened.

A candidate practical scaffold is plain text with task IDs, current state, prerequisite revision, completion-evidence reference, explicit next eligible task(s) and unresolved constraints. If evidence is missing, label the state pending and request clarification rather than infer completion. Optional visuals may be helpful but are not necessary for interpreting the text. Nothing here establishes a human cognitive benefit; users must retain agency. Falsify the mathematical claim by a contradictory valid-state enumeration. Falsify transfer to an actual handoff if explicit checkpoint identity still fails to resolve eligibility, or future independently authorized usability evidence shows no benefit or additional burden. No human-subject investigation is part of this work.

## Reproducibility and reference

Standard library Python 3, deterministic subset enumeration and distinct reachability oracle, three test groups, identical replay. No third-party code or data. The independent computation does not constitute independent human expert evaluation.

Clark, A. and Chalmers, D. J. (1998), The extended mind, Analysis 58(1). https://doi.org/10.1093/analys/58.1.7; author-hosted text https://consc.net/papers/extended.html. Public source consulted, no reproduction of its text.
