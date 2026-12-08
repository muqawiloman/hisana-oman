"""Local trainable text classifier; no network or third-party dependencies."""
import math
import json
from collections import Counter
from siddah_engine import normalize

def features(text):
    t = " ".join(normalize(text).split())
    return Counter(t[i:i+n] for n in (2,3,4) for i in range(len(t)-n+1))

def train(rows):
    counts = {"fraud": Counter(), "benign": Counter()}
    docs = Counter()
    for text, label in rows:
        counts[label].update(features(text))
        docs[label] += 1
    if not all(docs[k] for k in counts):
        raise ValueError("Both classes required")
    vocab = set().union(*counts.values())
    return {"counts": {k: dict(v) for k,v in counts.items()}, "docs": dict(docs), "vocab": sorted(vocab)}

def predict(model, text):
    if not isinstance(text,str) or not 0<len(text.strip())<=12000:
        raise ValueError("Invalid text")
    vocab = set(model["vocab"])
    f = features(text)
    scores = {}
    for label, counts in model["counts"].items():
        denom = sum(counts.values()) + len(vocab)
        scores[label] = math.log(model["docs"][label]/sum(model["docs"].values()))
        scores[label] += sum(n*math.log((counts.get(k,0)+1)/denom) for k,n in f.items() if k in vocab)
    coverage = sum(n for k,n in f.items() if k in vocab)/max(1,sum(f.values()))
    margin=(scores["fraud"]-scores["benign"])/max(1,sum(n for k,n in f.items() if k in vocab))
    return {"label":max(scores,key=scores.get) if coverage>=0.45 and abs(margin)>=0.12 else "uncertain","normalized_margin":round(margin,4),"coverage":round(coverage,3),"log_margin":round(scores["fraud"]-scores["benign"],3),"calibrated":False}
