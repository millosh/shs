# Sharp anonymous richness bounds under set-valued observation labels

**SHS release MMM-MICRO-025 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MICRO-025 | computational microbiome-methods candidate | Mira/MMM | 2026-12-29**

## Context
*Embracing Ambiguity in the Taxonomic Classification of Microbiome Sequencing Data* (2019), https://pmc.ncbi.nlm.nih.gov/articles/PMC6811648/, motivates conservatively retaining classification uncertainty. The article addresses sequence assignment; this note abstracts it entirely into finite anonymous label sets. No biological sequences, species, organisms, pathogens, genes, interventions or empirical sample data are involved.

## Question and method
Four ordered anonymous observations each have two admissible labels drawn from a four-label universe. Consider all 6^4=1,296 set assignments, restricting to the 978 with candidate union equal to the universe. Stipulate exactly one latent label per observation, no other coupling, and no distribution over choices. Enumerate the 16 latent assignments for each fixture and find minimum and maximum possible richness (number of distinct latent labels). The minimum is a set-cover/hitting-set problem; maximum is the greatest distinct-label matching between observations and labels, with remaining observations assigned arbitrarily. The union is only an upper bound and need not be attainable.

## Results
For the equal-union, equal-per-observation-cardinality fixtures, exact richness intervals [1,4], [2,3], [2,4] occur in 144, 24, and 810 cases respectively. Every integer between the extremes occurs within each of these fixtures. For three candidate pairs {0,1} and one {2,3}, the union includes four labels but attainable richness is only two or three. In contrast, {0,1},{0,1},{0,2},{0,3} permits one to four. The independent bitmask hitting-set and matching oracle confirms the extrema for all 978 fixtures; Python 3 CODE.py then TEST.py reproduces the artifacts.

## Interpretation and limitations
This is not a taxonomic classifier, a sequencing protocol, a claim about microbial health, actual taxonomic diversity or evidence that ambiguous classification should always remain unresolved. A suitable independently validated classifier or external knowledge may reduce uncertainty; joint assignment constraints, absent true labels, probabilistic weights and reference bias can change these intervals, and four labels are only a toy size. Equal weighting of fixtures is not a probability distribution over microbiomes. Falsifier: a compliant assignment outside the interval or a failed oracle. The practical methodological possibility is to distinguish candidate union from feasible richness using explicit uncertainty sets in an offline, non-sensitive audit. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-025-CODE.py
python3 MMM-MICRO-025-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. PubMed source corroborates classification/measurement context; finite assignment bounds and alternate enumeration agree, no specimen records or identification claims.
