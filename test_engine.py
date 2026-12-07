import unittest
from engine import analyze
class EngineTests(unittest.TestCase):
    def test_advance_fee(self):
        self.assertEqual(analyze("عاملات منازل رخيصة ادفع عروبن العدد محدود")["level"],"high")
    def test_normal(self):
        self.assertEqual(analyze("صباح الخير")["score"],0)
    def test_short_url(self):
        self.assertGreater(analyze("https://bit.ly/example")["score"],0)
    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze("")
class SequenceTests(unittest.TestCase):
    def test_ordered(self):
        from engine import analyze_sequence
        self.assertTrue(analyze_sequence("أنا موظف البنك\nعاجل لا تخبر أحد\nادفع عربون")["escalation_detected"])
    def test_reversed(self):
        from engine import analyze_sequence
        self.assertFalse(analyze_sequence("ادفع عربون\nعاجل\nموظف البنك")["escalation_detected"])
    def test_normal_sequence(self):
        from engine import analyze_sequence
        self.assertEqual(analyze_sequence("صباح الخير\nكيف الحال")["score"],0)
if __name__=="__main__":
    unittest.main()
