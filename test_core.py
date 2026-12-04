import unittest
from core import audit_markdown

class TestMdDoctor(unittest.TestCase):
    def test_anchor_validation(self):
        res = audit_markdown("# Installation Guide\nJump to [Install](#installation-guide) or [Missing](#bad-anchor)")
        self.assertFalse(res["valid"])
        self.assertEqual(len(res["issues"]), 1)
        self.assertEqual(res["issues"][0]["target"], "#bad-anchor")

if __name__ == "__main__":
    unittest.main()
