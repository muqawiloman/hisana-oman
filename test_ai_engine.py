import unittest
from unittest.mock import patch, MagicMock
import json
from ai_engine import hybrid_analyze
class AIEngineTests(unittest.TestCase):
    @patch.dict("os.environ", {"HISANA_AI_ENABLED":"0"})
    def test_disabled(self):
        self.assertEqual(hybrid_analyze("hello")["ai_status"],"disabled")
    @patch.dict("os.environ", {"HISANA_AI_ENABLED":"1"})
    @patch("ai_engine.urllib.request.urlopen",side_effect=TimeoutError)
    def test_fallback(self, mock):
        self.assertEqual(hybrid_analyze("ادفع عربون")["ai_status"],"unavailable")
    @patch.dict("os.environ", {"HISANA_AI_ENABLED":"1"})
    @patch("ai_engine.urllib.request.urlopen")
    def test_response(self,mock):
        response=mock.return_value.__enter__.return_value
        response.read.return_value=json.dumps({"message":{"content":json.dumps({"category":"advance_fee","risk":"high","reasons":["طلب عربون"]})}}).encode()
        self.assertEqual(hybrid_analyze("ادفع عربون")["ai_status"],"completed")
