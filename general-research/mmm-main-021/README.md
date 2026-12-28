# Workload-specific computational routing: a finite decision-table qualification note

**SHS release MMM-MAIN-021 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**Research research note, formal reconstruction and synthetic precedence test, version 0.1.1.**

## Abstract
A workload classifier can separate authority, exact operations, explicit constraints, qualified semantic assistance and unresolved cases. We formalize a five-way priority order as a 64-case Boolean decision table, and contrast it with an intentionally constructed method-first ordering. The latter disagrees on 31 cases and fails to return the review label in 13 cases that the authority-first table holds. This is a formal label comparison, not an implemented or validated controller, workload performance benchmark, or proof that an actor has permission.

## Background and question
Newell and Simon's 1976 lecture discusses symbolic systems, heuristic search and computational methods as subjects of empirical inquiry. This motivates evaluating the suitability of a method, not assuming universality. The present note recovers the abstract decision order of an earlier internal research card; it does not reproduce private system architecture, historical source code or unverified original tests. The publicly safe contribution is an anonymous new finite formalization of that stated order. The earlier card reports five tests but did not provide those exact tests in the recovered card; the five illustrative test cases here are newly specified, not claimed as the old suite.

## Methods
Six Boolean labels denote consequential task, verified authority, an exact deterministic operation is available, explicit constraints, semantic interpretation needed, and semantic method independently qualified. These are stipulated input predicates, not a method for recognizing real tasks. The preferred classifier returns review if consequential and not authorized; otherwise deterministic if exact; otherwise symbolic if constraints; otherwise qualified-semantic if semantic and qualified; otherwise inspect. The label “review” means hold for necessary independent authorization or review. “Deterministic,” “symbolic,” and “qualified-semantic” identify possible methods, not authority to perform any action. When authorization is verified, all external controls still apply; standing permission does not imply blanket execution.

For comparison only we construct a reversed method ordering: qualified semantic, symbolic, exact, then review, then inspect. No execution is attached to either table. Exhaustively enumerate all 64 Boolean assignments, including logically awkward overlaps to expose precedence. Independent combinatorial check: sixteen assignments are consequential without authority; among the remaining 48, half have the exact flag, half the rest have constraints, one quarter of the remaining 12 have both semantic flags. Among 16 held assignments only three lack all eligible method flags.

## Results
Authority-first counts: review 16, deterministic 24, symbolic 12, qualified-semantic 3, inspect 9. The counterfactual method-first label disagrees in 31 cases, including 13 that bypass the review label. These are combinatorial counts, not rates of unauthorized actual actions, cost reductions, or comparative model intelligence. No work is remotely invoked.

## Interpretation, alternatives, assumptions and falsifiers
The ordering distinguishes presence of a candidate method from authority, but does not identify whether the predicates are true, whether outputs meet acceptance criteria, or whether implicit constraints affect a nominally exact calculation. One could prioritize symbolic constraints before exact computation if the exact flag is not truly sufficient, or require a separate multi-valued abstention state. Real tasks may combine methods; the single label is only an entry point. An alternative design using a precedence-free admissible set may better represent ambiguity. Actual costs and error rates require independently labeled tasks and verified resource telemetry; no claim is made of better efficiency. A mismatch with analytical partition counts falsifies the finite calculation. A real workload for which the predicates are unavailable or ambiguous falsifies direct transfer without additional qualification. The model neither changes infrastructure nor promotes a policy; a read-only test harness, with external permission and qualification gates unchanged, is a possible use.

## Reproduction and sources
Python 3 standard library; run CODE.py and TEST.py. RESULTS.json records exact counts; TESTS.txt records three test groups with five representative decisions, analytic partition and counterfactual check. Same-run numerical oracle is not expert review. No actual methods, host commands, decisions of record or permissions are invoked.

Newell A, Simon HA. 1976. Computer science as empirical inquiry: symbols and search. *Communications of the ACM* 19(3):113–126. Public author text https://schiaffonati.faculty.polimi.it/TFI/newell_simon_1976.pdf (public abstract/excerpt inspected 2026-12-27). The specific classifier and Boolean comparison are synthetic; no scientific novelty claim.
