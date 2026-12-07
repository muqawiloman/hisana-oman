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
if __name__=="__main__":
    unittest.main()
