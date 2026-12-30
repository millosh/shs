# SHS bibliographic exports

[Catalogue views](../catalogue/index.md) · [Research and catalogue policy](../policies/catalogue.md)

The generated exports enumerate the research records in the canonical catalogue:

- [BibTeX](shs-catalogue.bib) — citation keys are stable SHS identifiers.
- [CSL-JSON](shs-catalogue.json) — structured citation metadata for reference managers and citation processors.

These are corpus references, not a consolidated bibliography of the external sources cited by SHS. Titles and identifiers match the canonical catalogue. URLs currently refer to each work in the default branch; cite a commit-pinned URL or archived version when reproducibility requires a fixed snapshot.

The legacy registry does not consistently record author names, issue dates, versions, or DOIs. The exports omit those fields rather than infer them. Consult the individual work and its verified release metadata before constructing a formal academic citation. A project-wide citation file with verified creator attribution can be added once that attribution is established.

Regenerate both exports with the same command as the documentation: `python3 tools/render-research-index.py`.
