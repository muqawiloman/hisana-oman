"""Regression tests for the synthetic lexical diagnostic, not model accuracy."""
import unittest
from siddah_overlap_audit import tokens, overlap, audit
from siddah_corpus import calibration_split


class OverlapAuditTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(tokens("ＯＴＰ, otp!"), {"otp"})
        self.assertEqual(tokens("رمز التحقق"), {"رمز", "التحقق"})

    def test_jaccard(self):
        self.assertEqual(overlap(set(), set()), 0.0)
        self.assertAlmostEqual(overlap({"a", "b"}, {"b", "c"}), 1 / 3)

    def test_duplicate_and_opposite_label(self):
        result = audit([("send code", "fraud")],
                       [("SEND CODE!", "benign"), ("unrelated", "benign")])
        self.assertEqual(result["flagged_rows"], 1)
        self.assertEqual(result["max_jaccard"], 1.0)

    def test_empty_source(self):
        self.assertEqual(audit([], [("text", "benign")])["max_jaccard"], 0.0)

    def test_split_diagnostic_reproducible(self):
        train, calibration, historical = calibration_split()
        for left, right in ((train, calibration), (train, historical),
                            (calibration, historical)):
            result = audit(left, right)
            self.assertEqual(result, audit(left, right))
            self.assertEqual(result["source_rows"], len(left))
            self.assertEqual(result["target_rows"], len(right))
            self.assertGreaterEqual(result["max_jaccard"], 0.0)
            self.assertLessEqual(result["max_jaccard"], 1.0)


if __name__ == "__main__":
    unittest.main()
