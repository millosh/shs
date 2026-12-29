# Equal aggregate decision rates do not identify paired consistency: exact finite bounds

**SHS release MMM-MAIN-046 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Noncommercial formal methods note · version 0.1.1 · synthetic

## Motivation and assumptions
Dwork, Hardt, Pitassi, Reingold and Zemel distinguish classification frameworks that use a specified task-relevant similarity metric from statistical parity (*Fairness Through Awareness*, https://arxiv.org/abs/1104.3913). This note gives a deliberately narrower mathematical audit: identical marginal binary decision rates need not identify agreement on independently justified matching of fictional cases. It does not define actual fairness, infer discrimination, prescribe a legal rule, or assert that similar people always need identical outcomes. No human, organization or protected-attribute dataset is used.

## Method and results
Six labeled pairs of abstract cases are formed by assumption before decisions are observed; each side of every pair receives a binary decision. Enumerate both six-bit profiles A and B, 4,096 equally enumerated configurations. Let k=sum(A), l=sum(B), and D be the number of unequal pairs. If j is the number of joint positives, D=k+l−2j. Exactly max(0,k+l−6)≤j≤min(k,l) is possible. Thus the sharp disagreement interval is |k−l|≤D≤min(k+l,12−k−l), with steps of two. A separate combinatorial oracle counts configurations with each j as C(6,k) C(k,j) C(6−k,l−j); it agrees for every pair of marginals. This is a finite joint-count bound, not a claim of new general fairness theory.

Of 4,096 profiles, 924 have equal marginal rates; 64 agree on all pairs, leaving 860 rate-parity profiles with one or more disagreements. In particular A=(1,1,1,0,0,0) and B=(0,0,0,1,1,1) give equal rates 1/2 and disagree at every pair. Equal marginals k=l=3 also admit identical decisions. The configurations are not weighted probabilities of real events.

## Alternative interpretations, limits and falsifiers
If the intended question is distributional parity only, paired disagreement is not the same metric. A matching justified for one purpose may be invalid for another; relevant differences, accommodations, choice, uncertainty, and the actual context of rights and obligations may require different treatment. Marginal data alone cannot establish pair identity. Identical outcomes do not prove justified or fair treatment, and disagreement is not proof of causation or discrimination. Falsifier: an enumerated pair lies outside the sharp bound or a count disagrees with the independent overlap oracle. Actual human-related applications require separate ethical, legal and scientific qualification, not undertaken here.

## Possible implementation
A read-only research audit can keep declared matching rationale, scope, marginal counts and paired-outcome evidence separate, and abstain when matching is unavailable. This is an artificial bridge between ethical interpretation and evidence-preserving metrics; no decision system, permissions, operational policy or individual inference is proposed. Original-to-programme bounded demonstration; no scientific novelty claimed. Accompanying Python standard-library code, results and tests.
