"""Offline, explainable fraud inference. Scores are heuristic, not probabilities."""
import re
import unicodedata
from urllib.parse import urlsplit
from engine import analyze_sequence

RULES = (
 ("credential_request", 40, r"(?:ارسل|عطني|اعطني|شارك|اكتب|send|share|enter).{0,45}(?:رمز|otp|password|pin|verification code)"),
 ("impersonation", 20, r"موظف البنك|من البنك|شرطة عمان|bank officer|bank support"),
 ("pressure", 20, r"بيوقف|بيسكر|الحين|فورا|عاجل|immediately|account suspended"),
 ("payment", 25, r"حول مبلغ|حول لي|ادفع|عربون|transfer money|pay now"),
 ("secrecy", 20, r"لا تخبر|لا تقول|بيننا|do not tell|keep it secret"),
 ("reward", 15, r"ربحت|جائزة|ارباح مضمونة|guaranteed profit|you won"),
)
LABELS = {
 "credential_request": ("طلب بيانات تحقق حساسة", "Request for sensitive credentials"),
 "impersonation": ("ادعاء صفة جهة رسمية", "Claim of official identity"),
 "pressure": ("ضغط أو استعجال", "Pressure or urgency"),
 "payment": ("طلب دفع أو تحويل", "Payment or transfer request"),
 "secrecy": ("طلب إخفاء المحادثة", "Request for secrecy"),
 "reward": ("إغراء بمكافأة", "Reward lure"),
 "url_risk": ("خصائص رابط تستدعي الحذر", "URL characteristics warrant caution"),
 "sequence": ("تسلسل استدراج محتمل", "Possible staged manipulation"),
}
def normalize(text):
    t=unicodedata.normalize("NFKC",text).lower()
    t="".join(c for c in t if unicodedata.category(c) not in ("Cf","Mn") and c!="ـ")
    return t.translate(str.maketrans("أإآى","اااي"))

def infer(text, language="ar"):
    if not isinstance(text,str) or not 0<len(text.strip())<=12000:
        raise ValueError("Invalid message")
    t=normalize(text)
    findings={}
    for code,weight,pattern in RULES:
        for match in re.finditer(pattern,t):
            prefix=t[max(0,match.start()-35):match.start()]
            if code in {"credential_request","payment"} and re.search(r"(?:لا|عدم|احذر من|never|do not|don't)\s+(?:\w+\s+){0,2}$",prefix):
                continue
            findings[code]=weight
            break
    for url in re.findall(r"https?://[^\s<>]+",unicodedata.normalize("NFKC",text),re.I)[:30]:
        try:
            p=urlsplit(url)
            host=p.hostname or ""
            if p.scheme=="http" or p.username or not host or "xn--" in host or host in {"bit.ly","tinyurl.com","t.co"} or re.fullmatch(r"[0-9.]+",host):
                findings["url_risk"]=20
        except ValueError:
            findings["url_risk"]=20
    seq=analyze_sequence(text)
    if seq["escalation_detected"]:
        findings["sequence"]=20
    score=min(100,sum(findings.values()))
    en=language=="en"
    return {"engine":"SIDDAH-local-v3","score":score,"level":"high" if score>=60 else "medium" if score>=25 else "low","findings":[{"code":k,"weight":v,"reason":LABELS[k][int(en)]} for k,v in findings.items()],"sequence":seq["sequence"],"safety_guaranteed":False,"score_type":"heuristic_not_probability","recommendation":("Verify independently. Never share credentials." if en else "تحقق عبر القنوات الرسمية ولا تشارك رموز التحقق."),"ai_status":"heuristic_only"}
