import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from curador_linguas.core import chart_svg, curate, curate_item, demo_items
from curador_linguas.web import I18N, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

def item(**kw):
    base = {"id": "x", "title": "Fictional collection X",
            "language_label": "language name as provided by the community (placeholder)",
            "authorization": "documented", "provenance": "Fictional note",
            "access": "public", "format": "audio (fictional)",
            "metadata_fields_done": 9, "metadata_fields_total": 10,
            "community_review": True}
    base.update(kw); return base

class TestCurationRule(unittest.TestCase):
    def test_ready_when_all_conditions_met(self):
        self.assertEqual(curate_item(item())["state"], "ready")
    def test_ready_at_exactly_70_percent(self):
        self.assertEqual(curate_item(item(metadata_fields_done=7))["state"], "ready")
    def test_restricted_never_ready(self):
        for access in ("restricted", "community-only"):
            r = curate_item(item(access=access, metadata_fields_done=10))
            self.assertEqual(r["state"], "restricted")
            self.assertIn("access_not_public", r["reasons"])
    def test_without_documented_authorization_never_ready(self):
        for auth in ("pending", "unknown"):
            r = curate_item(item(authorization=auth, metadata_fields_done=10))
            self.assertEqual(r["state"], "on_hold")
            self.assertIn("authorization_not_documented", r["reasons"])
    def test_without_community_review_never_ready(self):
        r = curate_item(item(community_review=False, metadata_fields_done=10))
        self.assertEqual(r["state"], "on_hold")
        self.assertIn("community_review_missing", r["reasons"])
    def test_below_70_on_hold(self):
        r = curate_item(item(metadata_fields_done=6))
        self.assertEqual(r["state"], "on_hold")
        self.assertIn("metadata_below_70", r["reasons"])
    def test_public_showcase_excludes_restricted(self):
        s = curate([item(id="a"), item(id="b", access="community-only"),
                    item(id="c", access="restricted")])
        self.assertEqual([x["id"] for x in s["public_showcase"]], ["a"])
    def test_demo_counts_and_average(self):
        s = curate(demo_items())
        self.assertEqual(s["by_state"], {"ready": 2, "on_hold": 2, "restricted": 2})
        self.assertEqual(s["average_completeness_pct"], 75.0)
        self.assertEqual(s["date"], "2026-12-17")
    def test_demo_is_explicitly_fictional(self):
        for it in demo_items():
            self.assertIn("Fictional", it["title"])
            self.assertIn("placeholder", it["language_label"])
    def test_validation(self):
        with self.assertRaises(ValueError): curate([])
        with self.assertRaises(ValueError): curate([item(authorization="maybe")])
        with self.assertRaises(ValueError): curate([item(access="open")])
        with self.assertRaises(ValueError): curate([item(metadata_fields_done=11)])
        with self.assertRaises(ValueError): curate([item(), item()])
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_items()), chart_svg(demo_items()))
        self.assertIn("never shown", chart_svg(demo_items()))

class TestTrilingual(unittest.TestCase):
    def test_same_keys_all_languages(self):
        self.assertEqual(set(I18N), {"en", "pt", "es"})
        keys = set(I18N["en"])
        self.assertEqual(set(I18N["pt"]), keys)
        self.assertEqual(set(I18N["es"]), keys)
        for lang in I18N.values():
            self.assertTrue(all(v.strip() for v in lang.values()))
    def test_page_selector_and_storage(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn("ara1370-lang", PAGE)
        self.assertIn("document.documentElement.lang", PAGE)
    def test_readmes_exist_and_link(self):
        texts = {}
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                texts[name] = f.read()
            self.assertIn("assets/demo.gif", texts[name])
            self.assertIn("assets/logo.svg", texts[name])
        self.assertIn("README.pt-BR.md", texts["README.md"])
        self.assertIn("README.es.md", texts["README.md"])
        self.assertIn("README.md", texts["README.pt-BR.md"])
        self.assertIn("README.md", texts["README.es.md"])
    def test_example_file_curates(self):
        with open(os.path.join(ROOT, "exemplo/acervo.json"), encoding="utf-8") as f:
            s = curate(json.load(f)["items"])
        self.assertEqual(s["count"], 6)

if __name__ == "__main__":
    unittest.main()
