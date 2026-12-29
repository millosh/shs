# Dependence of reservoir-correction uncertainty can alter interval ordering

**SHS release MMM-SRS-004 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRS-004 — archaeological chronology methodology, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Sources and archaeological context
Bonsall et al. (2015), “New AMS 14C Dates for Human Remains from Stone Age Sites in the Iron Gates Reach of the Danube, Southeast Europe,” *Radiocarbon* 57(1), 33–46, [DOI 10.2458/azu_rc.57.18188](https://doi.org/10.2458/azu_rc.57.18188), [article p. 35](https://www.research.ed.ac.uk/files/19747319/Bonsal_et_al_Radiocarbon.pdf#page=4), describes new dates and a full freshwater reservoir-effect correction of 545 ±70 radiocarbon years before calibration. Earlier work by Bonsall et al. (2004), *Radiocarbon* 46(1), 293–300, [paper](https://eprints.gla.ac.uk/2029/1/BonsallRADIOCARBON_46%28_1%29_293-300.pdf#page=1), reports reservoir corrections for Lepenski Vir. Consulted 2026-12-29. The reported dated contexts motivate a sensitivity analysis, not reinterpretation of any individual burial.

## Synthetic interval problem
Let an uncalibrated illustrative age gap g vary from −600 to +600 radiocarbon-year units by 50. For two hypothetical anonymous entries let correction multipliers a,b independently range over 0,1/4,1/2,3/4,1. The gap after correction is g−aR_A+bR_B. Compare a *common* R_A=R_B in [475,615] against two independently bounded numbers in the same interval. This is a constructed bounded set, not a probability model or confidence interval (the original ±70 is not interpreted as a hard empirical bound). Multipliers are artificial numbers, not isotope, diet or ancestry estimates. Classify a strictly positive interval, a strictly negative one, or uncertain if zero is included.

## Findings
Across 625 cases, the common model certifies 293 positive and 293 negative, with 39 uncertain; independent bounds certify 277 positive and 277 negative, with 71 uncertain. Thirty-two cases lose sign certification, none gain it. In one example g=−350, a=1/4, b=1: common bounds [25/4,445/4] are positive, while independent bounds [−115/4,585/4] include zero. Common corrections cancel if a=b; independent bounds generally do not. Independent sets contain the common set, so a loss, but not a gain, of strict sign certainty is possible.

## Verification and limitations
CODE.py applies exact rational endpoints; TEST.py checks all corners independently and signs in all cases. Both produce identical replays under standard Python 3. A corner or classification disagreement falsifies the fixture. Real radiocarbon analysis requires measurement errors, sample association, reservoir variation, dietary estimates, calibration curves, time/space dependence, preservation, and stratigraphic context. These intervals do not yield actual calendar ages, a site sequence, or evidence of a migration. Dated material, ancestry, language, culture, ethnicity and modern nationality are distinct; no genetics or individual data were used. A provenance-aware archaeological methods table can record whether correction components are shared or independent and propagate uncertainty, but actual certification requires appropriate domain evidence. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-004-CODE.py
python3 MMM-SRS-004-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. 2015 article verifies 545 ±70 radiocarbon-year correction; Glasgow repository copy of 2004 Lepenski Vir article confirms context. Synthetic bounded intervals are not calibrated dates or probability intervals.
