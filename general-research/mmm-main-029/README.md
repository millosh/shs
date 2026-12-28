# Optional discussion adjacency versus mandatory discussion transit in a constructed workspace graph

**SHS release MMM-MAIN-029 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — formal navigation diagnostic and unvalidated workspace-design protocol, 2026-12-28. research note, not peer reviewed.

## Context
The public MoMA exhibition [Toward a Concrete Utopia: Architecture in Yugoslavia, 1948–1980](https://www.moma.org/calendar/exhibitions/3931) situates varied approaches to shared spatial design. This is historical context rather than evidence that any layout works better. NIST's [least privilege definition](https://csrc.nist.gov/glossary/term/least_privilege) motivates separating externally approved access from navigation affordance. We recover the methodological intent of distinguishing arrival/status, focused work, evidence and feedback, with shared discussion an optional adjacency. No actual workspace, participant data, design rights, interface, or private project content is reproduced.

## Formal model
Six abstract nodes: arrival A, status S, discussion D, task T, evidence E and feedback F. Directed mandatory graph A→S→D, D→T,E,F. Optional version adds approved semantic navigation links S→T,E,F (discussion remains possible). Vertices are independently present/absent except A; D,T,E,F each has an independently stipulated eligibility bit. Only present and eligible vertices can be entered; A and S have fixed entitlement, subject to presence. This toy model stipulates the allowed set externally, and never grants access or circumvents a gate. Enumerate 32 presence masks ×16 eligibility masks. Compare available eligible goal sets reachable from arrival, T,E,F, with and without optional edges. Independent Boolean oracle: mandatory reaches all eligible present goals iff S and D are present and D eligible; optional iff S present. Validate by a separate breadth-first traversal.

## Results
512 configurations; 111 strictly gain reachable eligible goals, 401 are unchanged. Among 296 with nonempty eligible present goals, mandatory transit reaches all in 37 and optional links reach all in 148. Witness A,S,F allowed, feedback eligible, D absent or ineligible: feedback is unreachable via mandatory discussion but reachable via the approved S→F link. No denied node is traversed. Frequencies are artificial mask counts, not observed rates. Extra authorized edges can only maintain or increase reachability in this model; if status is absent, neither version reaches goals.

## Interpretation, limitations, falsification
The graph identifies a possible bottleneck, not actual collaboration, privacy protection, availability or human usability. Real authorization, audit, contextual requirements, review and moderation are separate from navigation; do not remove or bypass required controls. A mandatory discussion might be essential in some work; optional links are appropriate only when separately authorized and semantically legitimate. Alternative analyses use weighted route effort, role-specific workflows and independently reviewed accessibility. An eventual usability walkthrough would require an authorized prototype and informed consent; no human test was performed. Falsifier: contradictory reachability under identical graph/masks or a path through disallowed vertices. No scientific novelty or security certification asserted.

## Reproducibility
Run python3 MMM-MAIN-029-CODE.py and python3 MMM-MAIN-029-TEST.py. Three exact independent-formula checks pass; no actual UI or infrastructure changed.
