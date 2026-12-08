import unittest
from itertools import product
from siddah_fusion import fuse
class FusionTests(unittest.TestCase):
    def test_high_never_downgraded(self):
        for a,b in product(("fraud","benign","uncertain"),repeat=2):
            self.assertEqual(fuse("high",{"label":a},{"label":b})["decision"],"high_risk")
    def test_disagreement(self):
        self.assertTrue(fuse("low",{"label":"fraud"},{"label":"benign"})["review_recommended"])
    def test_both_benign(self):
        self.assertEqual(fuse("low",{"label":"benign"},{"label":"benign"})["decision"],"low_observed_risk")
    def test_medium(self):
        self.assertTrue(fuse("medium",{"label":"benign"},{"label":"benign"})["review_recommended"])
    def test_lexical_agreement_not_proof(self):
        self.assertEqual(fuse("low",{"label":"fraud"},{"label":"fraud"})["decision"],"uncertain")
    def test_context_and_agreement(self):
        self.assertEqual(fuse("medium",{"label":"fraud"},{"label":"fraud"})["decision"],"suspected_fraud")
