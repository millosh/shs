# Register counts and within-group landrace shares describe different aspects of Serbian agricultural heritage

**SHS release MMM-SRF-021 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · documentary aggregate methods note

## Source
S. Terzić, A. Tabaković and M. Savić Ivanov (2022), *Inclusion of most appropriate crop wild relative populations and sites from Serbia in European In situ Network*, Ratar. Povrt. 59(3):76–85, doi:10.5937/ratpov59-40613, Table 1 p.79, https://scindeks-clanci.ceon.rs/data/pdf/1821-3944/2022/1821-39442203076T.pdf#page=4 . The authors explicitly distinguish conservation contexts, and note incomplete coverage of old and local varieties. The table concerns a national variety list, not a farmer census. Its vintage is the documented publication, not a verified current register.

## Method
Transcribe only the five aggregate numerical rows, with columns species in group, domestic cultivars, foreign cultivars, registered landraces, all registered. Check every additive registration subtotal and each printed total. Compute landrace shares among registered entries, entries per listed species (not per-species distribution), pooled and equally weighted group shares. Compare all group pairs by exact integer cross-products for rank reversal.

## Result
Verified totals 193 listed species, 1622 domestic and 2147 foreign cultivar entries, 1201 landrace entries, 4970 registrations. Shares for cereals/maize, industrial, forage, vegetables, fruit/grape are respectively 0.56%, 5.23%, 22.54%, 22.10%, 60.54%. Pooled 24.16%, equal-group 22.19%. One of ten group pairs reverses: vegetables have 352 recorded landraces versus forage 39, but 352/1593 < 39/173. These are different descriptive estimands; neither is a measure of the amount of vernacular knowledge. Per-listed-species ratios in the results are counts divided by group species lists, not rates of conservation or biological richness.

## Interpretation and safeguards
Register design, eligibility, historical access and custodianship can explain differences. Farming communities and custodians retain credit for practices; a national listing is neither a practitioner count nor evidence of diffusion/independent development, genetic diversity, traditional use, acreage, efficacy or genetic superiority. No identifiable farmer data, plant handling or medical recommendations. A corrected source table or registration-scope change would invalidate this numerical reconstruction. This is a documentary aid for attribution-sensitive conservation history, not a conservation action or policy recommendation; a future comparative inventory would require comparable registers and independently verified community/source rights. Reproducible Python and independent arithmetic check supplied.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-021-CODE.py
python3 MMM-SRF-021-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Terzić et al. Table 1 confirms every five-category row and total; count and share reversal and pooled/mean calculations agree. Register entries are not genetic-diversity observations.
