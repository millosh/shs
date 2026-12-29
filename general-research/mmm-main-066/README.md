# Complete timing marginals and outcome-specific means need not determine early conditional accuracy

**SHS release MMM-MAIN-066 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | finite synthetic behavioral-research methods note

## Question and source
Fast and slow errors: Logistic regression to identify patterns in accuracy–response time relationships (2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6797658/) discusses conditional accuracy functions and relationships between response times and correct or incorrect responses. That methodological context motivates the following exact identification question. If a report preserves the entire discrete response-time histogram, total accuracy, and mean times separately for correct and incorrect outcomes, is conditional accuracy among early observations uniquely recoverable? This is a reporting audit, not a participant experiment or clinical model.

## Model and methods
Eight abstract observations, four correct and four incorrect, each assigned time bin 1, 2, 3, or 4. Generate the 35 weak compositions of four over four bins for each outcome; each of the 1,225 pairs represents one distinct contingency table, not a probability sample. For correct counts c and incorrect counts e, the summary consists of h=c+e and S=sum(t*c_t). Overall accuracy is fixed at 1/2; h identifies the overall mean and S determines both outcome-specific means, since the incorrect sum is sum(t*h_t)-S. Target K=c_1+c_2; when h_1+h_2>0, early conditional accuracy is K/(h_1+h_2). Group all tables by (h,S) and find sharp attainable values of K. The independently formulated oracle instead selects four correct positions from each sorted eight-bin multiset and recomputes the group table.

## Results
The 1,225 tables yield 939 summary classes; 183 (19.49% of these classes, not a subject probability) permit different K, and the largest count gap is two. Witness: h=(0,2,4,2), S=12. Correct and incorrect counts respectively (0,0,4,0) and (0,2,0,2), or the reverse, share total accuracy 1/2, full time distribution, and each outcome's mean time three. Early conditional accuracy nevertheless ranges from zero to one. The independent labelled-position oracle reproduces every attainable target class; all three tests and byte-identical replay pass.

## Interpretation, alternatives, limits
The preserved aggregate summaries answer overall and average-time questions but not this conditional target; the joint contingency table or additional explicitly justified assumptions are needed. For an empty early stratum the conditional accuracy is undefined, not zero. The finite counterexample does not establish a particular cognitive mechanism, estimate behavior, recommend an experiment or describe a health condition. Time bins are arbitrary, no sampling uncertainty or subject correlation is modeled. If all early outcomes are known, or if the target is only overall accuracy, the marginal ambiguity is immaterial. Falsifier: an attainable table omitted by the alternate labelled-position enumeration, an impossible included value, or a witness failing its stated summaries.

## Reproducible implementation
A read-only reporting QA fixture can retain the joint count vector when early conditional accuracy matters, or report the exact attainable set under stated constraints. Run the supplied standard-library CODE.py, compare stdout with RESULTS.json, and run TEST.py. Same-author independent algorithmic check, not independent expert review. No participant, intervention, diagnostic claim or scientific novelty claim.
