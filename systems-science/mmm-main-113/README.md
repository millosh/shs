# Fixed second moments of paired components can conceal a high-output tail

**SHS release MMM-MAIN-113 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAIN-113 — 29 December 2026 — abstract methodological note, SHS internal review completed; external disciplinary review pending.

Goaillard, Taylor, Schulz and Marder (2009), Functional consequences of animal-to-animal variation in circuit parameters, Nature Neuroscience, https://doi.org/10.1038/nn.2404 and public abstract https://pubmed.ncbi.nlm.nih.gov/19838180/, report joint measurements and correlations among varying physiological and functional attributes. Their work motivates the need to retain multiple measurements jointly. This note is a generic numerical counterexample, not a replication, biological mechanism, functional prediction or model of a circuit.

Let A=(0,1,2,3) and B range over all 24 permutations of those four abstract numbers. Define the constructed scalar output T_i=A_i+B_i. Margins, means, and individual variances are fixed. Group by cross-product C=sum A_i B_i; this also fixes covariance and sum of squared T_i, so the mean and variance of T are fixed within each class. Count outputs at least 5.

There are 11 cross-product classes and three in which tail count varies. For C=7, B=(1,3,2,0) yields T=(1,4,4,3), zero entries ≥5, while B=(2,1,3,0) yields T=(2,2,5,3), one entry ≥5. Both output means are 3 and second-moment sums 42. A second enumeration generates every distinct-index tuple, derives C from output squares, and checks tail counts and witnesses. The threshold and component values are arbitrary integer labels, not physiological quantities.

A joint parametric distribution, additional dependence constraints or change in scalar output could remove ambiguity; these are possible readings, not claims about biological regulation. Equal covariance cannot identify a finite threshold tail absent such assumptions. Falsifier: exact enumeration contradicts the class counts or a witness does not share moments. Potential use is to qualify offline abstract summary-based reasoning; no organism data, wet-lab, intervention, or optimization of biological function. Same-author alternate arithmetic check; external disciplinary review pending. No claim of scientific priority.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-113-CODE.py
python3 MMM-MAIN-113-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Goaillard et al. 2009 supports joint variation/correlation context. All 24 permutations and three ambiguous classes agree with alternate enumeration and equal moments. No circuit or biological prediction.
