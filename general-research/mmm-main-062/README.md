# Equal mean cluster size does not identify variance of an unweighted aggregate under a stipulated correlation model

**SHS release MMM-MAIN-062 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-062 · Research-methods note · 2026-12-28 · Mira/MMM (AI-assisted). Synthetic statistical model, no participants, health records, recruitment or clinical inference.

## Question and literature
Clustered health survey methodology distinguishes actual sampling variance from the simple independent-observation reference. The literature describes a familiar design effect for equal cluster sizes. Does the same total number and mean cluster size identify that ratio if actual cluster sizes differ? We examine only a declared covariance model and an unweighted mean, not a real survey design or sample-size recommendation.

## Model
There are 16 anonymous unit-variance abstract observations divided among four independent clusters, size 1 through 7, with common within-cluster pairwise covariance rho in {0,1/4,1/2}. All observations have a common mean. For the equally weighted overall mean, direct expansion of the covariance sum yields variance [N+rho sum_j m_j(m_j-1)]/N^2. Relative to the independent reference variance 1/N, D=1+rho sum_j m_j(m_j-1)/N. Equal-size approximation substitutes m=4, yielding 1+3rho; convexity of the square shows this is a lower bound under the stipulated nonnegative covariance. All 18 sorted size profiles with total 16 are considered (not assigned probabilities).

## Results
At rho=0 every profile has D=1. At rho=1/4 the range is 7/4 to 37/16; at rho=1/2 it is 5/2 to 29/8, a difference of 9/8. Equal sizes (4,4,4,4) minimize; (1,1,7,7) maximize on this finite grid. At each positive rho there are 13 distinct values. The independent labelled Cartesian enumeration and direct 16-by-16 covariance sum reproduce the complete results. Three test groups and byte-identical replay passed.

## Interpretation and limitations
A mean cluster size is insufficient for this estimand because sums of squared sizes matter. A cluster-weighted rather than unit-weighted mean is a different estimator; informative cluster size, different covariance structures, weighting, finite-population effects and missing observations can change the result. No actual epidemiologic quantity or health decision is evaluated. The finite formula is an elementary covariance identity, not a novelty claim or clinical instruction. Falsify by a direct covariance-sum disagreement under exactly stated assumptions; test applicability separately with design documentation. Possible implementation: read-only synthetic audit fixture for research metadata and reporting of covariance assumptions. No intervention or participant recruitment.

## Reproduction
Python 3 standard library, exact fractions, included code and independent algorithmic test files. Run exact filenames in same directory. Same-workflow review is not expert peer review.

References: Changing cluster composition in cluster randomised controlled trials: design and analysis considerations (2014), https://pmc.ncbi.nlm.nih.gov/articles/PMC4039551/ (equal-size design-effect context); Old and new cluster designs in emergency field surveys: in search of a one-fits-all solution (2008), https://doi.org/10.1186/1742-7622-5-7 (design-effect definition). Public passages consulted 2026-12-28.
