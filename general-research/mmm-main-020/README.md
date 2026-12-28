# Balance is not completeness: three nested synthetic journal checks

**SHS release MMM-MAIN-020 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note — formal methods note, version 0.1.1.** No financial, operational or assurance opinion.

## Abstract
In an exactly enumerated synthetic two-sided journal, balance alone detects the one-leg deletion but misses six classes of faults. An identifier-multiplicity check improves coverage, but misses amount and account substitutions. An independently specified full event reference detects all seven stipulated mutations. This illustrates a distinction between conservation, event completeness and representation correctness; the reference is assumed, not obtained by inference from the journal.

## Background and question
OpenStax's textbook describes the trial balance and using unequal totals to locate errors (section 3.6, source below). Here we formalize a deliberately narrower accounting analogy, not the full functions of financial accounting, audit or professional standards. Can equal totals establish consistency with an external event history? Distinguish stock/flow conservation from the completeness and classification of entries. Our constructed contribution is to enumerate transparent fault classes and compare distinct evidence requirements; scientific novelty is not asserted.

## Methods
A journal is a multiset of tuples (event ID, sign, account label, positive integer amount). Three independent stipulated events, each contributing one positive and one negative leg to unique labels, have each amount in {1,2,3}. There are 27 references. For each of three target events, independently apply one of seven single mutations: omit both legs, duplicate both legs, add one to both amounts, replace only debit or credit account with a distinct new label, omit the credit leg, or replace both event IDs with a new ID. This gives 567 labeled cases, 81 per mutation, not a sampled population. The independent event reference is the unmutated stipulated truth; no claims that actual business transactions provide such truth.

Three detection predicates: (A) signed global balance nonzero, (B) difference in event-ID multiplicity, (C) difference in full tuple multiset against the external reference. Predicates B and C need external reference data; C does not authenticate the reference or establish rightful authority. A is down to arithmetic only, not a complete trial balance implementation.

## Results
| Fault | Cases | A | B | C |
|---|---:|---:|---:|---:|
| Omit both |81|0|81|81|
| Duplicate both |81|0|81|81|
| Both amounts changed |81|0|0|81|
| Debit label changed |81|0|0|81|
| Credit label changed |81|0|0|81|
| One leg omitted |81|81|81|81|
| Both IDs changed |81|0|81|81|
| Total |567|81|324|567|

486 cases conserve the global balance despite a stipulated error. 243 leave multiplicities identical while altering amounts or labels; all 567 differ from the reference. The reference comparison detects the deliberately specified perturbations by construction, not by a learned estimator. The independent fault-class oracle derives expected counts from unchanged/cancelled signs and ID multiplicity. All 27 valid references have all predicates false.

## Interpretation, alternatives, assumptions and falsifiers
A balanced ledger may be perfectly correct, or incomplete or misclassified. An externally generated manifest could support cross-checks, but a reference produced from the same erroneous journal cannot add independent evidence. Different account-level netting, many-sided entries, split/merge IDs, counterbalancing mistakes or incomplete reference records change these predicates and may cause false flags. Actual judgment of economic meaning, timing, valuation, classification and authorization lies outside this model. Exact equality may falsely flag legitimate transformations, unless canonical equivalence is independently established. A mismatch between deterministic enumeration and counter-based or analytical oracle falsifies the finite counts; an apparently independent reference that shares the error falsifies the operational inference. No actual audit, production change or financial advice.

Possible offline implementation: a read-only synthetic manifest reconciliation test with independently supplied IDs, provenance, amounts and schema, separate from authorization. No external data or financial transactions. Scope cannot extend to accounting practice without independent expert evidence and approval.

## Reproduction and source
Python 3 standard library; run the companion CODE.py and TEST.py from the folder. RESULTS.json generated deterministically; TESTS.txt reports three test groups. No random seed, network, credentials or data. Code and separate analytic oracle were written in the same research run; not independent expert review.

OpenStax, *Principles of Accounting, Volume 1: Financial Accounting*, §3.6, “Prepare a Trial Balance,” https://openstax.org/books/principles-financial-accounting/pages/3-6-prepare-a-trial-balance (public textbook section inspected 2026-12-27). Source motivates arithmetic check only. All fixtures, mutation classes and calculations are synthetic and original to this note; no scientific novelty claim.
