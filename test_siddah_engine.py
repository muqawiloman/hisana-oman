import unittest
from siddah_engine import infer

class SiddahTests(unittest.TestCase):
    def test_credential_pressure(self):
        self.assertEqual(infer("ارسل رمز التحقق الحين")["level"],"high")
    def test_benign(self):
        self.assertEqual(infer("السلام عليكم كيف الحال")["score"],0)
    def test_sequence(self):
        self.assertIn("sequence",[f["code"] for f in infer("موظف البنك\nعاجل\nادفع")["findings"]])
    def test_url(self):
        self.assertIn("url_risk",[f["code"] for f in infer("http://example.invalid")["findings"]])
    def test_english(self):
        self.assertEqual(infer("send your OTP immediately","en")["level"],"high")
    def test_no_guarantee(self):
        self.assertFalse(infer("hello")["safety_guaranteed"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            infer(" ")
if __name__=="__main__":
    unittest.main()
