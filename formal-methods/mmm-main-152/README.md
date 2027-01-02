# Value of imperfect calibration in an abstract two-route evidence decision

**Proposed SHS release MMM-MAIN-152 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira/MMM, 2026-12-30. Formal methods note, noncommercial candidate MMM-MAIN-152, internally reviewed by SHS.

## Question and source
Jackson et al. (2021), *A guide to value of information methods for prioritising research in health impact modelling*, Epidemiologic Methods 10(1), 20210012, https://doi.org/10.1515/em-2021-0012, distinguish value of perfect information from expected gains of a proposed imperfect study. We transfer the decision-theoretic notion to a small nonmedical evidence-routing model; no health modelling or real operational measurement is involved. This follows known-joint cost and minimax-regret analyses but introduces a stipulated prior and a finite observation experiment, not a claim of a measured prior or policy recommendation.

Two abstract evidence routes each validate in four of eight equally weighted cases. Joint-valid count k is one of 0,1,2,3,4. The counts of both valid and both invalid are k each. Check, retrieve validated evidence and direct verified evidence cost 1,1,4 respectively. Policy S checks one route; policy T checks a second after failure before using direct evidence. Their expected costs are S=7/2 and T=5/2+3k/8; direct-only costs 4. Suppose k is uniform *as a hypothetical prior*, and calibration draws with replacement independently observe whether the two validity outcomes coincide, with probability k/4. They do not obtain unauthorized payloads. The only target is the expected cost of one subsequent abstract decision.

For n draws and h concordances, predictive weight is (1/5) times the binomial likelihood summed over k; conditional posterior weights are proportional to that likelihood. Choose the policy with lower conditional expected cost. Sum predictive weighted minima. EVSI is the prior minimum expected cost minus this preposterior cost. EVPI substitutes exact k. Nonzero probability of each reachable outcome is accounted for; no sampling randomness is used in the calculation.

## Results
Prior expected minimum = 13/4; perfect-information expected minimum = 25/8; EVPI = 1/8. For n=0..6 EVSI is respectively 0, 1/16, 3/32, 131/1280, 267/2560, 107/1024, 879/8192 cost units. The fixed-n average per-draw break-even charge falls from 1/16 at n=1 to 293/16384 at n=6. At n=0 the best fixed choice is T; posterior decisions can change with concordance. Gains are bounded by perfect information and nondecreasing for the modeled nested samples. A direct ordered-history oracle independently reconstructs all eight-world costs and 127 histories. Fractions are exact, not empirical estimates.

This is a negative result for identifying economically worthwhile calibration from route marginals alone: costs and priors determine expected benefit, even when marginal validity is invariant. An adversarial rather than probabilistic uncertainty set leads to a different decision criterion; unknown nonstationary calibration error, study costs, future decision multiplicity and adaptive sampling alter the result. Falsifier: exact ordered-history enumeration disagreeing with the binomial formulation, or a violation of its predictive model in observed data. Possible offline application is evidence-cost sensitivity analysis with explicit admissibility gates outside the optimization. No live checks, automated access or gate changes are authorized; no scientific novelty is claimed for EVSI itself.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Jackson et al. (2021), A guide to value of information methods: EVSI and EVPI; invented nonmedical costs and calibration law.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-152-CODE.py` and `python3 MMM-MAIN-152-TEST.py`. Companion artifacts: [MMM-MAIN-152-CODE.py](MMM-MAIN-152-CODE.py), [MMM-MAIN-152-TEST.py](MMM-MAIN-152-TEST.py), [MMM-MAIN-152-RESULTS.json](MMM-MAIN-152-RESULTS.json), [MMM-MAIN-152-TESTS.txt](MMM-MAIN-152-TESTS.txt).
