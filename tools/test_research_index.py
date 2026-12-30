"""Deterministic tests for catalogue structure, views, links and metadata."""
import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

P = Path(__file__).with_name("render-research-index.py")
spec = importlib.util.spec_from_file_location("renderer", P)
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


def fixture():
    return {
        "schema": "shs.research-catalog.v1", "description": "Synthetic fixture",
        "essays_path": "essays/", "sections": [{
            "title": "Test discipline", "slug": "test-discipline", "subsections": [
                {"title": "Subfield", "articles": [
                    {"id": "MMM-TEST-001", "title": "Example & evidence", "path": "example/one/",
                     "secondary_topics": ["topic"], "issued": "2026-01-01",
                     "type": "working-paper", "status": "submitted", "review_status": "internal-review",
                     "authors": [{"family": "Example", "given": "A."}], "version": "0.1.0",
                     "programs": ["Synthetic program"]},
                    {"id": "MMM-TEST-100", "title": "Undated example", "path": "example/two.md",
                     "secondary_topics": [], "related_works": ["MMM-TEST-001"]},
                ]}]}]
    }


class CatalogueTest(unittest.TestCase):
    def entries(self, catalog):
        return catalog["sections"][0]["subsections"][0]["articles"]

    def test_determinism_and_views(self):
        c = fixture()
        outputs = r.render_pages(c)
        self.assertEqual(outputs, r.render_pages(copy.deepcopy(c)))
        self.assertIn("2 research records across 1 disciplines", outputs["README.md"])
        self.assertNotIn("Example & evidence", outputs["README.md"])
        self.assertIn("../../example/one/README.md", outputs["docs/disciplines/test-discipline.md"])
        self.assertIn("MMM-TEST-001", outputs["docs/disciplines/test-discipline.md"])
        self.assertIn("Synthetic program", outputs["docs/catalogue/by-program.md"])
        self.assertIn("1 dated records; 1 records without explicit issue date", outputs["docs/catalogue/chronology.md"])
        self.assertIn("docs/catalogue/series/mmm-test-000-099.md", outputs)
        self.assertIn("docs/catalogue/series/mmm-test-100-199.md", outputs)
        csl = json.loads(outputs["docs/bibliography/shs-catalogue.json"])
        self.assertEqual(len(csl), 2)
        self.assertEqual(csl[0]["issued"]["date-parts"], [[2026, 1, 1]])
        self.assertEqual(csl[0]["author"][0]["family"], "Example")
        self.assertNotIn("author", csl[1])
        self.assertNotIn("issued", csl[1])
        self.assertIn(r"Example \& evidence", outputs["docs/bibliography/shs-catalogue.bib"])

    def test_reject_bad_paths_and_duplicates(self):
        for value in ("../escape", "/absolute", "example/../one", "example//one", "docs/index.md"):
            with self.subTest(value=value):
                c = fixture()
                self.entries(c)[0]["path"] = value
                with self.assertRaises(ValueError):
                    r.validate(c)
        c = fixture()
        self.entries(c)[1]["id"] = self.entries(c)[0]["id"]
        with self.assertRaises(ValueError):
            r.validate(c)
        c = fixture()
        self.entries(c)[1]["path"] = "example/one/README.md"
        with self.assertRaises(ValueError):
            r.validate(c)

    def test_reject_invalid_metadata(self):
        for key, value in (("issued", "2026-02-30"), ("type", "unsupported"),
                           ("review_status", "reviewed-somehow"), ("related_works", ["UNKNOWN"]),
                           ("authors", [{"given": "No identity"}])):
            with self.subTest(key=key, value=value):
                c = fixture()
                self.entries(c)[0][key] = value
                with self.assertRaises(ValueError):
                    r.validate(c)

    def test_supersession_cycle(self):
        c = fixture()
        a, b = self.entries(c)
        a["supersedes"] = [b["id"]]
        b["supersedes"] = [a["id"]]
        with self.assertRaisesRegex(ValueError, "Cyclic"):
            r.validate(c)

    def test_real_title_check_with_fixture_files(self):
        c = fixture()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "example/one").mkdir(parents=True)
            (root / "example/one/README.md").write_text("# Example & evidence\n", encoding="utf-8")
            (root / "example/two.md").write_text("# Undated example\n", encoding="utf-8")
            r.validate(c, check_links=True, root=root)
            (root / "example/two.md").write_text("# Different\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Title mismatch"):
                r.validate(c, check_links=True, root=root)

    def test_canonical_catalog(self):
        c = json.loads(r.CATALOG.read_text(encoding="utf-8"))
        records = r.validate(c)
        generated = r.render_pages(c)
        csl = json.loads(generated["docs/bibliography/shs-catalogue.json"])
        self.assertEqual({x["id"] for x in csl}, {a["id"] for _, _, a in records})
        for section, _, article in records:
            p = r.discipline_path(section)
            self.assertIn(f'`{article["id"]}`', generated[p])


if __name__ == "__main__":
    unittest.main()
