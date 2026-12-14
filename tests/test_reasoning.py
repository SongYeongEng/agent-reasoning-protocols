import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
import reasoning

ROOT = Path(__file__).resolve().parents[1]

class TestReasoning(unittest.TestCase):
    def setUp(self):
        self.report = json.loads((ROOT / "examples/cache-report.json").read_text())

    def test_example(self):
        self.assertEqual(reasoning.validate(self.report), [])

    def test_missing_evidence(self):
        self.report["claims"][0]["level"] = "known"
        self.assertTrue(reasoning.validate(self.report))

    def test_evidence_reference(self):
        self.report["claims"][0].update(level="supported", evidence=["example.py:42"])
        self.assertEqual(reasoning.validate(self.report), [])

    def test_malformed_level(self):
        self.report["claims"][0]["level"] = []
        self.assertTrue(reasoning.validate(self.report))

    def test_missing_verification(self):
        self.report["verification"] = []
        self.assertTrue(reasoning.validate(self.report))

    def test_invalid_workflow(self):
        self.report["workflow"] = {}
        self.assertTrue(reasoning.validate(self.report))

    def test_nonobject(self):
        self.assertTrue(reasoning.validate([]))

    def test_catalog_and_skills(self):
        data = reasoning.catalog()
        self.assertEqual(len(data["steps"]), 12)
        for name, steps in data["workflows"].items():
            self.assertTrue(set(steps) <= data["steps"].keys())
            self.assertIn(f"name: {name}", (ROOT / "skills" / name / "SKILL.md").read_text())

    def test_render(self):
        result = reasoning.render("full-audit", "Investigate a timeout")
        self.assertIn("Investigate a timeout", result)
        self.assertIn("12. hard-judgment", result)

    def test_cli_validate(self):
        result = subprocess.run([sys.executable, str(ROOT / "reasoning.py"), "validate", str(ROOT / "examples/cache-report.json")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("not independently verified", result.stdout)

if __name__ == "__main__":
    unittest.main()
