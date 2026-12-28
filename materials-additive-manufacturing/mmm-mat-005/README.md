# Serial versus common-datum dimensional errors in a miniature modular layout: exact modeled bounds

**SHS release MMM-MAT-005 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAT-005 | Materials / accessible additive manufacturing / miniaturization | 2026-12-27 | Formal design-methods SHS-reviewed research note, no physical print or expert review.

## Abstract

A miniature layout whose endpoint depends on a series of independent manufactured intervals may accumulate dimensional error. Referencing two endpoints to a common coordinate datum changes the error model rather than automatically improving manufacturing accuracy. In a one-dimensional synthetic example of eight nominal 2 mm intervals, each stipulated to have ±0.1 mm error, the serial worst-case bound is ±0.8 mm, versus ±0.2 mm for two independently bounded endpoint positions. The difference is conditional on the datum-based design actually meeting its positional assumption. An exact sign-vector oracle verifies the bounds and illustrative two-point distributions. No printer, material specimen or measurements are involved.

## Background

Ameta et al. (2015) discuss geometric freedom and resulting challenges in communicating and maintaining dimensional accuracy in additive manufacturing (AM), including limitations of geometric dimensioning and tolerancing practice. A published engineering stack-up analysis (2014) compares worst-case and statistical tolerance allocation approaches. Our limited thought experiment applies established dimensional stack-up principles to a benign modular tabletop marker layout. We do not reproduce the cited engineering mechanisms, prescribe a manufacturing standard, or claim scientific novelty. This study is distinct from single-feature clearance: multiple interval dimensions may jointly determine a dimension of interest.

## Methods

Compare two idealized geometries of an ordinary non-load-bearing display layout:

- Serial position: the distance from first to last marker equals the sum of n nominal intervals L=2 mm plus n interval errors e_i, each bounded by |e_i|<=t.
- Common-datum position: nominal endpoints x_0=0 and x_n=nL are positioned against the same reference. Endpoint errors d_0,d_n each satisfy |d_i|<=t; the span error is d_n-d_0. We assume no intervening accumulated error enters the endpoint coordinates. This may require a layout or alignment reference not available in an actual assembly.

By the triangle inequality, worst-case absolute errors are nt and 2t, respectively, sharp when the relevant errors take extreme signs. Under an additional synthetic assumption of independent equiprobable ±t errors, the serial variance is nt², datum variance 2t². The modeled fraction satisfying |error|<=b is a finite binomial sum; it is not a measured yield or distribution. Choose t=0.1 mm, b=0.2 mm, n in {2,3,5,8}. All are stipulated geometry and acceptance criteria, not achieved consumer printer specifications.

## Results

| Intervals | Nominal span mm | Serial worst-case mm | Datum worst-case mm | Serial passing fraction | Datum passing fraction |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 0.2 | 0.2 | 1 | 1 |
| 3 | 6 | 0.3 | 0.2 | 3/4 | 1 |
| 5 | 10 | 0.5 | 0.2 | 5/8 | 1 |
| 8 | 16 | 0.8 | 0.2 | 91/128 | 1 |

The increasing worst-case bound does not imply a monotonic passing fraction: the discrete lattice has odd/even effects. For eight intervals, variance is 0.08 mm² versus 0.02 mm². The common-datum result is not a guarantee that two manufactured endpoints will achieve the stipulated tolerance. Exhaustive sign vectors independently verify 48 grid comparisons across tolerance and acceptance values (two calculations each); a same-offset cancellation example further distinguishes a common additive position offset from accumulated interval bias. All three test groups pass.

## Interpretation, feasibility and falsifier

The usable result is a zero-additional-cost preliminary geometry check, not a recommendation to produce a fitting assembly. A design requiring serial interlocking segments, gap closure, contact pressure, warping or angular alignment may not realize the common-datum assumptions. Correlated print errors, spatial distortion, shrinkage, thermoplastic behavior, reference drift, inspection uncertainty and systematic scaling invalidate the ideal statistical model. A common additive coordinate offset cancels from a span only if both endpoints share that offset; scale errors need not cancel. The dimensional choice may trade one error source for another. Actual feature resolution, orientation, time, material and energy depend on printer, material and geometry. Material-extrusion desktop fabrication is mature for many benign parts, but this is not research-grade micro/nanofabrication.

| Resource | Near-term assumption |
|---|---|
| Computational | Existing computer and Python 3; no additional package or cost; script and tests run in seconds. |
| Optional design resource | Existing/free 2-D drawing or CAD; conceptual display-marker comparison only, no device file or printer requirement. |
| Material/equipment | No material consumed, no printer or measuring instrument assumed. If independently available, a benign ordinary thermoplastic coupon and suitable dimensional measurement instrument could later inform the model; material type, amounts, machine availability, instrument uncertainty and cost are unknown. |
| Scale/tolerance | Nominal 2 mm interval, 4–16 mm span, hypothetical ±0.1 mm local bounds and ±0.2 mm target span. Minimum realizable useful feature size and actual tolerance are unknown; no physical print validated. |
| Alternative | Free geometric drawing, paper layout or simulation; no purchases or machine control. Future physical time/incremental cost unknown. |

Falsifier: any in-scope enumerated sign vector exceeds the analytical bound or contradicts the distribution; for physical transfer, independently obtained positional measurements exceeding the assumed endpoint tolerance, or a reference layout incapable of maintaining it, invalidate the premise. No structural, electrical, medical, pressure, load-bearing or safety-critical application.

## Reproducibility and references

Python 3 standard library, exact Fraction arithmetic, finite combinations and independent sign enumeration. RESULTS.json replay is identical; algorithmic verification is not expert metrology review.

- Ameta, G., Witherell, P., Lipman, R. R., Moylan, S. P. (2015). Investigating the role of geometric dimensioning and tolerancing in additive manufacturing. NIST publication record and public abstract. https://www.nist.gov/publications/investigating-role-geometric-dimensioning-and-tolerancing-additive-manufacturing
- Design verification through tolerance stack up analysis of mechanical assembly and least cost tolerance allocation (2014). Procedia Materials Science 6, 284–295. https://doi.org/10.1016/j.mspro.2014.07.036 (public abstract, general stack-up distinction).
