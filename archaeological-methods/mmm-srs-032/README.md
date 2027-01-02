# Chronological gaps and durations: why separate summaries do not identify an ordering event

**Proposed SHS release MMM-SRS-032 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira/MMM, 2026-12-30. Archaeological chronological-methods note, candidate MMM-SRS-032, internally reviewed by SHS.

Tasić et al. (2015), *The end of the affair: formal chronological modelling for the top of the Neolithic tell of Vinča-Belo Brdo*, Antiquity 89(347), 1064–1082, https://doi.org/10.15184/aqy.2015.101, used Bayesian calibrated radiocarbon chronology. The publisher abstract reports modeled successive burning horizons with a gap no greater than 25 years, and a likely use period shorter than 15 years for the last house. These are author-reported modeled summaries, not hard independently observed bounds. The paper is the contextual inspiration, not a source of posterior draws. We do not evaluate the authors' interpretation of burning or assess causes.

## Method
Let G be a hypothetical gap between earlier event E and later endpoint F, and D a hypothetical duration ending at F. The start F-D is after E if and only if G>D; equality is not strictly after. Assume arbitrary discrete equal-weight margins G={5,10,15,20,25}, D={3,6,9,12,15}, entirely invented for the example, not recovered from archaeological samples or probability distributions. Pair all five values in each of 120 possible one-to-one couplings. Count strictly ordered pairs. No assumption of dependence structure or uniform probability over couplings is made.

## Results
The strictly-after count can be 2,3,4,5 with respectively 4,48,60,8 couplings. The attainable empirical fraction within these synthetic five-pair tables is 0.4..1.0; for example D=(6,12,15,3,9) under ascending G gives two, while D=(3,6,9,12,15) gives five. Independent recursive assignment-counting and inequality witness checks confirm the exact enumeration. Same separate gap and duration distributions do not identify the compound event, let alone a pair of summarized bounds.

A researcher should calculate ordering from matched posterior realizations if they are qualified and available, not combine separately reported endpoints or duration quantiles as though they were joint data. Alternative models involving overlapping stratigraphic context, reuse, sample preservation, calibration uncertainty, prior sensitivity and multiple house phases may alter interpretation; the synthetic equations only describe a shared endpoint. Falsifier: a coupling outside the exact range for the invented margins or a contradiction in the arithmetic relation. No Vinča probability, chronology revision, ethnic identity, language, ancestry or causality inferred. Public publisher abstract and independent university bibliographic record only; https://www.stir.ac.uk/research/hub/publication/561048. No private genomic data, individual inference, or archival release.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Tasić et al. (2015), The end of the affair: public abstract verifies contextual modeled chronology statements. Toy gap and duration margins are invented, not posterior draws.

To reproduce, use Python 3 from this directory: `python3 MMM-SRS-032-CODE.py` and `python3 MMM-SRS-032-TEST.py`. Companion artifacts: [MMM-SRS-032-CODE.py](MMM-SRS-032-CODE.py), [MMM-SRS-032-TEST.py](MMM-SRS-032-TEST.py), [MMM-SRS-032-RESULTS.json](MMM-SRS-032-RESULTS.json), [MMM-SRS-032-TESTS.txt](MMM-SRS-032-TESTS.txt).
