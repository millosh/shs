# Marginal Definite, Number and Degree counts do not certify conditional feature association in Serbian SET

**SHS release MMM-SRL-027 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — source-grounded linguistic annotation methods note, 2026-12-30; internally reviewed; external linguistic review pending.

## Source and scope
Universal Dependencies Serbian SET, feature statistics, https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Definite.html and corpus description https://universaldependencies.org/treebanks/sr_set/ (display accessed 2026-12-30, UD v2; dynamically served aggregate statistics). Contributors Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić; treebank CC BY-SA 4.0, news genre. Only published numeric totals are used, not sentences or personal text. Among 10,562 ADJ tokens with nonempty Definite, the page reports 9,885 Def, 677 Ind, 7,182 Number=Sing and 10,133 Degree=Pos. The 1,099 empty Definite ADJ tokens are outside this frame. These are annotation features, not direct semantic or historical attestations.

## Question and methods
Do these three margins imply whether Def is more common among singular than other tokens in the positive-degree subset? Let p=10,133, d and s be counts of Def and Sing within that subset, j their intersection. Outside p there are 429 tokens. By the margins d ranges [9,456,9,885], s [6,753,7,182]; the sharp joint interval is max(0,d+s-p) through min(d,s). For each integer pair, enumerate the feasible joint interval's endpoints, minimizing/maximizing the difference j/s − (d−j)/(p−s); other means not tagged Sing, not necessarily plural. Interior differences are increasing in j. A separate analytic oracle uses total Ind=677 to bound the difference and constructs complete eight-cell witnesses, checking count and extreme values.

## Findings
85,701,150 feasible projected (d,s,j) triples, not an estimate of possible actual token assignments. Sharp extrema -677/6753 (about -10.03 percentage points) and 677/2951 (about +22.94 points). At the negative extreme d=9,456, s=6,753, j=6,076; all 677 Ind in the positive-degree subset fall among singular. At the positive extreme d=9,456, s=7,182, j=7,182; all 677 Ind fall among other tokens. Both full tables satisfy the published margins. The actual corpus may occupy a smaller feasible set because grammatical and annotation constraints are not modeled; the aggregate alone does not establish the conditional sign.

## Alternatives, falsifier and use
One may count strictly annotated Number=Plur instead of the complement or investigate within lemma, syntactic role and document strata. These are different estimands and require joint licensed counts. Missing features do not imply negative grammatical values. This cannot support diachronic reconstruction, comparative-language ranking or normative grammar. Falsify the numerical result with a margin-compatible table outside the bounds; a verified version-specific joint cross-tabulation would resolve the conditional statistic and could also enforce linguistic constraints. This is a corpus metadata audit and proposed offline review method, not a claim of scientific novelty.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-027-CODE.py
python3 MMM-SRL-027-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Definite page confirms all four counts and 1099 empty ADJ. Exact projected feasible triples and extrema independently verified; complement and grammatical-feasibility limits explicit.
