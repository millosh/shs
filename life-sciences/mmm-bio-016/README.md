# Equal one-step retention does not identify two-step retention in a synthetic heterogeneous renewal model

**SHS release MMM-BIO-016 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM — applied life-sciences computational methods note, 2026-12-28; no empirical or clinical inference.

## Context and question
The review *Proteome Turnover in the Spotlight* ([2021](https://doi.org/10.1074/mcp.R120.002190)) distinguishes protein abundance from turnover dynamics. *Protein Turnover in Aging and Longevity* ([2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6022828/)) reviews turnover in the broader proteostasis context. These motivate a formal problem: does a pooled single-interval retention measurement identify a subsequent retention value if equal-abundance anonymous components have differing fixed retention? No specific molecule, organism, labeled substance, assay or experimental prescription is chosen.

## Model and methods
Four distinct equal-abundance conceptual components each retain an old-label fraction p_i per dimensionless interval. Stipulate constant p_i, no exchange between classes and no appearance of new old label; any replacement is unlabelled, keeping total class abundance fixed. In the normalized pool, S(t)=sum(p_i^t)/4. Thus S(1) is mean retention while S(2)-S(1)^2 is population variance of retention across classes. This is a mathematical identity for the stipulated model, not a measured protein lifetime.

Restrict p_i to k_i/8, k_i in {1,...,7}, and enumerate the 210 unordered four-tuples. Group by exact rational S(1) and compare S(2). Verify by a separate ordered-tuple inventory collapsed to multisets, and count microscopic fair integer-draw pairs as an independent probability oracle. Test the variance identity's nonnegative consequence and equality condition over the full grid.

## Results
25 distinct first-step values occur; 21 cells containing 206 profiles allow more than one second-step retention. Maximum observed second-step gap is 9/64 (0.140625). For S(1)=1/2, uniform (4,4,4,4)/8 has S(2)=1/4; heterogeneous (1,1,7,7)/8 has S(2)=25/64. Each has identical total abundance and first pooled retention, yet different continuation. All fixture identities reproduce under exact arithmetic. This does not estimate frequency of heterogeneous turnover or establish any aging relationship.

## Alternative interpretation and falsifier
A known common retention factor yields no such ambiguity; measured class-resolved retention or additional intervals may constrain this model. An observed nonexponential pool may also reflect changing rates, class-weight drift, observation error, exchange, cell division or multiple other mechanisms. Within this model S(2)-S(1)^2 measures stipulated heterogeneity, not necessarily actual mechanism, biological age, efficacy or healthspan. A discrepancy with the integer-draw oracle or a negative variance gap under the same model falsifies the arithmetic. Empirical applicability is an independent evidence question, not addressed by the artificial cohort. No lab handling, organism manipulation, intervention, or individual advice.

The proposed implementation is a reproducibility check on synthetic longitudinal summary calculations: explicitly name the retention model, avoid fitting a uniform factor as an unqualified mechanistic inference, retain unknown heterogeneity. The connection to saturation-mixture identifiability is a mathematical analogy, not operational coupling. Original-to-MMM illustration, not a priority claim.

## Reproducibility
Run MMM-BIO-016-CODE.py and MMM-BIO-016-TEST.py with Python 3 standard library. Three test groups pass, including independent-route enumeration. Expert biological and scope review pending.
