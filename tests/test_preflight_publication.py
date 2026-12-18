import importlib.util
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "scripts" / "preflight-publication.py"
SPEC = importlib.util.spec_from_file_location("preflight_publication", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class PreflightTests(unittest.TestCase):
    def make_repo(self, names):
        root = Path(tempfile.mkdtemp())
        (root / "pendientes").mkdir()
        (root / "entries").mkdir()
        for name in names:
            (root / "pendientes" / name).write_text("draft\n", encoding="utf-8")
        return root

    def test_accepts_contiguous_queue(self):
        root = self.make_repo(["261-uno-2026-12-18.md", "262-dos-2026-12-19.md"])
        self.assertEqual(MODULE.check(root, date(2026, 12, 18)), [])

    def test_rejects_gap(self):
        root = self.make_repo(["261-uno-2026-12-18.md", "263-tres-2026-12-20.md"])
        errors = MODULE.check(root, date(2026, 12, 18))
        self.assertTrue(any("hueco" in error for error in errors))

    def test_rejects_pending_already_published(self):
        root = self.make_repo(["260-vida-despues-contrasena-2026-12-17.md"])
        (root / "entries" / "260-vida-despues-contrasena-2026-12-17.md").write_text("published\n", encoding="utf-8")
        errors = MODULE.check(root, date(2026, 12, 18))
        self.assertTrue(any("ya existe" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
