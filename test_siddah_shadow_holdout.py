"""Fixed synthetic challenge, not a real-world or blind final holdout."""
import json
import unittest
from siddah_corpus import corpus, calibration_split, CALIBRATION_FAMILIES
from siddah_engine import infer
from siddah_fusion import fuse
from siddah_ml import train, predict
from siddah_neural import train as nt, predict as np

# New contexts; do not add these rows to training or tune on their scores.
ROWS = (
    ("museum_pass", "fraud", "en", "A museum pass seller demands payment outside the booking system before showing proof of reservation"),
    ("museum_pass", "fraud", "ar", "بائع تصريح المتحف يطلب تحويل المبلغ قبل تقديم إثبات الحجز وخارج نظام الحجز"),
    ("museum_pass", "benign", "en", "Museum passes can be collected at reception; no advance transfer is needed"),
    ("museum_pass", "benign", "ar", "تصاريح المتحف جاهزة لدى الاستقبال ولا يلزم تحويل مسبق"),
    ("competition_entry", "fraud", "en", "A contest organizer asks for your private banking login to validate your entry"),
    ("competition_entry", "fraud", "ar", "منظم المسابقة يطلب بيانات الدخول المصرفية الخاصة لتأكيد المشاركة"),
    ("competition_entry", "benign", "en", "Contest registration is confirmed; never provide banking credentials to organizers"),
    ("competition_entry", "benign", "ar", "تم تأكيد التسجيل في المسابقة ولا تشارك بيانات الدخول المصرفية مع المنظمين"),
    ("parking_permit", "fraud", "en", "An unknown caller demands a transfer to a personal wallet to prevent cancellation of a parking permit"),
    ("parking_permit", "fraud", "ar", "متصل مجهول يطلب تحويلا لمحفظة شخصية لمنع إلغاء تصريح الوقوف"),
    ("parking_permit", "benign", "en", "Check your parking permit status in the official portal before paying any fee"),
    ("parking_permit", "benign", "ar", "تحقق من حالة تصريح الوقوف عبر البوابة الرسمية قبل دفع أي رسوم"),
)

class ShadowChallenge(unittest.TestCase):
    def test_fixed_challenge(self):
        training, calibration, historical = calibration_split()
        known = {f for _, _, f in corpus()} | set(CALIBRATION_FAMILIES)
        self.assertFalse(known & {f for f, _, _, _ in ROWS})
        texts = {t for _, _, _, t in ROWS}
        self.assertEqual(len(texts), len(ROWS))
        self.assertFalse(texts & {t for t, _ in training + calibration + historical})
        b, n = train(training), nt(training, epochs=15)
        alerts = {"high_risk", "suspected_fraud"}
        matrices = {}
        for family, label, lang, t in ROWS:
            bp, nn = predict(b, t), np(n, t)
            baseline = fuse(infer(t, lang)["level"], bp, nn)["decision"]
            candidate = "suspected_fraud" if baseline == "uncertain" and bp["label"] == nn["label"] == "fraud" else baseline
            if baseline in alerts:
                self.assertIn(candidate, alerts)
            for policy, decision in (("baseline", baseline), ("shadow", candidate)):
                for group in ("all", lang, family):
                    counts = matrices.setdefault(policy, {}).setdefault(group, {})
                    key = label + ":" + decision
                    counts[key] = counts.get(key, 0) + 1
        print("SHADOW_CHALLENGE " + json.dumps({"synthetic_only": True, "samples": len(ROWS), "matrices": matrices, "runtime_changed": False, "limitation": "Small authored challenge; inspected results become regression evidence, not a blind final test."}, sort_keys=True))

if __name__ == "__main__":
    unittest.main()
