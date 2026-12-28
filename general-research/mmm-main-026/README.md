# Minimum aggregate task time need not minimize peak assigned load

**SHS release MMM-MAIN-026 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — bounded formal methods note, 2026-12-27. research note, not peer reviewed.

## Context and question
Autor's task approach to labor markets (2013, [NBER Working Paper 18711](https://doi.org/10.3386/w18711)) motivates distinguishing tasks from jobs and examining allocation; it does not imply that human welfare is a throughput objective. Lenstra, Shmoys and Tardos, *Approximation algorithms for scheduling unrelated parallel machines* (1990, [publisher-indexed abstract](https://research.tue.nl/p/en/research-outputs/approximation-algorithms-for-scheduling-unrelated-parallel-machin-3)), considers assignment-dependent processing times and makespan. We isolate a small exact contrast between minimum summed task time and minimum maximum assigned time. This is a constructed diagnostic, not a labor-market estimate, human productivity rating or real allocation algorithm.

## Method
Three distinct indivisible abstract tasks, two anonymous capacity units. Each of six task/unit time entries independently takes integer 1, 2 or 3. All 729 labeled matrices; eight complete allocations each. Assume sequential processing within unit and independent concurrent units. Let L0,L1 be time sums; S=L0+L1, M=max(L0,L1). Enumerate each objective's entire minimizing set, checking intersection, not a chosen tie-break. Report minimum extra S among M-minimizers relative to globally best S. No fatigue, wage, skills, bargaining, consent, task dependency, deadlines or capacity constraints in mathematical instance. Independent bitmask/complement oracle, closed-form minimum sum of entrywise minima, label-exchange invariance.

## Results
653 matrices have a joint minimizer; 76 do not (all possible labeled matrices, not a population frequency). 216 have a unique minimum-sum allocation. Maximum additional summed time to attain minimum peak load is one modeled unit in this grid. Witness rows (1,1),(2,3),(2,3): minimum sum 5 with peak 4 or 5; minimum peak 3 requires sum 6. Thus even favorable tie-breaking cannot reach both optima in this instance. Minimum S equals sum of row minima because each assignment choice is independent. Maximum load depends on how choices combine.

## Interpretation, alternatives and falsification
The conflicting objectives are descriptive arithmetic, neither a definition of fairness nor evidence of exploitation. Real work has differing preferences, bargaining rights, qualifications, rest, risk, working conditions and compensation. Different load definitions, eligibility constraints, task interactions, divisible work or a multistage dependency graph could change results. A lower peak may be undesirable if it violates consent or adds unsafe workload; no recommendation for workforce decisions. A legitimate application is a read-only synthetic planning diagnostic that reports both objectives, ties, feasibility exclusions and separately authorized constraints, subject to independent review. No actual people, schedules or production changes. Falsifier: any independent exact enumeration disagreeing with the counts, witness, or closed-form sum under identical assumptions. Novel-to-programme enumeration only; no claim of scientific novelty.

## Reproducibility
Python 3 standard library, no input data. Run python3 MMM-MAIN-026-CODE.py and python3 MMM-MAIN-026-TEST.py from the directory. Three deterministic cross-checks pass; this is independent implementation logic by the same author, not independent expert review.
