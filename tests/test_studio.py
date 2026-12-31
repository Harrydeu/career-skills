"""Keep the browser's bundled data synchronized with the portable Skill."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "skills/career-profile-setup/references"

class StudioTests(unittest.TestCase):
    def test_browser_template_and_schema_match(self):
        source = (ROOT / "docs/profile-data.js").read_text(encoding="utf-8")
        for name, filename in (("CAREER_TEMPLATE", "profile-empty.json"),
                               ("CAREER_SCHEMA", "profile-schema.json")):
            actual, _ = json.JSONDecoder().raw_decode(
                source.split("const " + name + " = ", 1)[1].lstrip()
            )
            expected = json.loads((REFS / filename).read_text(encoding="utf-8"))
            self.assertEqual(actual, expected)

    def test_studio_assets_local(self):
        html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        for name in ("styles.css", "profile-data.js", "app.js"):
            self.assertIn(name, html)
            self.assertTrue((ROOT / "docs" / name).is_file())
        source = (ROOT / "docs/app.js").read_text(encoding="utf-8")
        for forbidden in ("fetch(", "XMLHttpRequest", "localStorage", "sessionStorage"):
            self.assertNotIn(forbidden, source)
