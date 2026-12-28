# A two-component tissue mixture can conceal concordant within-component marker changes

**SHS release MMM-BIO-010 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-BIO-010 | Exact synthetic methods note | 2026-12-28 | SHS-reviewed research note.

## Motivation and question
Aging omics interpretation can be confounded by changing tissue composition; the review Considerations for reproducible omics in aging research [1] discusses composition-aware analysis. Methodological reviews of cell-specific profiling caution that technical profile differences also affect deconvolution [2]. We ask whether the sign of a bulk marker difference identifies concordant within-component directions in a minimal mixture. This is a didactic exact replication of a known identifiability concern, not a new biological phenomenon.

## Model
For two invented components with marker values a,b at baseline and c,d at follow-up, let p and q be their first-component fractions of measured RNA contribution. Bulk marker M(a,b,p)=pa+(1-p)b. RNA contribution is not necessarily cell fraction. The difference is exactly p(c-a)+(1-p)(d-b)+(q-p)(c-d). The first term is a fixed-baseline-weight within-component contrast; the second is a composition contrast at follow-up. Alternative reference weights allocate interaction differently but preserve the total. All variables are synthetic, dimensionless with linear comparable scale, no stochastic noise, no clinical or assay claims.

## Finite experiment and results
Enumerate positive integer marker values 1 through 5 for each component/time and p,q in {1/4,1/2,3/4}: 5,625 cases. Of 900 with both components increasing, two have a decreasing bulk marker and four have a zero bulk difference. The reversed-time cases give identical counts for concordant declines. No concordant reversal occurs with fixed p=q. For example a=1,b=4,c=2,d=5,p=1/4,q=3/4 gives bulk change -1/2 even though both markers rise by 1. An initial bounded 1–4 grid had 2,304 fixtures, 324 concordant increases, zero strict reversals and two equalities; the one-unit expansion was an exploratory sensitivity check, not a preregistered confirmatory experiment. The counts describe grid geometry rather than biological prevalence.

## Assumptions, alternative interpretations and falsifier
A bulk finding can measure an authentic tissue-level change even when cell-level changes differ; the estimand determines relevance. Fraction changes can reflect RNA content, composition, sampling or technical factors, and cell-type labels and reference profiles may be imperfect. These exercises cannot identify any cell type, disease, age trajectory, pathway or intervention benefit. Falsifier: an exact arithmetic discrepancy or a strict opposite pooled direction with fixed positive mixture weights and concordant component changes. Empirical transport would require appropriate independently measured contribution weights, reference validation and uncertainty, not simply applying this fixture to patients.

## Reproducibility
Python standard library fractions; integer repeated-pool oracle, symmetry and counterexample tests. Run MMM-BIO-010-CODE.py and MMM-BIO-010-TEST.py together. This is nonclinical research with no recruitment, intervention or wet-lab work.

## Sources
1. Considerations for reproducible omics in aging research. https://pmc.ncbi.nlm.nih.gov/articles/PMC10527412/ (accessed 2026-12-28; composition and cell-autonomous interpretation).
2. Sources of variation in cell-type RNA-Seq profiles. https://pmc.ncbi.nlm.nih.gov/articles/PMC7505444/ (accessed 2026-12-28; reference-profile technical variation).
