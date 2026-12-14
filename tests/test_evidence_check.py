import tempfile
import unittest
from pathlib import Path
from evidence_check import audit

def report(refs):
    return {"workflow": "code-review", "task": "Review sample",
            "claims": [{"statement": "Sample claim", "level": "supported", "evidence": refs}],
            "alternatives": ["Check another cause"], "uncertainties": [],
            "recommendation": "Inspect the evidence", "verification": ["Run tests"]}

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "sample.py").write_text("a = 1\nb = 2\n", encoding="utf-8")

    def test_valid_range(self):
        self.assertEqual(audit(report(["sample.py:1-2"]), self.root),
                         {"references_checked": 1, "failures": []})

    def test_missing_file(self):
        self.assertTrue(audit(report(["missing.py:1"]), self.root)["failures"])

    def test_out_of_bounds(self):
        self.assertTrue(audit(report(["sample.py:3"]), self.root)["failures"])

    def test_reversed_range(self):
        self.assertTrue(audit(report(["sample.py:2-1"]), self.root)["failures"])

    def test_traversal(self):
        self.assertTrue(audit(report(["../sample.py:1"]), self.root)["failures"])

    def test_absolute_path(self):
        self.assertTrue(audit(report([str(self.root / "sample.py") + ":1"]), self.root)["failures"])

    def test_invalid_reference(self):
        self.assertTrue(audit(report(["https://example.com"]), self.root)["failures"])

    def test_symlink_escape(self):
        with tempfile.TemporaryDirectory() as other:
            outside = Path(other) / "outside.py"
            outside.write_text("secret = 1")
            try:
                (self.root / "link.py").symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlink unavailable")
            self.assertTrue(audit(report(["link.py:1"]), self.root)["failures"])

    def test_binary(self):
        (self.root / "binary").write_bytes(b"\x00\xff")
        self.assertTrue(audit(report(["binary:1"]), self.root)["failures"])

    def test_empty_supported_evidence(self):
        self.assertTrue(audit(report([]), self.root)["failures"])
