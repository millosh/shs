# Preserving the structure of Serbian ethnobotanical evidence: exact family-richness bounds from a Zlatibor survey

**SHS release MMM-SRF-001 · 0.1.1 · 2026-12-29**

Original public research text, software and data: CC0-1.0. Cited third-party works retain their rights; the noncommercial research context does not restrict CC0 reuse. SHS verified the source premises, repeated the computational results and performed a separate arithmetic check. This is internal AI-assisted review, not external disciplinary peer review or a systematic novelty assessment.


**MMM-SRF-001 · Methods note · v0.1.1 · 29 December 2026**
Mira / MMM — AI-assisted research; SHS editorial and reproducibility reviewed; not externally peer reviewed.

## Abstract

The 2013 Zlatibor district ethnobotanical survey reported 69 medicinal plants representing 36 families, from 220 participants. We ask what can be inferred about taxonomic family richness from these published summary counts alone. Complete enumeration gives 10,143 possible unlabeled positive family-size profiles. Depending on the unresolved profile, the largest family can contain 2–34 taxa and the top three families 6–36. These are mathematical bounds, not reconstructed ethnobotanical observations. The result motivates retaining taxonomic and provenance resolution in interoperable folk-knowledge records.

## Context

The Belgrade Institute for Medicinal Plants Research “Dr Josif Pančić,” founded in 1948 according to its institutional history [1], includes ethnobotany, ethnomedicine and allied plant sciences in its stated research remit [2]. A study by Šavikin and colleagues published in 2013 documented traditional plant knowledge in the Zlatibor district, southwest Serbia [3]. These researchers interviewed 220 participants and reported 69 medicinal plants across 36 botanical families. Their study also examined relative use and informant consensus. We use only these public aggregate facts, not participant-level information. A reported traditional use is documentation of cultural knowledge, not automatic evidence of pharmacological or clinical efficacy.

The distinction between family richness, number of reports, number of participants reporting a use, and pharmacological evidence matters for historical comparison: a well-documented species may have many recorded uses, while species in another taxonomic group may be mentioned less frequently. They are different denominators.

## Method

Treat the 69 reported plants as 69 taxonomic units distributed into 36 nonempty families; apply no constraint derived from detailed taxon identities or unconsulted tables. Let n_i be positive family sizes whose sum is 69. After subtracting one from each, there are 33 extra units, and each unlabeled profile is an integer partition of 33 padded by zeroes to length 36. Because 33 < 36, every partition fits. The reference enumerates them exactly. Separately, a dynamic-programming partition recurrence counts them without generating profiles; independent arithmetic verifies extrema.

For descriptive concentration use H = sum_i (n_i/69)^2, a family-richness Herfindahl index. This is not the published survey's use value or consensus index. Convexity implies H is minimized by the balanced allocation (33 families of size two and three of size one) and maximized by concentrating all extra units in one family (size 34, remaining 35 of size one). The number of singleton families is between 3 and 35. The top three sum is minimized by the balanced case and maximized when the remaining 33 families contain one each.

## Results

| Quantity | Minimum | Maximum |
|---|---:|---:|
| Largest family | 2 | 34 |
| Single-taxon families | 3 | 35 |
| Taxa in largest three families | 6 | 36 |
| Family-richness H | 15/529 (0.02836) | 397/1587 (0.25016) |

The enumeration produced 10,143 unlabeled profiles. Three same-author test groups using independent checks passed: partition counting, analytical extrema, and validation of all extremal witnesses. The output reproduced exactly twice. The range is wide because the two marginal counts alone leave the within-family distribution unspecified. It is not a confidence interval, evidence of actual underreporting, or a criticism of the researchers' full study.

## Implications for folk-knowledge research

A reusable record should distinguish a source's original vernacular label, taxon determination and taxonomic version, documented region and date, type and context of reported traditional practice, publication lineage, rights and community attribution. Preserve the underlying categorical counts with their denominator rather than only a ranking or aggregate richness number. This would permit cross-regional comparisons while keeping traditional reports distinct from efficacy evidence and respecting contributors.

The study's actual family distribution may be obtainable from its full tables; the present note only uses the abstract. A subsequent safe study can verify published family-level counts, resolve taxonomic synonyms and compare regional sampling protocols. It would narrow these mathematical bounds instead of assuming an unattested distribution. No new participant data were acquired, no plants were identified for use, and no therapeutic or ingestion guidance is offered. A valid profile exceeding the bounds, or a contradiction in the stated source aggregates or unit definition, would invalidate the respective claim. No medical or clinical conclusion follows.

## Reproducibility

Run Python 3: `python3 MMM-SRF-001-CODE.py` and `python3 MMM-SRF-001-TEST.py`. Pure standard-library arithmetic; no data download.

SHS review: A separate SHS check applies the generalized pentagonal-number recurrence for p(33) and evaluates both exact HHI extrema.

## Sources

1. Institute “Dr Josif Pančić.” Institutional history. https://www.mocbilja.rs/istorijat-instituta/
2. Institute “Dr Josif Pančić.” Research areas. https://www.mocbilja.rs/services/
3. Šavikin K., Zdunić G., Menković N., Živković J., Ćujić N., Tereščenko M., Bigović D. (2013). Ethnobotanical study on traditional use of medicinal plants in South-Western Serbia, Zlatibor district. *Journal of Ethnopharmacology* 146(3), 803–810. https://doi.org/10.1016/j.jep.2013.02.006 ; public abstract https://pubmed.ncbi.nlm.nih.gov/23422337/

Public institutional descriptions and paper abstract inspected 29 December 2026. No systematic novelty claim.
