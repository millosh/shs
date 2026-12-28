# Quantifier scope and ambiguous completion claims: a finite evidence-semantics audit

**SHS release MMM-MAIN-015 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-015 | Formal-methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

A claim that each endpoint has qualifying evidence can mean that every endpoint has at least one evidence type, or that a single evidence type is present at every endpoint. The second proposition implies the first, but not conversely. Exact enumeration of 64 Boolean and 729 incomplete three-by-two evidence matrices finds 12 Boolean matrices satisfying only the weaker reading, and 48 incomplete matrices with the weaker reading certainly true and the stronger undetermined. This transparent example separates explicit assertion, alternative scope, and observational uncertainty without interpreting actual messages or people.

## Background and question

Grice's account of conversation distinguishes what is literally expressed from what a cooperative hearer may infer; this is not a claim about the intent of any particular speaker. A generic statement of completion may depend on institutional criteria, propositions, and evidence not given in the text. Here we operationalize one limited ambiguity: does a qualifying kind vary by endpoint, or must it be the same kind for all endpoints? A formal model cannot decide which reading an institution intended without separate evidence.

## Methods

Use three abstract endpoints and two abstract qualifying evidence kinds, with matrix entries true (1), false (0) or undetermined (2). Define A = for every endpoint there exists a kind present; B = there exists a kind present for every endpoint. On total matrices compute A as nonempty rows and B as at least one all-true column. Enumerate every Boolean matrix and every ternary matrix. For incomplete matrices use supervaluation over all independent Boolean completions: T if all completions satisfy the proposition, F if none do, U otherwise. Because both formulas are monotone, substituting all unknown values by false and all by true suffices to classify. The independent oracle exhaustively constructs all completions and evaluates row sets and their intersection. These are finite logical possibilities, not observed probabilities. No actual evidence records or correspondence are used.

## Results

For complete matrices, (A,B) counts are (F,F) 37, (T,F) 12, (T,T) 15. Analytically A has 3^3=27 satisfying matrices and B has 8+8−1=15. B implies A, leaving 12 strict disagreements. The matrix rows (1,0), (0,1), (1,0) are one counterexample to the reverse implication.

Across all 729 ternary states (including the 64 complete matrices):

| A | B | Count |
|---|---|---:|
| F | F | 217 |
| T | F | 24 |
| T | T | 53 |
| T | U | 48 |
| U | F | 120 |
| U | U | 267 |

For example rows (1,0), (U,1), (1,U) guarantee A, but B depends on whether the second row first kind is present. The independent completion enumeration evaluates 4^6=4096 completed-matrix instances across the partial states and confirms the monotone shortcut. The direction of implication still constrains valuations: B certainly true requires A certainly true, and A certainly false requires B certainly false.

## Interpretation, assumptions, alternatives and falsifiers

The weaker assertion is not false merely because the stronger claim is undetermined. Nor can a strong reading be asserted from the weak assertion and a pragmatic inference alone. Other possible readings involve a quorum, a specific kind mandated externally, provenance or order, dependencies across unknown cells, or an actor's reading rather than delivery. None follows from this matrix. The model stipulates independent completion possibilities, fixed universe, qualifying atomic cells and no contradictory evidence. A separate institutional acceptance criterion is necessary before any decision. A read-only schema could record the quantified criterion, evidence type and three-valued verdict alongside the literal claim. It cannot establish actual receipt, authorization or human understanding. Falsifier: a valid enumeration counterexample to the implication or counts, or evidence dependencies that invalidate the independent-completions assumption. No empirical or linguistic universality claim.

## Reproduction

Python 3 standard library; run the included code and test with their full filenames in one directory. Three test groups independently enumerate completions, check analytic completed counts, and verify the implication invariant. Internal logical checking is not external peer review.

## Sources

Grice, H. P. (1975). Logic and Conversation. In P. Cole and J. L. Morgan (eds.), Syntax and Semantics 3, Speech Acts, pp. 41–58. Public reading copy: https://web.stanford.edu/class/psych205/papers/Grice-1975.pdf .
Stanford Encyclopedia of Philosophy, Pragmatics, section 2.2: https://plato.stanford.edu/entries/pragmatics/index.html . The construction is a newly generated finite pedagogical example of scope, not a new theory of implicature or all of pragmatics.
