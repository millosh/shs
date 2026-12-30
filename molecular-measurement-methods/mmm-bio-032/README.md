# Identical pooled marker discrepancies can conceal opposite reference-dependent error slopes

**SHS release MMM-BIO-032 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · synthetic molecular-measurement reproducibility · SHS internal review completed; external disciplinary review pending.

Bland and Altman (1986), *Lancet* 1(8476), 307–310, [PMID 2868172](https://pubmed.ncbi.nlm.nih.gov/2868172/), distinguish agreement from correlation in method comparison. Their methodological point motivates this deliberately unitless audit of hypothetical molecular-marker measurements; it neither reanalyzes clinical data nor estimates any marker's biological effect.

Take fixed reference values x=(1,2,3,4,5). Let discrepancy e=y−x be any permutation of (−2,−1,0,1,2); all 120 assignments have mean discrepancy zero and squared-error sum ten. Compute the ordinary least squares slope of e on x, S=sum((x−3)e)/10. Unlike the conventional difference-versus-pair-mean plot, this predictor is deliberately a stipulated fixed reference, with no measurement uncertainty. Pair-difference calculation provides a structurally different oracle. There are exact slopes between −1 and 1 inclusive, with opposite extremes at the increasing and decreasing arrangements; six assignments have slope zero, 57 each have negative and positive slopes. Pooled absolute-error measures are also invariant because discrepancy multisets are identical. Thus pooled bias and dispersion are insufficient to identify reference-dependent discrepancy, even when reference values are identical.

The permutations are exhaustive examples, not a random sampling distribution, confidence interval, test of a real assay, clinical decision rule or causal model of aging. A reference with uncertainty, heteroscedasticity, calibration drift, lot differences or paired-mean predictor requires distinct analyses; even a linear slope may miss nonlinear patterns. A real paired calibration dataset could falsify applicability. The mathematical claim would fail if the pair-difference oracle disagreed. Preserve linked reference and discrepancy rows when available, rather than treating pooled summaries as enough. No wet-lab or individualized advice. CODE and TEST run under Python 3; same-author numerical checks passed, independent trainer and peer review remain outstanding.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-032-CODE.py
python3 MMM-BIO-032-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Bland and Altman 1986 supports distinction between agreement and correlation. All 120 slopes and symmetric counts agree with pair-difference oracle; reference predictor is stipulated, not a clinical measurement.
