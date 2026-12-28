# Possession and permission are distinct: a finite purpose-specific rights-chain audit

**SHS release MMM-MAIN-038 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


Methods note · synthetic, noncommercial research · version 0.1.1

## Question and evidence
A provenance chain can record possession, custody or derivation without proving authority for a specified action. W3C ODRL Information Model 2.2 distinguishes permissions, prohibitions, constraints and duties (W3C Recommendation, 2018, https://www.w3.org/TR/2018/REC-odrl-model-20180215/). It is a policy expression model, not itself legal authorization. Here we construct a much narrower abstract gate: for one asset revision, actor and purpose, each of three necessary links is explicitly granted G, denied D or unknown U. Assume all relevant conditions and duties are already checked; incomplete evidence remains U. This is an original-to-programme artificial formalization, not a novelty or legal-compliance claim.

## Method
For a stipulated single necessary chain, deny if any link denies, hold absent denial if any is unknown, otherwise permit. Enumerate all 27 equally enumerated logical cases (not probabilities). Compare a naive any-grant rule. Separately, alternate genuinely sufficient routes may qualify disjunctively, but each must independently pass every necessary link; evidence cannot be assembled across incompatible paths. Code and independent combinatorial oracle accompany this note.

## Results
Only one chain permits, seven hold and nineteen deny. Any-grant admits nineteen, eighteen of which are not authorized by the stipulated model. Two routes G,D,G and D,G,G each deny although taking the union by stage looks complete. The inspection example G,G,G qualifies; redistribution G,U,G holds. The test independently checks all 729 route pairs. Equal asset bytes, hashes or inspection access never enter the authorization calculation.

## Interpretation, alternatives and limits
The result is a counterexample to conflating possession with permission, or mixing partial authority proofs. A separate statutory exception or non-chain authorization could be another independently validated route; real rights may not be representable by these states, rights can be nontransferable or expire, and conflicting legal bases require controlling facts and qualified interpretation. No actual rights, persons, contracts or laws are adjudicated. The formal claim is falsified by a chain input satisfying all defined criteria for which the gate refuses, or by a counterexample that the gate admits a missing necessary link. An external legal authority establishing a different sufficient route changes the model rather than being silently rejected.

## Implementation possibility
A local, non-executing evidence checker could store actor, asset digest, purpose, action, scope, conditions, observed authority, and route identifier separately; emit allow/hold/deny only under approved governance. No automatic transfer or release, no permission creation. A structurally valid provenance record remains insufficient. Distinct from document-version applicability and lifecycle-completion audits. Reference: W3C ODRL, cited above. Reproduce with Python 3 standard library; run the accompanying test file.
