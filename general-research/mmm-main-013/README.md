# Concealed disagreement under single-tag projection: an exact audit for a provisional identity-evidence codebook

**SHS release MMM-MAIN-013 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-013 | Historical research backlog, philosophy and content-analysis methods | 2026-12-27 | Formal methods SHS-reviewed research note; no identity inference.

## Abstract

An evidence codebook that permits multiple candidate tags may lose meaningful disagreement if all annotations must be reduced to one priority tag. Over all 64 ordered pairs of sets from a three-tag inventory, exact set agreement occurs in eight pairs, while agreement after a deterministic priority projection occurs in 22. Fourteen apparent matches conceal unequal sets; the same count holds for all six priority orders in this symmetric enumeration. An independent preimage count confirms the result. These are not observed annotators, frequencies of opinions or measures of people's identities.

## Context and scope

Moeller and D'Ambrosio (2021) discuss sincerity, authenticity and profile-oriented identity practices; the public publisher description emphasizes how self-presentation can be mediated by observation of others' assessments. This philosophical framework is not a diagnostic or empirical classification of persons. An earlier provisional research codebook distinguished evidence for role-linked, conviction-linked and audience-assessment-linked language, allowed overlapping candidates and retained uncertainty. This study uses only those generic public-source-inspired motifs. No private historical theory extension, personal statements, ethnicity, age, real persons or participant data are disclosed. Marchal et al. (2022) discuss methodological complications in evaluating multi-label annotation quality and alternatives to single-label agreement. We supply a finite projection audit, not a new reliability statistic or empirical validation.

## Method

Use abstract candidate tags S (role/norm-linked evidence), A (conviction-linked evidence), P (audience-assessment-linked evidence). Treat them as possible evidence codes for a stated reason, never definitive identity labels or personality attributes. The full sets may be any subset of {S,A,P}. Empty means no candidate in the stipulated set, recorded as U (unknown or inadequate evidence); it does not mean the person lacks a trait. Actual coding would need separate unknown, contradiction, context and evidence records; this fixture abstracts these.

Two anonymous coding outputs are modeled as ordered pairs (X,Y) of subsets. Enumerate all 8² pairs, not a probability model. A priority projection returns the first member of a set in a specified ordering, or U for empty. Compare exact set equality against projected equality, repeating for each of the six possible orders. Independently use the preimage cardinality of projected classes: per order they are 4,2,1,1, yielding 4²+2²+1²+1²=22 projected matches; exact equality gives 8. Thus fourteen pairs are unequal despite appearing equal.

## Results

| Quantity | Count per priority order |
|---|---:|
| Ordered pairs | 64 |
| Exact set matches | 8 |
| Projected matches | 22 |
| Projected matches with unequal sets | 14 |
| Unequal sets among projected matches (enumeration fraction) | 7/11 |

For example, under S,A,P priority, {S,A} and {S,P} both display S, hiding distinct secondary candidate evidence. Any identical set must have identical projection, hence the compression cannot lose an exact agreement in this fixture, but it can conceal disagreement. The aggregate count is invariant across priorities because all subsets are enumerated symmetrically; the individual collapsed pairs change. Actual coder distributions are not symmetric in general. No chance-corrected statistic, sampling inference or estimate of annotation reliability is asserted.

## Interpretation and falsifiers

The distinct original-to-programme result extends the previously proposed codebook with a finite, checked information-loss audit; it is not a repeat of the historical overlapping-tag proposal. A compact presentation tag may be useful for display, but retain the source statement/context, full candidate set, contradictory evidence and unknown explicitly when authorized, and distinguish visible evidence from subjective experience. Alternative coding systems may represent ordinal score, multiple dimensions, a narrative explanation or explicit abstention instead of labels. No label proves a practice, mental state, societal stage or cultural difference. The fixture cannot assess whether the proposed tags are valid, exhaustive, objective or comprehensible. If operational decisions require exact agreement, use the full set rather than a projection. No actual labeling or downstream profiling is proposed.

Formal falsifier: preimage counting or enumeration gives a different count for the same inventory and projection. Empirical transfer falsifier: independent authorized annotation evaluation shows the projection captures all decisions relevant to the intended task, or the codebook itself fails construct validity. Human evaluation remains pending; no participant recruitment.

## Reproducibility and references

Standard library Python 3; exhaustive ordered pairs and six orders, separate bit-vector preimage counting, three test groups, deterministic result replay. Not peer review.
- Moeller, H.-G., and D'Ambrosio, P. J. (2021). You and Your Profile: Identity After Authenticity. Columbia University Press. https://cup.columbia.edu/book/you-and-your-profile/9780231551595/ — public publisher description.
- Marchal, M., Scholman, M., Yung, F., and Demberg, V. (2022). Establishing Annotation Quality in Multi-label Annotations. COLING. https://aclanthology.org/2022.coling-1.322/ — methodological context, not a reproduction of their metric or data.
