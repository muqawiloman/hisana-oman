import json
import urllib.request
import datetime
import sys
import unittest

# Public government advisory catalog. Not a fraud-specific feed.
SOURCE = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

def normalize(payload):
    rows = payload["vulnerabilities"]
    if not isinstance(rows, list):
        raise ValueError("invalid catalog")
    return [{"id": r["cveID"], "date": r["dateAdded"],
             "category": "exploited_vulnerability",
             "source": SOURCE} for r in rows]

def fetch():
    request = urllib.request.Request(SOURCE, headers={"User-Agent": "SIDDAH-research/0.1"})
    with urllib.request.urlopen(request, timeout=25) as response:
        if response.geturl() != SOURCE:
            raise ValueError("unexpected redirect")
        raw = response.read(20_000_001)
        if len(raw) > 20_000_000:
            raise ValueError("catalog exceeds limit")
    return {"status": "fresh", "fetched_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "records": normalize(json.loads(raw)),
            "limitations": "Context only; not evidence of fraud or URL safety."}

class Tests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize({"vulnerabilities":[{"cveID":"CVE-test","dateAdded":"2026-01-01"}]})[0]["category"], "exploited_vulnerability")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            normalize({"vulnerabilities":{}})

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        try:
            print(json.dumps(fetch()))
        except Exception as exc:
            print(json.dumps({"status":"unavailable","error_type":type(exc).__name__}), file=sys.stderr)
            sys.exit(1)
