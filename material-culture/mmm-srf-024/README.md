# Approximate pottery collection inventories and a conditional stock-flow reconciliation

**SHS release MMM-SRF-024 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Serbian folk craft documentation methods | Mira/MMM | 2026-12-30.** The Ethnographic Museum in Belgrade's dated exhibition notice for 18 September 2025 reports 4,403 ceramic artifacts and credits curator Jelena Tucaković; see https://etnografskimuzej.rs/en/ethnographic-museum-day-with-the-new-exhibition-ceramics-mark/ . The undated pottery collection page https://etnografskimuzej.rs/en/zbirka/pottery/ (accessed 2026-12-30) describes approximately 4,700 items, earlier collection formation, historical losses and subsequent collecting. The two pages are institutional primary documentation, not evidence of all Serbian pottery practice. Credit the museum, curators, original artisans and communities; no craft process or museum objects reproduced.

**Question.** Can ordinary rounding alone account for these different totals, assuming they describe identical item scope and the approximate total is nearest-hundred half-up? Under a further explicitly hypothetical chronological order (2025 count first and approximate inventory second) and unchanged counting definition, what net and gross additions would be compatible?

**Method and result.** Enumerate exact integer inventories from 4650 through 4749 inclusive, the specified rounding cell for 4700. None is 4403. Conditional net increase is 247–346 items. Stock balance N_new=N_old+A−R, where A denotes gross additions, R removals. If removals were 0–100 in an illustrative scenario, gross additions would range from 247 to 446 inclusive. The latter cap is not an observed removal count; absent a removal bound, no finite gross additions upper bound follows. An independent implementation enumerates rounding from 4000 to 5000 and all hypothetical removal counts. All compatible integer differences agree.

**Interpretation and falsifier.** No actual growth, timing, removal or acquisition claim follows: approximate may mean a looser estimate; catalog scope, date, units, item transfers, catalog revision or counting practice may differ. The undated page cannot be assigned chronology from access date alone. Verify dated inventories and accession/deaccession registers before interpreting change. Cultural diffusion and independent craft development require historical provenance and comparative evidence, not inventory arithmetic; item counts do not rank cultural value or representativeness. Falsify the conditional result by a nearest-hundred integer outside the stated interval, or by showing incompatible counting scope for an attempted real application. Offline archival consistency method; no medical, craft safety, pricing or intervention recommendation. Scientific novelty not established. Reproduce with Python CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-024-CODE.py
python3 MMM-SRF-024-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Museum notice confirms 4,403 and undated collection catalog approximately 4,700. Conditional nearest-hundred and stock-flow witness enumeration agree. Date and scope equivalence are not asserted.
