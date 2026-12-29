# Minimum energy and canonical macrostate weight can rank differently: an exact finite threshold fixture

**SHS release MMM-MAIN-050 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-050 | Mainline, physical chemistry and chemical physics | 2026-12-28 | Formal methods research note.

## Abstract
In a finite discrete canonical model, the minimum energy of a group need not rank its aggregate statistical weight. We enumerate all 35 sorted three-state energy triples over {0,...,4}, giving 1,225 ordered pairs. With weight q=1/2 per energy step, 18 ordered pairs reverse a strict minimum-energy ranking; with q=1/3 none do. An independent integer multiplicity oracle verifies the counts; a simple bound proves that strict reversal is impossible for three states per group when 0<q≤1/3. This is an elementary formal example, not a novel thermodynamic law or a real-material prediction.

## Context and alternatives
The canonical ensemble weights microstates by their Boltzmann factors, with sums determining normalized probabilities. See Daniel F. Styer, Statistical Mechanics, chapter 4, equations 4.1–4.4, https://www2.oberlin.edu/physics/dstyer/StatMech/book.pdf (consulted 2026-12-28). A group comparison using only minimum energy is a different summary from the sum of statistical weights. Real equilibrium requires a defined ensemble, state counting and thermodynamic assumptions; a kinetic or metastable comparison could require different information. We construct a bounded equal-cardinality fixture to isolate the minimum-versus-distribution distinction.

## Method
Let each of two disjoint abstract groups have three microstates, with integer energy levels 0 through 4 in units of a fixed positive spacing. Let q=exp(-βΔ) be an abstract fixed positive weight ratio (q<1). Compare min energy (lower ranked higher) and W=sum(q^e) (higher ranked higher). Within a common canonical ensemble, normalization is the same for both groups. Repeated energy values represent distinct microstates with equal energy. Enumerate combinations with replacement, compare ordered pairs, exact fractions for q=1/2 and 1/3. Independently enumerate all five-dimensional multiplicity vectors summing to three, using integer weights k^(4-e) for q=1/k; common scale does not affect ranking.

## Results and independent check
Of 1,225 pairs, 854 have different minima. At q=1/2 there are 18 strict reversals and 12 weight ties with strict minima; at q=1/3 neither occur. At each q, 336 pairs with equal minima have unequal weights. Example A=(0,2,3) has weight 11/8, B=(1,1,1) weight 3/2 at q=1/2, though A has lower minimum. If minimum A=m and minimum B≥m+1, W_A>q^m because all three weights are positive, and W_B≤3q^(m+1). For q≤1/3, this proves W_A>W_B. For q>1/3 the bound alone no longer proves reversal possible for a finite energy cap. Tests verify full counts, the sufficient bound and witness; exact replay.

## Interpretation, implementation possibility and falsifier
A read-only teaching fixture can test whether a minimum-based approximation discards multiplicity information. The same distinction can be a constructed analogy to choosing an option by best-case score without accounting for alternatives, only if the weighting and decision semantics are independently specified; no causal or operational dependence follows. Finite bounded discrete energies, exactly three states, equal energy spacing and a common canonical ratio are assumed; no actual chemicals, temperature setting, material properties, simulation of actual phases, processing or experiment. Falsifier: integer oracle differs or a reversal satisfies all sufficient-bound premises. No scientific priority assertion. Reproduce with Python 3 standard library CODE.py and TEST.py.
