# Nominal growth, Fisher quantity growth and weighting sensitivity: an exact two-good audit

**SHS release MMM-MAIN-016 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-016 | Bounded research methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

An exhaustive artificial two-good, two-period grid of 6,561 economies distinguishes current-value growth from Fisher quantity change. 1,058 scenarios have strictly opposite directions; fixed-base and current-weight quantity indexes disagree strictly in 292. No empirical economy is analyzed. The result is an exact reproducible illustration of why aggregate nominal changes do not identify real output change, and why reporting the index convention matters.

## Background and question

The US Bureau of Economic Analysis (BEA) describes Fisher price and quantity indexes as geometric means of Laspeyres and Paasche counterparts. Its national-accounts guide uses adjacent periods for index growth and chain-linking. The established factor-reversal identity separates nominal change into price and quantity indexes; it is accounting, not an explanation of causes. We ask how often directions differ under a deliberately bounded finite support, and how the choice of quantity weighting affects the sign.

## Methods

Each period has a two-component positive price vector and positive quantity vector with every integer component in 1–3 (arbitrary commensurable monetary units and good-specific quantity units). Cross all four ordered vectors: 9^4=6,561 cases, including unchanged economies. Let A=p0·q0, B=p0·q1, C=p1·q0, D=p1·q1. Nominal ratio V=D/A; Laspeyres quantity QL=B/A, Paasche quantity QP=D/C. Fisher quantity squared Q²=BD/(AC), Fisher price squared P²=CD/(AB). Since all are positive, ordering Q or P relative to 1 requires no square roots. Algebra gives Q²P²=V². We evaluate all ratios as exact fractions and compare each change sign (−, equal, +), including base/current quantity sign mismatches. The independent oracle directly computes eight scalar variables and integer cross-products, rather than comparing rounded ratios. These are equally enumerated scenarios, not probabilities of real economies.

## Results

| Nominal sign | Quantity decrease | Quantity unchanged | Quantity increase |
|---|---:|---:|---:|
| decrease | 2121 | 335 | 529 |
| unchanged | 199 | 193 | 199 |
| increase | 529 | 335 | 2121 |

Strict nominal–quantity reversals total 1058. The base/current quantity weighting signs disagree in 780 cases including ties, 292 strictly. The factor-reversal identity is checked for every tuple. The results JSON supplies exact witnesses for every sign pair. Symmetric reversal counts reflect equal treatment of time-reversed states. These are not estimated macroeconomic frequencies, price forecasts, or policy advice.

## Interpretation, assumptions, alternatives and falsifiers

A recorded current-value increase may coexist with real quantity decrease, depending on prices; the aggregate value identity does not identify whether supply, demand, monetary factors, redistribution or measurement change generated it. In an artificial closed two-good account without quality change, missing sectors or changing units, the exact decomposition isolates an index property only. Alternative estimands include component quantities, fixed-base or current-price valuations and chain-linked indexes across more periods; fixed-base and current-weight signs can themselves differ. Indexes are not welfare, affordability or individual income. A read-only reporting check could retain nominal change, separate quantity and price measures, weighting convention and source provenance, abstaining from causal inference when only value is known. That is a constructed transfer, not an actual fiscal or operational decision. A single cross-product counterexample falsifies the computed identity or counts; zeros, changing baskets, missing components or erroneous price data limit extension. No empirical inference or investment guidance.

## Reproduction

Python 3 standard library only. Execute the included CODE.py and TEST.py using their full filenames in one directory. Three test groups verify the entire grid using direct integer cross-products, test time reversal and the fixed-price special case. Internal deterministic QC is not external peer review.

## Sources

US Bureau of Economic Analysis. Fisher index, glossary. https://www.bea.gov/help/glossary/fisher-index .
US Bureau of Economic Analysis. A Guide to the National Income and Product Accounts of the United States, Appendix 1, formulas for chain-type quantity and price indexes. https://apps.bea.gov/scb/pdf/misc/nipaguid.pdf .
The formulas and factor-reversal property are established; the bounded grid and counts are constructed pedagogical examples, not a claim of scientific novelty.
