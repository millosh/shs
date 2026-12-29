# Global mixed evidence need not imply local contradiction: a finite scoped audit

**SHS release MMM-MAIN-065 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | formal methods note

## Context and question
The distinction between evidence for and against a proposition is discussed in the Stanford Encyclopedia of Philosophy, Truth Values (https://plato.stanford.edu/entries/truth-values/), including four-valued approaches associated with Dunn and Belnap. This note constructs an abstract audit fixture: when scope identifiers are stripped from evidence, does the global presence of both signs identify any individual scope with both signs? It does not assert that a bookkeeping model constitutes a complete paraconsistent logic, determines truth, or models a particular person's philosophy.

## Methods
Three distinct named scopes, each represented by two independent evidence flags: 0 neither, 1 affirm only, 2 reject only, 3 both. All 4³ states are enumerated once, comparing bitwise union across scopes with the count k of scopes in state 3. A global state of 3 is called mixed evidence, not universally a contradiction. For globally mixed evidence, total count is 4³−2·2³+1=49 by inclusion-exclusion; excluding all locally mixed scopes leaves 3³−2·2³+1=12. For k≥1, choose k scopes with both and assign one of the remaining three states to each other scope: C(3,k)3^(3−k). These are separate exact reference counts, not empirical probabilities.

## Results
Of 64 states, 49 show global mixed evidence. Twelve of those have no scope with both signs; 27 have one, 9 have two, 1 has three. The remaining global states are neither (1), affirm only (7), reject only (7), all with k=0. For example scopes (neither,affirm,reject) and (neither,neither,both) share global state 3 despite different local conflict counts. Every k in [0,3] is feasible under the same global state. Independent inclusion-exclusion and partition checks reproduce the table; three tests and exact replay pass.

## Interpretation, assumptions, falsifier
Scope must carry proposition identity and context; if all scopes refer to the same proposition under the same meaning and validity assumptions, global conflicting evidence may be germane, but it still does not locate which scope recorded both. Distinct expressions or subjects cannot be equated by a bitmask. Scope identity, completeness, evidence validity and authority require separate checks; unknown/absent evidence is not false. Falsifier: any enumerated state conflicting with the inclusion-exclusion formulas or a scope reconstruction inconsistent with its input. Read-only evidence register design can retain scope, source, and separate affirmative/reject flags, and decline an inference when the scope is unavailable. This is not a claim about real authority, systems integration, inference rules or philosophical equivalence. No private prior material is reproduced; no novelty claim.

## Reproducibility
Run supplied CODE.py and TEST.py with Python standard library, exact finite state enumeration and independent combinatorial check (same author, external review pending). No external dataset.
