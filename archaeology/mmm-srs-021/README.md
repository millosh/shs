# Detection-ratio thresholds for observed Late Neolithic site densities in Braničevo

**SHS release MMM-SRS-021 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · archaeological sensitivity note

## Source and context
Miroslav Marić (2021), *Belovode: landscape and settlement perspectives*, chapter 8 in Radivojević et al. eds., *The Rise of Metallurgy in Eurasia*, Archaeopress, Table 2, p.88. https://www.archaeopress.com/Archaeopress/download/9781803270425 (Table 2). The source compares known Late Neolithic sites and modern soil coverage and explicitly warns that less-accessible cambisol terrain may bias detection. Use only the public aggregate values: fluvisols 11 sites/25.6% area; cambisols 9/55.0%; phaeozem 4/7.0%. The three classes do not exhaust all soils; no missing classes imputed.

## Model
Observed density d=n/A, sites per regional area percentage point. In a hypothetical multiplicative observation model with constant within-class positive detection fraction p≤1, d/p is a sensitivity-adjusted density, not an estimate unless p is known. For two observed densities d_h>d_l, equal adjusted densities occur exactly at p_h/p_l=d_h/d_l; larger relative detection of the observed higher category reverses its order. Compute exact rational thresholds and conditional rounding sensitivity treating each displayed area as within ±0.05 percentage point. This is an assumed bound, not a measured mapping error. Independent algebra checks tie and both sides plus all corner values.

## Results
Computed d are 0.4296875, 0.1636364 and 0.5714286 respectively. Fluvisol/cambisol tie ratio 3025/1152≈2.626 (conditional area interval 2.618–2.633); phaeozem/fluvisol 512/385≈1.330 (1.318–1.342); phaeozem/cambisol 220/63≈3.492 (3.464–3.520). Thus the observed density ordering can reverse under different unknown detectabilities; no actual detectability is inferred. The source's displayed rounded density 0.429 is not treated as an exact input. This sensitivity calculation operationalizes the source's explicitly stated limitation without replacing its archaeological interpretation.

## Alternatives, assumptions and falsifier
Modern soil categories may not map directly to ancient environments. Survey effort, preservation, chronological overlap, site definition, landscape change or clustering may invalidate the simplistic correction. A detection model based on independent survey coverage and dated contexts would be necessary before estimating settlement preference; ratios alone are not causal evidence of agriculture or population distribution. No ethnicity, ancestry, language, nationality, human genetic inference or site targeting is made. Corrected source counts/coverage or different independently derived tie algebra would falsify the calculated thresholds. No excavation or action requested. Code and tests reproduce the formal calculation.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-021-CODE.py
python3 MMM-SRS-021-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original chapter confirms fluvisol 11/25.6, cambisol 9/55, phaeozem 4/7, and warns about differential detection. Exact tie thresholds agree; no actual detection model fitted or site inference.
