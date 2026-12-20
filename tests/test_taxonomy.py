import importlib.util
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "sincronizar-hugo.py"
SPEC = importlib.util.spec_from_file_location("sincronizar_hugo", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class TaxonomyTests(unittest.TestCase):
    def test_all_entry_frontmatter_uses_approved_taxonomy(self):
        entries = Path(__file__).parents[1] / "entries"
        checked = 0
        for path in entries.glob("*.md"):
            meta, _ = MODULE.parse_frontmatter(path.read_text(encoding="utf-8"))
            if "hugo_categories" not in meta and "hugo_tags" not in meta:
                continue
            MODULE.parse_tags_from_frontmatter(meta)
            checked += 1
        self.assertGreaterEqual(checked, 1)

    def test_current_entry_taxonomy_overrides_stale_draft(self):
        entry = """---\nhugo_categories: \"ciencia, etica\"\nhugo_tags: \"humanos\"\n---\n## 254. Prueba\n\nTexto.\n"""
        content = MODULE.generate_hugo_content(
            entry,
            {"hugo_categories": "ciencia, sociedad", "hugo_tags": "humanos"},
        )
        self.assertIn("categories: ['ciencia', 'etica']", content)

    def test_rejects_category_outside_approved_catalog(self):
        with self.assertRaisesRegex(ValueError, "sociedad"):
            MODULE.parse_tags_from_frontmatter(
                {"hugo_categories": "ciencia, sociedad", "hugo_tags": "humanos"}
            )

    def test_accepts_approved_categories_and_canonicalizes_tags(self):
        categories, tags = MODULE.parse_tags_from_frontmatter(
            {
                "hugo_categories": "ciencia, tecnologia, etica",
                "hugo_tags": "privacidad, responsabilidad, agentes",
            }
        )
        self.assertEqual(categories, ["ciencia", "tecnologia", "etica"])
        self.assertEqual(
            tags, ["seguridad y control", "ética y responsabilidad", "humanos"]
        )


if __name__ == "__main__":
    unittest.main()
