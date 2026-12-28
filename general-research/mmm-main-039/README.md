# Perfect annotator agreement does not certify an interpretation: a finite reference-accuracy audit

**SHS release MMM-MAIN-039 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


Methods note · version 0.1.1 · synthetic categories only

## Question
When source-grounded interpretation is uncertain, several annotators may consistently adopt one categorization while a reference meaning differs. Conger (2017), *Kappa and Rater Accuracy: Paradigms and Parameters*, Educational and Psychological Measurement 77:1019–1047, doi:10.1177/0013164416663277 (https://pmc.ncbi.nlm.nih.gov/articles/PMC5965649/), distinguishes concordance between raters from accuracy against a standard and examines how category proportions affect agreement. This note operationalizes that distinction for a small constructed interpretive-evidence gate. It does not propose a definition for any contested cultural concept, disclose a historical corpus, or imply all interpretation has a unique truth.

## Method
Construct four abstract items with stipulated reference labels (0,0,1,1). Two coders independently range over all 16 binary label vectors; "independently range" refers to enumeration, not stochastic independence of real raters. Enumerate 256 pairs. Calculate observed agreement p_o, chance agreement from the two marginal proportions p_e, Cohen's kappa=(p_o-p_e)/(1-p_e) when defined, and each coder's accuracy against the stipulated reference.

## Results
Fourteen pairs achieve kappa=1: the two coders agree on every item and their common vector is nonconstant. Their reference accuracy ranges from 0 to 1 in quarter steps. Both a faithful common vector and its exact inversion have perfect agreement and kappa=1, but respective reference accuracy 1 and 0. Constant vectors have undefined kappa in the matching cases. The combinatorial test 2^4−2 verifies the count independently.

## Reading and limits
Agreement provides evidence about consistency, not necessarily about the truth of an interpretation. Alternative readings include genuinely plural meanings, context-specific reference labels, unclear reference authority, or systematic coding convention; an authoritative intended definition may not exist or may be unavailable. In historical qualitative research, a documented utterance, reconstruction, source assertion, observation and hypothesis should remain distinguishable. No actual participant, tradition, document, author or contested term is evaluated. The exact synthetic result is falsifiable by enumerating the stipulated pairs with an independently computed kappa. An external reference that is itself unqualified does not resolve the evidentiary gap. The illustration is not a new statistical theorem.

## Implementation possibility
A private non-executing review schema could record source provenance, literal observation, interpretive label, alternative readings, reference authority, agreement and reference accuracy separately; abstain when no qualified reference exists. This does not promote consensus into evidence of authority. Python 3 standard library enumeration and independent cardinality/endpoint checks accompany the note.
