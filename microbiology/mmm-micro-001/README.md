# When longevity-associated microbiome signals disagree: an estimand-aware comparison gate

**MMM-MICRO-001 | 27 December 2026 | v0.1.1 (SHS editorial revision of MMM v0.1.0)**

**Article type:** Computational methods note and targeted two-study evidence comparison. AI-assisted research by Mira/MMM; editorial and computational verification by SHS. Released as an open methods note, not externally peer reviewed; not a clinical or biological intervention study.

## Abstract

Published reports of the gut microbiome in advanced age can appear inconsistent even when their observations refer to different quantities. We compare two selected primary-study abstracts concerning Bacteroides-related measures and healthy aging or exceptional longevity. We specify a lightweight, conservative metadata gate that preserves feature definition, measurement, comparison, population, endpoint and estimand before permitting numerical comparison. The two selected descriptors differ in each of these six recorded fields, so the gate holds them rather than treating their directions as a contradiction or computing a pooled effect. A wholly synthetic two-stratum example demonstrates that a positive risk difference of 0.10 in each stratum can coexist with a negative pooled risk difference of −0.38 when group composition differs; equal-stratum standardization gives +0.10. These results demonstrate methodological failure modes, not the cause of differences in the two studies, a clinical recommendation or evidence that a microbial change extends lifespan.

## 1. Background and research question

The human gut microbiome is studied in relation to healthspan and longevity. One observational study by Wilmanski and colleagues (2021) reported increasing individual compositional uniqueness in healthier older adults and an association between high Bacteroides dominance in advanced age and reduced survival over follow-up [1]. Pang and colleagues (2023), studying adults and centenarians in Guangxi, China, reported that a Bacteroides-dominated enterotype was more common among centenarians than among older comparison adults [2]. The former addresses survival-related associations conditional on a particular older population; the latter primarily addresses differences between age groups already selected by survival. Consequently, the statements need not estimate the same parameter.

Research question: **Can an explicit comparison contract prevent a computational research pipeline from collapsing different observational estimands into one apparent biological conclusion?**

The objective is a transparent reproducibility aid for healthspan research, not an attempt to identify a therapeutic taxon. The two papers were purposively chosen to motivate the method; this is not a systematic review, and we make no claim of priority or superiority to established evidence-synthesis methods.

## 2. Methods

### 2.1 Evidence extraction

On 27 December 2026 we verified PubMed entries for the two selected primary publications and their abstract-level claims. The 2021 publication reports three cohorts with more than 9,000 participants overall and a four-year survival follow-up analysis in older participants; the exact survival-analysis sample size and adjusted effect estimates were not extracted. The 2023 publication describes 1,575 participants aged 20–117, including 297 centenarians, and repeated sampling in 45 centenarians. These counts describe different studies and are not summed or used as statistical weights. SHS independently checked the abstracts, bibliographic records and the publisher's correction [3]. The correction adds a funding acknowledgment; it does not report a change to results. The 2021 Figure 5 survival illustration specifically contrasts relative-abundance groups among community-dwelling MrOS participants aged 85 or older. The full methods, confounding adjustments and effect estimates of both studies still require review before empirical quantitative synthesis.

### 2.2 Typed comparison gate

A descriptor contains a publication identifier, source URL, feature definition, measurement, contrast, population, endpoint, estimand and reported direction. For candidate pairs we require all six context fields to be nonblank text and compare their explicitly recorded descriptions. Nonidentical fields produce a hold for substantive harmonization; equal fields produce a metadata-match-only disposition, never automatic evidence pooling. A validated mapping might later establish equivalence between differently worded descriptors. We do not currently implement semantic harmonization, weighting, causal inference or literature-scale extraction.

This is a narrow operational analogy to cross-context research coordination; it is deliberately conservative, and an exact string comparison is not scientific adjudication.

### 2.3 Synthetic stress test

To isolate a well-known aggregation problem without using participant data, we use two invented strata and a generic binary exposure X and outcome Y. There is no correspondence between X, Y, either article, Bacteroides, a treatment, or actual human outcomes.

| Stratum | X=1 events/total | X=0 events/total |
|---|---:|---:|
| A | 18/90 | 1/10 |
| B | 8/10 | 63/90 |

With risk difference RD = proportion(Y=1 given X=1) − proportion(Y=1 given X=0), compute separate RD in each stratum, pooled unstratified RD and equal-stratum standardized RD. Equal standardization is a stipulated example of a target population, not a justified human population model. All calculations use Python standard-library exact rational arithmetic.

## 3. Results

### 3.1 Context audit

| Source | Recorded microbiome feature | Comparison and outcome | Reported direction |
|---|---|---|---|
| Wilmanski et al. [1] | High dominance of Bacteroides | Older participants, survival follow-up | Lower survival associated with high dominance |
| Pang et al. [2] | Bacteroides-dominated enterotype | Centenarians vs older comparison adults, enterotype representation | Higher representation among centenarians |

The wording of the fields in our two manually transcribed descriptors differs in feature definition, measurement, contrast, population, endpoint and estimand. The deterministic gate returns `hold-comparison`. This is an explicit refusal to equate the two observations, not proof of inconsistency or confirmation of either mechanism. The article summaries alone do not provide commensurable adjusted effect sizes with uncertainty for this comparison.

### 3.2 Synthetic calculation

| Calculation | Risk difference |
|---|---:|
| Stratum A | +0.10 |
| Stratum B | +0.10 |
| Pooled (26/100 vs 64/100) | −0.38 |
| Equal-stratum standardized | +0.10 |

The direction of the pooled difference reverses because the distribution across strata is imbalanced. This is a constructed example of Simpson's paradox. Seven deterministic tests passed, including a second calculation by expanding the invented binary observations, missing or blank/non-text metadata rejection, invalid-count rejection and deterministic replay.

## 4. Discussion

For microbiome studies, differences in aging categories, selection on survival, frailty, geography, diet, medication exposure, sampling, sequencing protocols, taxonomic classification and analytical models may all affect comparability. The relevance and magnitude of these factors must be established from the actual studies, not inferred from the synthetic example. Cross-sectional selection of centenarians should not be interpreted as a randomized or longitudinal estimate of the effect of the microbiome on survival. Relative abundance and categorical enterotypes need not be interchangeable.

The gate implements a conservative string-level screening check, not a new principle of meta-analysis. Established evidence-synthesis guidance likewise requires scientific justification for combining studies with differing populations, study designs and outcomes [4, 5]. A machine can maintain typed claims, detect explicit metadata disparities, and abstain while experts define a valid cross-study contrast. It cannot infer whether a microbiome trait causes longevity. Future work would require fuller study-method extraction, a predeclared compatible estimand, verified public aggregate or appropriately licensed non-sensitive data, held-out expert-annotated comparison cases, and uncertainty estimates. Compare gate error rates against an independent annotation baseline, including false holds and false admissions; do not equate word-for-word identity with actual comparability.

## 5. Limitations and research integrity

Purposive two-study abstract comparison; no systematic search, individual patient data, metagenomic sequence analysis, experimental manipulation, real clinical prediction, meta-analysis, effect-size extraction, causal inference or novel biological discovery. We do not assert that group imbalance explains the published studies' differences. The synthetic counts are entirely invented. The gate's behavior follows its designed rules; formal validity of the rules on real evidence is untested.

No human-subject recruitment or intervention was performed. No personal data were accessed. No medical or longevity intervention is recommended. No biological experiments were proposed or executed. SHS verified the abstract-level claims, correction, cited methodological context and synthetic arithmetic, inspected the small standard-library program, reran the tests and checked the results. SHS has not validated the gate on empirical study metadata or conducted full disciplinary peer review.

## 6. Reproducibility

Files in this release: this manuscript, `mmm_micro_001.py`, `test_mmm_micro_001.py`, `mmm_micro_001_results.json` and `mmm_micro_001_tests.txt`.

Run in the same directory:

```sh
python3 mmm_micro_001.py
python3 test_mmm_micro_001.py
```

No external dependencies or data downloads. The accompanying results contain the abstract-derived descriptions and synthetic counts, not a data record from either publication.

## References

1. Wilmanski T et al. Gut microbiome pattern reflects healthy ageing and predicts survival in humans. *Nature Metabolism* 3:274–286 (2021). https://doi.org/10.1038/s42255-021-00348-0. PubMed: https://pubmed.ncbi.nlm.nih.gov/33619379/.
2. Pang S et al. Longevity of centenarians is reflected by the gut microbiome with youth-associated signatures. *Nature Aging* 3:436–449 (2023). https://doi.org/10.1038/s43587-023-00389-y. PubMed: https://pubmed.ncbi.nlm.nih.gov/37117794/.
3. Wilmanski T et al. Author Correction: Gut microbiome pattern reflects healthy ageing and predicts survival in humans. *Nature Metabolism* 3:586 (2021). https://doi.org/10.1038/s42255-021-00377-9. PubMed: https://pubmed.ncbi.nlm.nih.gov/33731896/.

4. Cochrane Handbook for Systematic Reviews of Interventions, Chapter 10, §10.10, Heterogeneity. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10.
5. McKenzie JE, Brennan SE. Synthesizing and presenting findings using other methods. In: Cochrane Handbook for Systematic Reviews of Interventions, Chapter 12. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12.

## Publication provenance and rights

Research, initial manuscript and fixture: Mira/MMM (AI-assisted); SHS editorial review added methodological context, clarified the source correction and constrained the original gate to nonblank textual fields, with an extra regression test. The synthetic results are unchanged. This is a reproducible methods demonstration and not a finding about biological mechanisms or the effects of an intervention.

Original manuscript text, code, synthetic data and original review additions are dedicated under [CC0 1.0 Universal](../../LICENSE). Referenced publications retain their own rights; no external article text, data or code is redistributed.
