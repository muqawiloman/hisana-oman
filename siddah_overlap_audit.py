"""Diagnostic lexical overlap audit; not a semantic or real-world accuracy test."""
import json
import re
import unicodedata
from siddah_corpus import calibration_split

def tokens(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    return set(re.findall(r"\w+", text))

def overlap(a, b):
    union = a | b
    return len(a & b) / len(union) if union else 0.0

def audit(left, right, threshold=0.7):
    source = [(tokens(t), y) for t, y in left]
    scores = []
    for text, label in right:
        target = tokens(text)
        scores.append(max((overlap(target, s) for s, _ in source), default=0.0))
    return {"source_rows": len(left), "target_rows": len(right),
            "threshold": threshold, "flagged_rows": sum(s >= threshold for s in scores),
            "max_jaccard": max(scores, default=0.0)}

def main():
    train, calibration, test = calibration_split()
    print(json.dumps({"scope": "synthetic lexical diagnostic only",
        "train_calibration": audit(train, calibration),
        "train_historical_test": audit(train, test),
        "calibration_historical_test": audit(calibration, test)}, sort_keys=True, indent=2))

if __name__ == "__main__":
    main()
