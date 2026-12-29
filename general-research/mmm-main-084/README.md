# Equal transit depth and total duration do not identify a straight-chord transit geometry

**SHS release MMM-MAIN-084 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Astronomy methods note — 2026-12-29.** Exact ideal geometry, no measured planetary system.

## Source and interpretation
Joshua N. Winn (2010), [Transits and Occultations](https://arxiv.org/abs/1001.2010), reviews eclipsing geometry and information in transit light curves. The [Charles University lecture on obtainable parameters](https://astro.mff.cuni.cz/vyuka/AST021/2015-2016/Kabath-2.pdf) illustrates depth, durations and impact parameter. We construct a finite illustration of why two summaries alone cannot establish full geometry. This is not a novel inference theorem or fit to data.

## Model
Normalize stellar radius to one; assume an opaque circular occultor of radius ratio k, uniformly bright stellar disk, constant straight sky-projected speed v over transit, and non-grazing impact b with 0≤b<1−k. Ignore limb darkening, dilution, orbital acceleration, finite exposure and noise. Center separation squared at time t from midtransit is b²+v²t². First/fourth contacts occur at separation 1+k; second/third at 1−k. Hence squared total duration T14²=4[(1+k)²−b²]/v², depth δ=k², and squared flat-to-total ratio q=T23²/T14²=[(1−k)²−b²]/[(1+k)²−b²].

For k=1/10,1/5,1/4, choose b² from {0,1/16,1/4,9/25,1/2}; define v²=(1+k)²−b² so T14=2 in arbitrary time units. All 15 cases remain non-grazing. Exact rational outputs avoid numerical timing errors. Independent residual check substitutes both contacts into the distance equation and inverts their difference: v²=16k/[T14²(1−q)], then b²=(1+k)²−v²T14²/4.

## Result
Three depth-duration classes contain five distinct q values each. For k=1/5, δ=1/25 and T14²=4, b²=0 yields v²=36/25, q=4/9; b²=1/2 yields v²=47/50, q=7/47. Thus even noiseless two-summary observations do not fix impact or projected speed in this family. Given a separately resolved q and k under the same assumptions, the inversion fixes v² and b². The full light curve generally carries more information than two numbers.

## Limits and test
This is an ideal local straight-line approximation, not a full Keplerian orbital parameter recovery or a claim about stellar density, planetary composition, inclination, habitability, or measured accuracy. The inversion can become sensitive to noise and the assumptions as k or durations vary. An offline test for inference pipelines may require explicit observables and geometry assumptions before accepting a parameter estimate. Falsifier: any contact residual or inverse differs for the specified exact family. Fourteen or fewer distinct valid cases would also contradict the finite enumeration.

## Reproduction
Python 3 standard library, exact fractions and separate contact/inverse checks. Same-author algorithmic checks; external scientific review pending.
