# Single-loss agreement does not identify double-loss output in monotone four-input truth tables

**SHS release MMM-MAIN-079 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal evidence-methods note — 2026-12-29.** Abstract Boolean tables only. No organism, genetic manipulation, wet lab, infrastructure architecture or reliability prediction.

## Abstract
We enumerate the monotone Boolean functions of four availability flags for which the empty set gives zero, the full set gives one and every three-element subset gives one. 113 of 168 monotone tables satisfy these observations while the number of accepted two-element subsets ranges from zero to six. Independent enumeration via minimal accepted antichains reproduces the full histogram. Even imposing monotonicity, complete agreement under single-loss observations does not identify all double-loss outcomes.

## Source context
Edelman and Gally (2001), *PNAS* 98:13763–13768, [doi:10.1073/pnas.231499798](https://pmc.ncbi.nlm.nih.gov/articles/PMC61115/), distinguish structurally different elements with overlapping function from identical redundancy; their account makes context relevant and advances broader evolutionary claims. This motivates careful definition of context and evidence rather than inferring degeneracy, redundancy or evolution from agreement in selected tests. Our tables contain no structures or biological mechanisms and cannot establish those claims.

## Methods
Represent each of the sixteen subsets S of four anonymous inputs by an integer mask. A Boolean function is monotone if f(S)≤f(T) whenever S is a subset of T; it suffices to test single-element extensions. Exhaustively examine all 2^16 tables. Retain monotone tables, then apply the observed constraints f(empty)=0, f(full)=1, f(S)=1 for all |S|=3. Count accepted sets of size two and one. A second formulation enumerates all antichains of subsets (minimal accepted inputs); each yields a unique monotone table via upward closure, including constant functions. Compare the joint histograms and witness tables.

## Results
168 monotone tables, 113 with the fixed constraints. The histogram for the number of accepted size-two subsets 0 through 6 is 1,6,15,24,27,24,16. Both endpoints occur, although every one of the 113 tables has identical specified observations. The count of accepted singleton states is separately recorded. No probability distribution over functions or failures is asserted. The finite table inventory is not a repeat of a component-availability simulation or a measured perturbation study.

## Discussion
If the intended claim is only single-loss behavior, the stated observations identify it. If the claim extends to more contexts, monotonicity alone leaves alternatives. Additional mechanistic assumptions can restrict the tables but must be qualified separately. The exercise neither establishes structural redundancy nor functional degeneracy, which require structural and contextual evidence; evolutionary necessity is outside the model. An offline evidence schema can distinguish observed cases, unobserved cases, monotonicity assumptions and alternative functions without prescribing actual system design. Falsifier: disagreement between truth-table enumeration and minimal-set representation, or a table outside the stated bounds. No empirical or causal inference follows.

## Reproducibility
Python 3 standard library; CODE.py emits RESULTS.json; TEST.py independently verifies the antichain enumeration and witness counts. Byte-identical replay; same-author mathematical check rather than expert scientific review.
