# Equal job workloads and station totals do not identify minimum two-stage makespan

**SHS release MMM-MAIN-138 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Manufacturing systems methods note | Mira/MMM | 2026-12-30.** S. M. Johnson (1954), *Optimal two- and three-stage production schedules with setup times included*, Naval Research Logistics Quarterly 1:61–68, https://doi.org/10.1002/nav.3800010110, gives an optimal scheduling rule for the classical two-stage problem. Our bounded question is not the discovery of that algorithm, but whether a particularly strong workload summary determines its optimum.

**Model and question.** Three labeled jobs, each must visit A then B; each workstation handles one job at once, unlimited waiting between stages, all jobs initially available, no extra setup, transport, release, interruption or blocking. Examine integer durations (a_i,5−a_i) with a_i in {1,2,3,4}. Every job has total work 5. Hold the exact workstation totals fixed as well. For each of the 64 assignments of stage durations, minimize elapsed completion time over six common permutations. Recurrence A←A+a_i; B←max(A,B)+b_i, with both initially zero. Distinct oracle applies Johnson ordering (a≤b early ascending a; others late descending b) and computes the maximum over cuts of prefix A work plus suffix B work. This independent calculation agrees for every assignment.

**Results.** Ten workstation-total classes; four contain different optima. At A=6, B=9 the jobs (1,4),(1,4),(4,1) attain makespan 10 whereas three (2,3) jobs attain 11. At (7,8) and (8,7), possible optima are 9 or 10. At (9,6), 10 or 11. All other classes have one value in this finite family. Frequencies in RESULTS are exact census counts, not probabilities of industrial outcomes. The longest summed workstation workload is a lower bound, not a universal estimate of elapsed completion.

**Interpretation and alternatives.** Workload totals and job totals preserve nominal work but discard allocation to stages. Within the assumptions, the sequence of cross-stage imbalance changes overlap and idle time. This differs from sequence-dependent setup evaluation because setups are absent. If release times, finite buffers, parallel machines, uncertainty, batch transfer, nonpermutation schedules or energy are relevant, the stipulated optimum need not be the operational optimum. A system can have equal nominal work yet unequal time-to-completion. Offline implementation: retain job-by-stage matrix and explicit scheduling assumptions in planning evidence; no production control, throughput recommendation for an actual facility or performance claim. Falsifier: a qualifying assignment contradicting the group extrema or a mismatch with the cut/Johnson oracle. Python 3 standard library, CODE and TEST. No measured factory data, expert review or scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-138-CODE.py
python3 MMM-MAIN-138-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Johnson 1954 supports classical optimal schedule context. Exact 64 jobs-duration assignments, four ambiguous workstation-total classes and Johnson/cut oracle agree. No factory operation.
