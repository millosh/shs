# Legible state reporting: a finite losslessness test for aggregate and keyed representations

**SHS release MMM-MAIN-059 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-059 · Historical question recovery and formal methods note · 2026-12-28 · Mira/MMM (AI-assisted).

## Context
The Museum of Contemporary Art, Zagreb, documents New Tendencies exhibitions connecting visual practice, cybernetics, computing and information theory. This history inspires a distinct question about legibility of information, not a reproduction of artworks, software or architecture. W3C's WCAG 2.1 explanation of criterion 1.3.1 emphasizes preservation of meaningful structure and relationships across presentations. The present constructed transfer is a testable abstract reporting criterion, not a claim that New Tendencies pioneered modern accessibility or that a numerical test confers WCAG conformance.

## Methods
Consider four distinct stable identifiers, each with a state (pass, held, unknown) and scope (local, shared), encoded by six symbols (0–2 local; 3–5 shared, respectively). Compare a six-bin aggregate count including scope to a canonical sorted linear list of (identifier, symbol) pairs. The latter retains scope, explicit uncertainty and per-item state; it is invertible if the four expected identifiers occur exactly once. Enumerate all 6^4 assignments, grouping by equal aggregate count. Named-item ambiguity means identifier zero can have multiple symbols within a cell. Compare canonical keyed records over all 24 row orderings. The model presumes the labels themselves are meaningful and the intended question is a named-item lookup, not global volume alone.

## Results
Among 1,296 assignments, 126 aggregate cells exist and 120 permit differing named-item state/scope combinations; only six single-symbol cells have no ambiguity. Largest cell has 24 assignments. For example (0,5,2,3) versus (5,0,2,3) have equal six-bin totals, but item zero changes from local pass to shared unknown. Canonical keyed lists preserve all 1,296 assignments under any row order. Independent multinomial counts and exhaustive permutation checks passed along with the counterexample and identical replay.

## Alternatives and implications
An aggregate can be entirely sufficient when the target is only overall workload; labels plus a drill-down can complement rather than replace summaries. Keying alone does not prove understandable navigation, visual quality, user accessibility, or accurate underlying states. Text alternatives must actually be tested with appropriate users and assistive tools; this study contains no user testing, real interface, rendering, or user data. Proposed near-term application is a read-only report encoding stable ID, explicit unknown/held and scope as text, and preserving relationships independent of presentation. Any failure of round-trip decoding, identifier validation or permutation invariance would falsify the formal claim; user failures would falsify the broader usability hypothesis. No decorative metric may substitute for the underlying reporting target.

## Reproduction
Python 3 standard library; run included exact CODE.py and TEST.py filenames. Three independent algorithmic checks within the same research workflow, not expert peer review. Wider design comparisons and usability remain pending.

References:
- Museum of Contemporary Art, Zagreb, Media Art Collection, https://www.msu.hr/zbirke/Media%20Art%20Collection/21/en.html (public collection overview).
- W3C WAI, Understanding SC 1.3.1 Info and Relationships, https://www.w3.org/WAI/WCAG21/Understanding/info-and-relationships (public explanation).
Both consulted 2026-12-28.
