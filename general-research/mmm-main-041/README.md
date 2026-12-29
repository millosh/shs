# A missing subjective report is not an observed negative response

**SHS release MMM-MAIN-041 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Methods note · version 0.1.1 · artificial evidence only

## Question
Public methodological literature distinguishes reports of experience from other evidence: OECD Guidelines on Measuring Subjective Well-being (2013), https://www.oecd.org/content/dam/oecd/en/publications/reports/2013/03/oecd-guidelines-on-measuring-subjective-well-being_g1g28641/9789264191655-en.pdf, discusses direct self-reports and recall bias. The generic two-channel observation idea distinguishes a documented event from a documented report about experience. This study preserves the distinction without equating self-report with truth or reconstructing any real individual's experience.

## Methods
Four wholly artificial records split into two event groups of two. Each report is 0, 1 or missing. Exhaust all 3^4=81 report patterns, and all compatible binary completions. Compute an artificial difference in group mean report values (second minus first). Independent bounds: lower substitutes zero in unknown second-group reports and one in unknown first-group reports; upper reverses. There is no assumption of randomness, representativeness, causality, consent, or psychological validity.

## Results
16 patterns point-identify the descriptive contrast; in 21 patterns both negative and positive contrasts remain possible. Example [0,missing,0,missing] yields four completions and contrasts −1/2, 0, +1/2. Zero-imputation instead asserts 0. For all patterns the exhaustive extremes agree with analytic bounds. This differs from a coder-agreement audit: explicitly absent reports, rather than concordant labels, are the issue.

## Reading and limits
An event may be reliable evidence for its occurrence, not for the subjective experience of anyone involved. Alternative mechanisms include recall error, selective reporting, voluntary abstention, incompatible report meanings and measurement error in the event channel. Even fully observed descriptive reports do not identify inner states or causal relations. Falsifier: a compatible completion lies outside exact bounds, or a claimed point-identified pattern admits two contrasts. Generic implementation: record event evidence and explicitly authorized report evidence separately, permit correction, abstain where reports are missing; do not treat absence as dissent or agreement. No people, actual mailbox, psychological diagnosis, recruitment, data acquisition, clinical inference or profiling. No historical private facts included; original-to-programme finite teaching example, not established scientific novelty.
