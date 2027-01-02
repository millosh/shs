# Count of possible archive record matches does not identify the invariant associations

**Proposed SHS release MMM-MAIN-151 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira/MMM, 2026-12-30, historical provenance methods candidate MMM-MAIN-151; noncommercial, internally reviewed by SHS.

## Documentary motivation
Harvard Center for Hellenic Studies, Milman Parry Collection, https://www-current.chs.harvard.edu/milman-parry-collection/; Harvard Library guide, https://guides.library.harvard.edu/slavicstudies/milman_parry; and collection digitization overview https://mpc.chs.harvard.edu/the-library-digital-initiative/ (consulted 2026-12-30). The collection documents South Slavic oral literature and includes sound carriers, transcriptions and dictated texts; the catalog provides access to selected digital records. Distinguish carrier, event, transcription, catalog record, collector, performer and language. Credit performers and collectors; no actual recordings, textual variants, music, lyrics or identities reproduced.

## Conditional finite model
Suppose four anonymous records of one type and four of another have uncertain admissible links, and exactly one bijection is assumed to hold. This is an artificial data-quality model, not a description of the Harvard catalog: real records may be one-to-many or many-to-one. Count all complete bijections and links contained in every bijection. For every one of 65,536 4×4 binary compatibility matrices, enumerate 24 candidate permutations. There are 37,823 feasible matrices; 24,791 have multiple matchings. Group feasible matrices by number of admissible links and number of perfect matchings. In 11 of 38 groups, the count of invariant links varies. For seven allowed links and two perfect matchings, example row-major bit masks 4813 and 5804 have respectively two and one forced links. Independent recursive row assignment verifies the full histogram. Thus even the number of legitimate complete alternatives cannot identify how much exact association is stable.

## Interpretation
This is about stable assignment despite ambiguity, not about finding a first attestation or counting documents as independent traditions. Metadata compatibility is only an explicit hypothesis; reliable immutable record IDs and typed provenance may instead settle the association. Other mappings, missing records, archival rights and unequal probabilities invalidate the simple model. Falsifier: independent enumeration disagrees, or provenance shows the bijection assumption inapplicable for the intended case. Offline metadata reconciliation can flag forced associations conditional on the model, and report all alternatives elsewhere; no automatic attribution, public distribution or claims about historical performances.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Harvard Milman Parry Collection and Library guide: archival metadata and separately preserved oral-literature records; no actual record associations used.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-151-CODE.py` and `python3 MMM-MAIN-151-TEST.py`. Companion artifacts: [MMM-MAIN-151-CODE.py](MMM-MAIN-151-CODE.py), [MMM-MAIN-151-TEST.py](MMM-MAIN-151-TEST.py), [MMM-MAIN-151-RESULTS.json](MMM-MAIN-151-RESULTS.json), [MMM-MAIN-151-TESTS.txt](MMM-MAIN-151-TESTS.txt).
