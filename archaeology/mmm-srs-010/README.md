# Pooled chronological bin counts can conceal shared temporal occupancy across archaeological contexts

**SHS release MMM-SRS-010 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRS-010 — 29 December 2026 — synthetic archaeological methods note; SHS internal review completed; external disciplinary review pending.

Bulatović and Vander Linden (2017), Absolute Dating of Copper and Early Bronze Age Levels at the Eponymous Archaeological Site Bubanj (Southeastern Serbia), Radiocarbon 59:1047–1065, https://doi.org/10.1017/RDC.2017.28, present ten radiocarbon dates and discuss difficulty obtaining samples from secure contexts after earlier research and site destruction. Public abstract consulted; no individual dates or site data used. The example motivates preserving context association; does not reproduce their chronological analysis.

For two anonymous contexts with three distinguishable records each, assign six abstract records to three temporal bins with exactly two records per bin pooled. There are 6!/(2!)³=90 assignments. Count bins occupied by both contexts. One shared bin occurs in 54 assignments, three shared bins in 36; two is impossible because the context counts sum to three. Explicit enumeration is independently checked by summing multinomial allocation counts for context A counts a_i≤2 summing to three and context B counts 2−a_i. Counts are not probabilities of actual archaeological events. A pooled occupancy diagram cannot identify cross-context overlap even in this deterministic setting. Shared bins do not establish actual contemporaneity, contact, causal influence or same material culture.

The bins are synthetic, not calibrated radiocarbon dates; real sampling, deposition, preservation, temporal widths and correlated calibration uncertainties may alter the interpretation. Alternative: retain raw context metadata, full calibrated distributions and source-critical stratigraphy, or report nonidentifiability. Falsifier: alternate exact count differs; real data might eliminate some allocations. No ethnicity, ancestry, linguistic, individual or population ranking inference. Same-author numerical validation, independent archaeology review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-010-CODE.py
python3 MMM-SRS-010-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Cambridge abstract and author manuscript confirm the ten dates and difficulties of secure contexts. Synthetic assignment enumeration and multinomial oracle agree; no actual chronology reconstructed.
