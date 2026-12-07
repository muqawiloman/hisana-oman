import re
import unicodedata
from urllib.parse import urlsplit
RULES = [
(30,"advance_fee",r"عربون|عروبن|عربن|رسوم حجز|advance fee|deposit"),
(20,"urgency",r"عاجل|العدد محدود|فرصة أخيرة|urgent|limited offer"),
(15,"recruitment_offer",r"عاملات? منازل|عاملة منزلية|استقدام|housemaid"),
(15,"cheap_offer",r"رخيص[هة]?|سعر مغري|cheap offer"),
(35,"secret_request",r"رمز التحقق|رمز التأكيد|otp|verification code"),
(25,"account_update",r"تحديث بيانات|بيانات البطاقة|verify your account"),
(20,"payment",r"ادفع|حول مبلغ|تحويل مبلغ|pay now")]
def analyze(text):
    if not isinstance(text,str) or not 0 < len(text.strip()) <= 12000:
        raise ValueError("Invalid message length")
    t=unicodedata.normalize("NFKC",text).lower()
    t="".join(c for c in t if unicodedata.category(c) not in ("Cf","Mn"))
    findings=[{"code":code,"weight":w} for w,code,p in RULES if re.search(p,t)]
    for url in re.findall(r"https?://[^\s<>]+",t)[:30]:
        try:
            p=urlsplit(url)
            if p.scheme=="http" or p.username or p.hostname in {"bit.ly","tinyurl.com","t.co"}:
                findings.append({"code":"suspicious_url","weight":20})
                break
        except ValueError:
            findings.append({"code":"malformed_url","weight":15})
            break
    score=min(100,sum(f["weight"] for f in findings))
    return {"score":score,"level":"high" if score>=60 else "medium" if score>=25 else "low","findings":findings,"safety_guaranteed":False}
