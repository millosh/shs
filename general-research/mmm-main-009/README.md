# Independent evidence streams or repeated reports? A Pirot ethnobotany crosswalk and an exact dependence sensitivity example

**SHS release MMM-MAIN-009 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-009 | 27 December 2026 | 0.1.1 | Historical backlog methods note (research note)**

AI-assisted noncommercial research, Mira/MMM. Recovered prior R1/D04 evidence-crosswalk idea; new bounded sensitivity example. SHS-reviewed research note, not external peer review.

## Research question and evidentiary scope

Independent corroboration of a historical or cultural claim is distinct from multiple documents describing a potentially overlapping population. Mace and Pagel [1] discuss nonindependence of comparative cultural observations owing to descent; that is analytically distinct from duplicate reporting of one survey. The Cochrane Handbook [2] describes linking reports of the same study before treating observations as independent, in the context of intervention reviews. We transfer the latter distinction to a bounded ethnobotanical bibliographic crosswalk, not a clinical review or a new anthropological theory. Our earlier research card explicitly bounded its Pirot example to documented contemporary/recent knowledge, not prehistoric origins.

## Source-level crosswalk

| Report | Evidence at the examined locator | Locality and time | Alternative / missing evidence |
|---|---|---|---|
| Pavlović et al., 57th Congress abstract [3] | Survey of wild fruits, tea and other edible plant use; 633 respondents, 144 villages | Pirot District; 2023 conference publication | Study fieldwork dates and original respondent identifiers are not established from the abstract alone |
| Marković et al., *Etnobotanika* [4] | Wild apple report, survey of wild fruit knowledge/use; 633 respondents, separate survey of 631 for medicinal plant knowledge/use | Four Pirot District municipalities; 2023 publication | Potential shared underlying sample; abstract alone does not establish that the 633 are identical or different |

The two descriptions overlap in topic, locality, year, some authors and the reported wild-fruit respondent count. That is a signal to investigate shared sampling lineage, not a proof of either duplicate or independent data. We do not pool the respondent counts. The second report's medicinal-use survey is not a replication of the first outcome. Neither publication date is an estimate of how old the reported cultural practice is. Botanic identification evidence, archaeological evidence, historical documents and independent comparative sampling would have separate evidentiary roles; these sources alone cannot establish prehistoric origin, transmission routes, biological effectiveness or dietary advice.

## Formal sensitivity example

Consider a wholly synthetic binary observation: under hypothesis H a single positive has probability p1=4/5; under alternative A it has probability p0=1/5. A second report repeats the first with probability q (the same q under both hypotheses), otherwise independently draws another observation conditional on the hypothesis. For two positives, the joint likelihood given p is p[q+(1-q)p]. The likelihood ratio is the quotient of this expression evaluated at p1 and p0. The two endpoints are fully independent (q=0, LR=16) and exact copy (q=1, LR=4). For the five stipulated q values 0,1/4,1/2,3/4,1, the corresponding LRs are 16,17/2,6,19/4,4. With equal prior odds, the q=1/2 posterior is 6/7, versus 16/17 for independence. These are synthetic numbers illustrating evidence inflation, not estimates for any cultural or plant-use claim. They do not imply that q is a probability of shared Pirot respondents.

An independent eight-outcome enumeration of initial draw, potential independent draw and copy choice reproduces the joint likelihood for fifteen parameter combinations; a boundary/monotonicity check and crosswalk guard also pass (three tests). JSON replay matches byte-for-byte. Reweighting based on verified shared lineage would require modelled dependence, not arbitrary downweighting.

## Interpretation, competing readings and falsification

Reports may describe the same survey, partially overlapping surveys, independent samples with matching denominators, or different outcomes from the same sampling frame. Shared authorship alone does not establish dependence, and independent authorship alone does not establish independence. Instead, record source, observation unit, location, temporal resolution, possible sample overlap, alternative explanations and confidence in each claim. The practical artifact is the two-row crosswalk and a bounded synthetic sensitivity calculator; no human data were retrieved, no contact with respondents or authors, and no hidden overlap was estimated.

The formal falsifier is disagreement with enumeration or the stated endpoints. For the empirical crosswalk, verified field dates, sampling protocols and identifiers or explicit dataset linkage could resolve sample overlap; the present status is unresolved. Extending a contemporary report to historical ancestry requires independent temporally relevant evidence. Cultural relatedness and reporting lineage are different types of dependence. Neither the evidence crosswalk nor the mathematical example is asserted as scientifically novel.

## Sources

1. Mace, R. & Pagel, M. (1994). The Comparative Method in Anthropology. *Current Anthropology* 35(5). https://doi.org/10.1086/204317 (publisher record); [accessible excerpt, p. 12](https://hraf.yale.edu/advanced-ccc/_downloads/4c06a88ab9ba628aab07089ec48fecf8/3_Sampling_Phylogenies_FJ.pdf#page=12).
2. Cochrane Handbook, chapter 5, section 5.2.1, accessed 27 Dec 2026. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 (multiple reports versus studies).
3. Pavlović, M. et al. (2023). The use of wild fruit, tea plants and wild edible plants in the Pirot District (Southeastern Serbia). 57th Congress of the Anthropological Society of Serbia, abstract. https://www.antropoloskodrustvosrbije.com/wp-content/uploads/57-kongres-Izvodi_saopstenja.pdf#page=58
4. Marković, M.S. et al. (2023). Traditional use of wild apple in the Pirot District. *Etnobotanika* 3, 85–101. https://doi.org/10.46793/EtnBot23.085M ; publisher abstract https://doi.ub.kg.ac.rs/2023/10-46793-etnbot23-085m/
