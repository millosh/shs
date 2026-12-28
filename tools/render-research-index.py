#!/usr/bin/env python3
"""Render and validate SHS's public disciplinary README from its catalog."""
import argparse
import json
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "research-index.json"
README = ROOT / "README.md"


def slug(title):
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def render(catalog, check_links=False):
    if catalog["schema"] != "shs.research-catalog.v1":
        raise ValueError("Unsupported research catalog schema")
    sections = catalog["sections"]
    paths, identifiers, slugs, totals = set(), set(), set(), []
    for section in sections:
        anchor = section["slug"]
        if anchor != slug(section["title"]) or anchor in slugs:
            raise ValueError(f"Invalid or duplicate field anchor: {anchor}")
        slugs.add(anchor)
        count = 0
        for sub in section["subsections"]:
            if not sub["articles"]:
                raise ValueError(f"Empty subsection: {sub['title']}")
            for article in sub["articles"]:
                identifier, path, title = (article[k] for k in ("id", "path", "title"))
                target = PurePosixPath(path)
                if (not path or target.is_absolute() or ".." in target.parts
                        or identifier in identifiers or path in paths
                        or any(c in title for c in "\n\r[]")
                        or not title.strip()):
                    raise ValueError(f"Invalid or duplicate article: {article}")
                paths.add(path)
                identifiers.add(identifier)
                count += 1
                if check_links:
                    article_file = ROOT / target
                    if path.endswith("/"):
                        article_file /= "README.md"
                    if not article_file.is_file():
                        raise ValueError(f"Missing article: {path}")
                    first_title = next((line[2:] for line in article_file.read_text(
                        encoding="utf-8").splitlines() if line.startswith("# ")), None)
                    if first_title != title:
                        raise ValueError(f"Title mismatch for {path}: {first_title!r}")
        if not count:
            raise ValueError(f"Empty field: {anchor}")
        totals.append(count)

    lines = [
        "# SHS",
        "",
        "Source-traceable research infrastructure and open intellectual work across the sciences, humanities and social sciences.",
        "",
        f"**{len(paths)} research notes across {len(sections)} fields** · [Essays]({catalog['essays_path']}) · [CC0 1.0](LICENSE)",
        "",
        "## Browse by discipline",
        "",
        "| Research field | Notes |",
        "| :--- | ---: |",
    ]
    for section, count in zip(sections, totals):
        lines.append(f"| [{section['title']}](#{section['slug']}) | {count} |")
    lines.extend([
        "",
        "Each note appears once, under the discipline of its central research question rather than its originating project or computational method. Cross-disciplinary topics are recorded in the [machine-readable research catalog](research-index.json).",
        "",
        "## Essays",
        "",
        "[Essays — canonical development home](essays/). Interpretive and reflective writing is maintained separately from research notes.",
        "",
        "---",
        "",
    ])
    for section, count in zip(sections, totals):
        lines += [f"## {section['title']}", ""]
        for sub in section["subsections"]:
            lines += [f"### {sub['title']}", ""]
            lines += [f"- [{a['title']}]({a['path']})" for a in sub["articles"]]
            lines += [""]
    lines += [
        "---",
        "",
        "## Research status and reuse",
        "",
        "The papers distinguish established results, documented source claims, models, synthetic experiments and open questions. The MMM notes have received SHS editorial and reproducibility review; this is not external peer review. See individual papers for the available evidence, methods, limitations and accompanying code or data.",
        "",
        "Original publicly released SHS text, software and data are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). Third-party material retains its own rights.",
        "",
        "## Maintaining the index",
        "",
        "Existing publication paths are stable, including legacy directory names. For a new qualified paper, add its identifier, exact title, relative path, primary field, subsection and any secondary topics to [research-index.json](research-index.json). Reuse a specific subject when appropriate; add a new field only when the research question warrants it. Regenerate the README in the same commit with:",
        "",
        "```sh",
        "python3 tools/render-research-index.py",
        "python3 tools/render-research-index.py --check",
        "```",
        "",
        "The check confirms the generated index, unique IDs and paths, the existence of each linked article, and its exact title.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify current README and article links")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    rendered = render(catalog, check_links=args.check)
    if args.check:
        if README.read_text(encoding="utf-8") != rendered:
            parser.exit(1, "README differs from the research catalog; regenerate it.\n")
    else:
        README.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
