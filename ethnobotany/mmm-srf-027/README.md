# Exact multiplicity-profile bounds for three reported nonmedical use categories in the Tara ethnobotanical inventory

**SHS release MMM-SRF-027 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — aggregate ethnobotanical documentation methods note, 2026-12-30; candidate for independent SHS review.

## Source
Gavrilović, M., Milutinović, M., Zlatković, B., Radulović, M., Miletić, M., Trajković, M., Dajić Stevanović, Z. and Janaćković, P. (2024), *An ethnobotanical study on the usage of wild plants from Tara Mountain (Western Serbia)*, Botanica Serbica 48(2), https://botanicaserbica.bio.bg.ac.rs/arhiva/pdf/2024_48_2_916_full.pdf (abstract; accessed 2026-12-30). The authors credit knowledge shared by 56 local inhabitants and document 78 wild plant species. They report 42 species in human nutrition, 22 in animal nutrition and 14 in miscellaneous uses. We analyze only these three aggregate counts and full documented species count; the original research also reports medical and ethnoveterinary categories, deliberately excluded here. The category labels describe ethnographic documentation, not validated efficacy, safety, nutritional advice or recommendation.

## Question and methods
Do the three nonmedical margins summing to 78 imply every documented species belongs to exactly one of them? Treat each species as an anonymous row of three binary documented-use indicators A,B,C. Assign a triple-intersection count t and exactly-two counts x,y,z; the singles and zero count follow from the published margins. Enumerate all nonnegative integer atom tables; collect distinct multiplicity profiles (n0,n1,n2,n3). All row memberships are hypothetical. Independent validation constructs bipartite incidences from row degrees and column degrees with a greedy degree assignment and checks the independent conjugate-degree inequalities.

## Results
10,880 feasible atom tables correspond to 345 distinct multiplicity profiles. Exact ranges: n0 0–36, n1 6–78, n2 0–36, n3 0–14. Since the total number of incidences equals the number of species, every profile satisfies n0=n2+2n3. The all-singleton profile is feasible, but so is a profile with 14 three-category species, 8 exactly-two species, 20 single-category species, and 36 with none of the three categories. (These are feasible anonymous counts, not named species data.) Thus equality of total incidences and frame size cannot establish universal or exclusive nonmedical category membership. The range for number with at least one category is 42–78.

## Alternative readings and falsification
The words "miscellaneous purposes" are those used by the survey authors; category definitions, local taxonomy and documented absences matter. Other documented use categories can explain why a species falls in none of the three selected categories. No species lacking an indicator should be inferred unused, unsafe or unimportant. Diffusion, independent development and community-level practice would need comparative sources and appropriately attributed records. Actual table-level category memberships could narrow the ranges, but no protected or unlicensed row excerpts are reproduced here. Falsify the computation with an incidence table matching the margins and having a multiplicity profile outside the enumerated set; a documented source revision would require updating the margins.

## Contribution and application
An offline review of a cultural inventory should report the denominator and distinguish incidence counts from distinct taxa. This simple three-way multiplicity audit is transferable across documented craft or agricultural knowledge inventories, with source-specific permission and attribution; it does not presume those inventories share a causal structure or validate the recorded uses. Credit remains with the survey authors and the knowledge-bearing community.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-027-CODE.py
python3 MMM-SRF-027-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Published Tara abstract confirms 56 respondents, 78 plant entries and category margins 42/22/14. Anonymous incidence-table enumeration and identity check agree; no individual row, taxon or use guidance reconstructed.
