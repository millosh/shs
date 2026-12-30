#!/usr/bin/env python3
import importlib.util,json,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("bib",Path(__file__).with_name("render-bibliography.py"))
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)

class TestBibliography(unittest.TestCase):
    def test_urls(self):
        self.assertEqual(b.canonical("https://doi.org/10.1234/ABC."),"doi:10.1234/abc")
        self.assertEqual(b.canonical("https://example.edu/p?utm_source=x#part"),b.canonical("http://example.edu/p"))
        self.assertIsNone(b.canonical("https://chatgpt.com/library?file_id=private"))
        self.assertIsNone(b.canonical("https://example.org/?token=private"))
    def test_markdown_observation(self):
        notes=b.observations("## Sources\n[doi:10.1234/foo](https://pubmed.ncbi.nlm.nih.gov/123/) and https://doi.org/10.1234/foo.\n```\nhttps://example.org/internal\n```")
        self.assertEqual(len(notes),2)
        self.assertEqual(len({n['source_id'] for n in notes}),1)
        self.assertEqual(notes[0]['context'],"citation-context")
    def test_live_catalogue(self):
        cat=json.loads((b.ROOT/"research-index.json").read_text())
        records,subs=b.read_catalog(cat)
        e=json.loads((b.BIB/"registry/observations.json").read_text())["articles"]
        cur=json.loads((b.BIB/"registry/curation.json").read_text())
        self.assertEqual(set(records),set(e))
        output=b.render(cat,e,cur)
        self.assertEqual(output,b.render(cat,e,cur))
        src=json.loads(output["bibliography/registry/sources.json"])["sources"]
        self.assertEqual(len(src),len({s["key"] for s in src.values()}))
        self.assertTrue(all(a in records for s in src.values() for a in s["articles"]))
        for subject in subs: self.assertIn("bibliography/fields/"+subject+"/bibliography.org",output)
        for f in cat['sections']: self.assertIn("bibliography/fields/"+f['slug']+"/bibliography.org",output)

if __name__=="__main__": unittest.main()
