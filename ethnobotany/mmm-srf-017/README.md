# Bounds on repeated cross-survey documentation from four Pčinja ethnobotanical overlap margins

**SHS release MMM-SRF-017 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · ethnobotanical documentation methods · SHS internal review completed; external disciplinary review pending.

Živković et al. (2020), "Traditional Use of Medicinal Plants in South-Eastern Serbia (Pčinja District)," Frontiers in Pharmacology 11:1020, [DOI 10.3389/fphar.2020.01020](https://doi.org/10.3389/fphar.2020.01020), Table 4, reports four comparison studies with counts 69,83,128,45 and percentages shared with Pčinja 68.12,48.19,39.06,40.00 respectively. Credit participant communities and investigators, including the Institute for Medicinal Plant Research “Dr Josif Pančić.” These are public study-level facts, not medicinal efficacy or advice. The paper gives 86 Pčinja plants in abstract/Table 4 but 85 in the results paragraph; both candidate universes are tested without choosing a correction. No taxa, uses, preparations or personal data are reproduced.

Assume ordinary nearest-hundredth percentage rounding and each comparison count corresponds to a distinct resolved taxonomic set. The only compatible intersection counts are 47,40,50,18, totaling 155 overlap memberships in the Pčinja universe. What can be said about Pčinja taxa appearing in at least two comparator lists if actual intersections across those lists are unknown? For N=85 and 86 separately, enumerate incidence-degree histograms n0..n4 satisfying sum n=N and sum j*n_j=155. Feasibility with given four column sums follows the Gale–Ryser inequalities sum of k largest columns ≤sum min(k,j)n_j (k=1..4). Independently bound q repeated items with capacity sum min(q,c_i)+(N−q)≥155 and 2q≤155; construct endpoint matrices via greedy bipartite degrees.

Both universe assumptions yield the sharp range 26–77 repeatedly documented units; every integer in this range occurs in the finite incidence model. This is a bound on candidate set identities, not evidence of the actual overlap, independent cultural invention, diffusion or clinical validity. Repeated documentation can reflect shared flora, interaction, related methods or reporting. Time, geographic comparability, naming/synonym reconciliation and actual published taxonomic definitions require qualified review; a corrected count or actual intersections can narrow or invalidate the model. A documentary workflow can retain cross-survey identity matrices while protecting participants and attribution. No medical advice. Same-author exact mathematical checks, external ethnobotanical and rights review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-017-CODE.py
python3 MMM-SRF-017-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Published Table 4 gives the four overlap counts 47,40,50,18; the publication states 85 versus 86 species in different passages. Exact degree-count bounds under both frames agree; no overlap microdata reconstructed.
