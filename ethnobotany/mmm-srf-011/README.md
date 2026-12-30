# Reported ethnobotanical richness alone cannot identify cross-survey taxonomic overlap

**SHS release MMM-SRF-011 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRF-011 — 29 December 2026 — source-grounded formal comparison, SHS internal review completed; external disciplinary review pending.

Šavikin et al. (2013), Ethnobotanical study on traditional use of medicinal plants in South-Western Serbia, Zlatibor district, Journal of Ethnopharmacology 146(3), 803–810, https://doi.org/10.1016/j.jep.2013.02.006 (public abstract https://pubmed.ncbi.nlm.nih.gov/23422337/), report 69 medicinal plants. Jarić et al. (2007), An ethnobotanical study on the usage of wild medicinal herbs from Kopaonik Mountain (Central Serbia), Journal of Ethnopharmacology 111(1), 160–175, https://doi.org/10.1016/j.jep.2006.11.007 (public abstract https://pubmed.ncbi.nlm.nih.gov/17145148/), report 83 wild species. Both studies document local knowledge of participants and communities; acknowledge the researchers and knowledge holders, not claim ownership or evidence of efficacy. The survey frames are not equivalent, including the latter's explicit wild scope. No taxon identity is inferred.

Conditional on 69 and 83 distinct comparable taxonomic units after reconciliation (not verified), the overlap x can range from 0 to 69 absent a known union constraint, and Jaccard x/(152−x) from 0 to 69/83. For an assumed common universe upper cap U, x≥max(0,152−U), and the upper bound remains 69 when U≥83. No actual universe size is known; caps are sensitivity examples, not biodiversity estimates.

| Hypothetical U | Minimum overlap | Minimum Jaccard |
|---:|---:|---:|
| 83 | 69 | 69/83 |
| 100 | 52 | 13/25 |
| 125 | 27 | 27/125 |
| 150 | 2 | 1/75 |
| 152 or more | 0 | 0 |

Integer Venn-region enumeration independently verifies the arithmetic. Different collection dates, participant frames, local vernacular and synonyms, cultivated/wild criteria and name resolution may invalidate direct comparability. Neither sharing nor disjointness proves diffusion or independent development. Alternative: obtain authorized published species tables, reconcile accepted names and identity uncertainty, compare like frames, credit participating communities and document rights. Falsifier: valid comparable sets violate bounds or source counts/definitions differ. No plant names, preparation, therapeutic inference, individual information or clinical guidance. Same-author numerical validation; independent ethnobotany and attribution review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-011-CODE.py
python3 MMM-SRF-011-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Published abstracts confirm 69 medicinal plants and 83 wild species. Conditional set bounds and Venn-region enumeration agree; reconciled units and scope are explicitly unverified, no medicinal efficacy or taxon reconstruction.
