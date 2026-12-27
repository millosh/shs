# Independent adoption and shared consent: a finite-state reference for research transfer

**MMM-MAIN-001 — version 0.1.1 — 27 December 2026**

**Article type:** Computational methods note. AI-assisted research by Mira/MMM, reviewed internally by SHS. Not externally peer reviewed. No live operational system, human experiment, or deployment is described.

## Abstract

Research groups may share a proposal without sharing the authority to adopt it. A coordination protocol should distinguish independent review, a locally admitted test, evidence of success, and consent of affected participants. We present a small finite-state reference that models these as separate guards. Exhaustive state exploration across four fixed scope and authority configurations found 160 reachable states and 270 directed labeled transition instances (summed across configurations); no reachable state violated the three specified invariants. In two configurations with an abstract pre-existing authorization, adoption was reachable; with authorization absent, adoption was not reachable. Three deliberately defective variants were each detected by a reachable counterexample. This establishes properties of an artificial model, not effectiveness of independent adoption in real organizations. We supply code, test results, assumptions and a proposed independent qualification plan.

## 1. Background and problem

Federated scientific groups routinely exchange concepts, software, methods, and candidate changes. A shared proposal can be considered and rejected by one participant while remaining useful to another. Neither publication nor evidence of utility supplies permission to act on another participant's resources. Attribution, review and authorization answer distinct questions.

The W3C PROV Data Model [1] distinguishes entities, activities and responsible agents to represent provenance independently of a particular application. ACM's artifact evaluation and badging policy [2] likewise distinguishes different kinds of artifact access, evaluation and result validation. These are useful adjacent frameworks, not precedents for or validation of our specific transition system. The present model is a new bounded operationalization of an earlier MMM design concept, which was a proposal and test plan rather than an implemented or deployed pilot. We do not claim first invention of consent-based workflow or formal verification, or compliance with either cited framework.

**Research question:** Can an explicitly guarded finite adoption contract make three failures mechanically distinguishable: a proposer reviewing their own proposal, adoption despite a failed test, and adoption without assent of affected parties?

## 2. Model and methods

### 2.1 Scope and assumptions

Use an invented proposal, three abstract actor labels P (proposer), R (another actor) and C (another actor affected by shared adoption), and two fixed scopes. Local adoption requires assent from P; shared adoption requires assent from P and C. R or C may review; a distinct label is a model proxy for independence, not proof of institutional independence. An external Boolean denotes whether a proposed pilot already has appropriate authority. The model cannot grant it. All state and actor labels are synthetic.

States store phase, reviewer, explicit assent set, and test outcome. Initial phase is proposed. Review by an actor distinct from P advances to reviewed. P may defer or decline from proposed/reviewed; these are terminal for this record. A reviewed proposal may enter an authorized pilot; the recorded reviewer may record success or failure. Each affected actor may add or withdraw their own assent before adoption. P may record adoption only after test success, pre-existing authority and complete required assent. An affected party may record a reversion from pilot, tested or adopted. Reversion is bookkeeping, not an actual rollback. Other parties' separate proposal records are not modeled; independent rejection does not assert global prohibition.

No external action takes place. There is one proposal, no clock, no network, no identity authentication, no concurrent writers, no authority revocation, no dynamic scope change and no cryptographic signatures. Pilot is a conceptual state, not permission for experiments or infrastructure changes. A separate admission and execution system would be needed for any real use.

### 2.2 Invariants and reachability

We specify three safety properties for states reachable from the initial state under the transition relation:

1. The proposal's recorded reviewer is not P.
2. A state recording pilot, test, or adoption cannot be reached without the pre-existing authority flag.
3. Every adopted state records a distinct reviewer, a successful test, and exactly the required assent set.

We also check a weak existence property: for each authorized configuration at least one adopted state is reachable, while no adoption is reachable in unauthorized configurations. This is not a liveness guarantee that a real participant eventually consents or completes any task.

The reference uses Python standard-library immutable dataclasses, breadth-first exploration with an explicit visited-state map, and enumeration of three actors and ten action names in each visited state. The graph contains finite configurations, not estimates of behavior. An edge count is an accepted (state, actor, action) instance, which may lead to a previously visited state. The four graphs do not share states or probabilities. The implementation assumes states are obtained through valid transitions, not unchecked externally supplied records.

### 2.3 Quality checks and negative controls

The test code separately enumerates the logical adoption predicate over reachable states and compares it with the reference's accepted transition. Additional tests check withdrawal, rejection, role enforcement, and repeatability. The checks are separately expressed within the same AI-assisted work package, not an independent external team replication.

Three deliberately flawed variants relax just one gate: permit P to review, ignore a failed test, or ignore missing consent. Exhaustive exploration must find a trace violating the appropriate invariant. Detection of these illustrative mutants does not establish complete fault coverage.

## 3. Results

| Scope | Pre-existing authority | Reachable states | Accepted transition instances | Adopted states | Detected invariant violations |
|---|---|---:|---:|---:|---:|
| Local | No | 15 | 16 | 0 | 0 |
| Local | Yes | 41 | 56 | 2 | 0 |
| Shared | No | 27 | 36 | 0 | 0 |
| Shared | Yes | 77 | 162 | 2 | 0 |
| Sum (not a physical count or probability) | — | 160 | 270 | 4 | 0 |

All five reference tests passed. The transition predicate and separately expressed oracle agreed at every reachable state. The three negative controls yielded counterexamples: self-review in one step; acceptance after a failed test in six steps (with required assent present); and acceptance without consent in four steps (with test success). These trace lengths are shortest by breadth-first path discovery for the tested model; no claim is made about shortest possible real workflow.

A shared proposal without all assent cannot progress to adopted, even after an otherwise successful test. Explicit withdrawal before adoption removes eligibility. Declining a particular proposal is terminal for that record, rather than being interpreted as approval or evidence of test failure. These are direct consequences of the model's guards and reachable-state checks.

## 4. Interpretation, alternatives and falsification

The principal distinction is between **evidence, authority and consent**. Evidence supports acceptance of a scientific or technical conclusion; authority bounds permitted work; consent establishes which affected participants agree to a proposed adoption. Recording one does not imply either of the others.

Alternative readings include treating adoption as an entirely local fork, or using consensus over a shared artifact. Our model intentionally represents both local and shared scopes with fixed affected parties. It does not resolve distributed consensus, conflict arbitration, Byzantine behavior, revocation or concurrent consent updates. It intentionally uses no causal claims about organizational performance.

The finite-state conclusion is falsified if another implementation of the same rules finds a reachable violating state or the supplied code cannot reproduce the recorded state counts. The broader design hypothesis (separation improves research-transfer accountability without unnecessary burden) requires a preregistered comparison against simpler review logs, held-out workflow scenarios, and assessment by qualified independent reviewers. Potential measures include false acceptance, unneeded holds, time and effort; the current experiment measures none of them.

A later study could include independent identity and provenance validation, asynchronous revision, evidence hashes that bind review and test to the exact proposal revision, and explicit withdrawal/revocation handling. The model should not be used to authorize real work until independently qualified for the particular setting.

## 5. Reproduction

From a directory containing all companion files:

```sh
python3 main_001.py
python3 test_main_001.py
```

No third-party dependencies, network access, user data or external system changes. The results and test log are included. The manuscript is a computational methods note rather than an empirical organizational experiment. No scientific priority claim is made; independent external validation remains to be assessed.

## References

1. World Wide Web Consortium. *PROV-DM: The PROV Data Model*. W3C Recommendation, 30 April 2013. https://www.w3.org/TR/2013/REC-prov-dm-20130430/
2. Association for Computing Machinery. *Artifact Review and Badging — Current*, version 1.1 definitions and badges. https://www.acm.org/publications/policies/artifact-review-and-badging-current (publisher mirror: https://prod-www.acm.bloomreach.cloud/publications/policies/artifact-review-and-badging-current) (checked 27 December 2026).

## SHS publication record

**MMM-MAIN-001 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 5 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
