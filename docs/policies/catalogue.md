# SHS research catalogue policy

[Research documentation](../index.md) · [Catalogue views](../catalogue/index.md)

## 1. Scientific organization

The canonical machine-readable registry is [research-index.json](../../research-index.json). All generated lists, counts and bibliographic exports are views of that registry. The text, code, evidence and data associated with a work remain at its existing publication path. Preserve an established identifier even when its classification or title is revised; never assign a second identifier merely because a work spans several disciplines.

Classify each work by the primary scientific question, then by an appropriate subfield. Secondary topics, keywords and explicit research-program affiliations may describe interdisciplinary relationships without duplicating a canonical record. Identifier series support navigation, but an identifier alone does not establish a research program, date, authorship or priority.

### Document type

The type records the function of the document rather than a judgement about its scientific merit.

| Value | Function |
| --- | --- |
| research-note | Preliminary or bounded result, observation, hypothesis or conceptual development |
| working-paper | Substantial contribution still being developed |
| research-paper | Complete research contribution presented for scrutiny |
| review-paper | Critical or systematic synthesis of existing literature |
| methodological-paper | Development or assessment of research methods |
| technical-report | Technical implementation, experiment or result documentation |
| position-paper | Explicit theoretical or methodological position |
| dataset-descriptor | Description and provenance of a research dataset |
| software-descriptor | Description, availability and reproducibility of research software |

### Publication and review

Publication status and review status are independent. A public repository release is not a journal publication, a claim of novelty or evidence of external peer review.

Publication lifecycle values: `draft`, `internally-reviewed`, `publicly-available`, `submitted`, `under-review`, `published`, `superseded`, `withdrawn`.

Review evidence values: `not-recorded`, `not-reviewed`, `internal-review`, `external-review-pending`, `externally-peer-reviewed`. Record the evidence supporting a review claim in the work or its versioned review record. Internal reproducibility checks, including same-author tests, are not substitutes for external disciplinary evaluation.

For historical records the existing catalogue designation (research note, publicly available) is retained by default. Missing review data is represented as not recorded in the catalogue; do not infer that a work was not reviewed. Where possible, enrich legacy records from the actual public document and its verified release record.

## 2. Canonical metadata

The [JSON Schema](../../tools/research-index.schema.json) documents the existing catalogue and its optional enrichment fields. The renderer additionally enforces unique identifiers and resolved article targets, validates relative paths, dates, enumerations and internal relationships, and rejects supersession cycles.

Required for every record:

- Stable internal identifier, exact title and stable relative publication path.
- Primary discipline and subfield, established by its position in the registry.
- Secondary topics (an empty array is allowed).

Recommended when supported by evidence:

- Document type and publication status, with review status stated separately.
- Authors and contributors, in their own documented spelling; organizational authors may use a literal name. Contributors and AI assistance must not be silently upgraded to authorship.
- Version, creation date, last substantive update and issue date (ISO 8601 dates). A release date is not necessarily a creation date.
- Abstract, keywords, explicit research-program affiliations, license and DOI if assigned.
- `related_works` and `supersedes`: existing SHS identifiers, with a reason and supporting evidence in the corresponding work.

A person can be expressed as `{"family": "Family name", "given": "Given name"}` or an organizational author as `{"literal": "Organization"}`. Add only values supported by the source. Do not use a guessed year, creator, version, DOI or peer-review label to fill a missing field. Preserve unknown metadata rather than treating it as false or zero.

## 3. Scientific integrity and reproducibility

- Distinguish observation, data, established knowledge, source claims, mathematical deductions, models, synthetic experiments, interpretations and open research questions.
- State what a result does and does not establish. Report assumptions, uncertainty, limitations, alternative explanations, negative findings and contradictory evidence when relevant.
- Cite primary sources and identify their edition, version or retrieval context where it affects interpretation. Identify derived data and processing steps.
- Document the research question, method, input provenance, parameters, dependencies and reproducible procedure appropriate to the work. Provide openly reusable artifacts when authorized.
- Do not publish private sources, credentials, personal information, unsupported claims of original authorship or third-party materials without appropriate rights.
- Preserve scientific corrections and supersession history. Do not silently erase an earlier result or alter its identifier; document material changes in the work and repository history.
- Separate interpretive and reflective essays from the research catalogue. Cross-reference them as appropriate.

These rules aim to support the FAIR principles (findability, accessibility, interoperability and reuse), while recognizing that open access alone does not establish scientific validity.

## 4. Citation and bibliographic metadata

Use the work's exact title, stable SHS identifier, documented authorship, version and date, and the stable publication path. Where an external DOI has been assigned, include it. For verifiable snapshots cite a specific repository commit or archived release instead of relying only on the mutable default branch.

The generated [BibTeX](../bibliography/shs-catalogue.bib) and [CSL-JSON](../bibliography/shs-catalogue.json) describe the SHS corpus itself. They do not replace a work's source bibliography. Missing authors and dates remain absent in exports. A repository-wide bibliography of external research should contain independently identified and verified sources, not guessed records extracted from filenames. See [bibliographic export notes](../bibliography/README.md).

Original publicly released SHS materials are dedicated under [CC0 1.0 Universal](../../LICENSE); third-party source rights and any explicitly documented exceptions remain unaffected.

## 5. Publication and maintenance workflow

1. Review whether material is authorized for public release and record its evidence and limits.
2. Add or amend the work, then update its single canonical research-index entry. Keep original paths and identifiers stable.
3. Generate **all** views from the repository root; do not edit generated Markdown or bibliographic exports individually.

   ```sh
   python3 tools/render-research-index.py
   python3 tools/render-research-index.py --check
   ```

4. Review the diff, run the tests, and include the canonical registry, generated views and any new or changed work in the same commit.

   ```sh
   python3 -m unittest discover -s tools -p 'test_*.py'
   ```

The full check verifies the exact article title and path, as well as every generated page and export. For source-only staging that has no complete article tree, `--check --index-only` verifies generated views only; it must not be represented as a full link or title check. When a generated discipline or series is retired, inspect and remove its obsolete generated page as part of the same change. Never remove editorial documentation automatically.

The renderer's `render(catalog)` function is kept for compatibility and returns only the root README. Publication automation must use `render_pages(catalog)` or the command-line generator to include **every** generated view in its commit. If a disciplinary page becomes difficult to read, partition it by stable subfield headings rather than expanding the root README.
