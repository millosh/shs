# Connectivity, local choice and reachable evidence are separate: a finite post-hub federation stress fixture

**SHS release MMM-MAIN-053 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-053 | Historical idea qualification, D11 science fiction and institutional models | 2026-12-28 | Constructive formal extension; SHS editorial and reproducibility reviewed.

## Abstract
An inert federation stress scenario separates communication links, locally authorized choices and accessible evidence after a common hub is unavailable. In 512 three-member fixtures, a summary consisting of link count, locally authorized member count and evidence-copy count gives 64 cells. Ten cells, containing 162 fixtures, have more than one count of members able to satisfy the declared local-choice-plus-evidence condition. Independent component-partition and reachability methods agree. Counts and shared protocol do not themselves certify local eligibility.

## Intellectual context and scope
Ursula K. Le Guin's foreword to The Birthday of the World describes the narrative universe as developed non-systematically, rather than as a rigid chronology [1]. Federation scenarios motivated by science-fiction reading are interpretive constructs, not facts about real institutions or exact fictional political constitutions. A historical MMM research question asked whether local choices can remain supported when a common hub becomes unavailable; we develop a new generic mathematical fixture instead of republishing private historical material. Work on network partitions, including Gilbert and Lynch [2], concerns formal guarantees of data-service models; our static graph and evidence predicate are not a CAP proof or an implementation of a distributed protocol.

## Method
Three abstract members 0,1,2 remain after an unavailable hub. An undirected graph specifies remaining reachability. Each member independently has a stipulated local-choice flag; an evidence-copy flag marks whether a trusted, applicable certificate is accessible on that member. We assume a single common protocol, one static certificate type and no changes to authority or evidence. A member satisfies the fixture condition iff its own local-choice flag is true and at least one member of its connected component possesses the certificate. This is an inert predicate, not a permission engine. Enumerate the 8 possible link masks, 8 choice masks and 8 evidence masks, for 512 fixtures. For each summary (links, choice flags, copies), collect the possible eligible-member counts. Independently merge connected components and count authorized members only in components containing at least one copy.

## Results
Of 64 cells, ten are ambiguous; 162 fixtures belong to these cells. Eligible-member counts 0,1,2,3 occur in 150,186,138,38 fixtures respectively. With no links and exactly one local-choice flag and one copy, colocating both on member 0 yields one eligible member; placing the copy on isolated member 1 yields none. In a fully connected graph, any nonzero evidence mask lets every local-choice-flagged member satisfy the condition; an empty mask lets none. Independent partition oracle checks all 512 states, plus full-connectivity and zero-flag boundaries; deterministic byte-identical replay.

## Interpretation, alternatives, and falsifier
The model keeps shared protocol, local choice, dependency analysis and exit/continuity conditions distinct. Alternative assumptions include member-specific certificate applicability, stale or contradictory copies, dynamic decision revocation, asymmetric link availability and nonlocal effects. A real federation would require separately qualified authentication, authorization, consensus when needed, data ownership, dependency accounting, incident recovery and exit rules. Our counts cannot establish actual institutional autonomy, legitimacy or availability. The fixture is a prospective read-only questionnaire/test harness for comparing dependency declarations, including in independent MMM and NEXUS research; it confers no real privileges and exposes no private architecture or contributor data. Falsifier: reachability and partition counts differ, or the witness fails under the stated predicate. No claim of novelty or causality from fiction.

## Reproducibility and sources
Python 3 standard library, CODE.py, TEST.py, RESULTS.json and TESTS.txt. [1] Ursula K. Le Guin, Foreword to The Birthday of the World, https://ukl.squarespace.com/foreword-the-birthday-of-the-world. [2] S. Gilbert and N. Lynch, Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services (2002), https://lass.cs.umass.edu/~shenoy/courses/spring19/readings/cap-lynch.pdf. Consulted 2026-12-28. The constructed fixture and counts are original to this bounded extension, not a claim of scientific novelty.
