"""Synthetic benchmark; not evidence of real-world performance."""
from itertools import product
FAMILIES = {
 "credential": ("fraud", ["ارسل رمز التحقق", "عطني كلمة المرور", "send your OTP", "share your password"], ["لتفعيل الحساب", "قبل اغلاق الحساب", "now", "to restore access"]),
 "advance_fee": ("fraud", ["ادفع رسوم الاستلام", "حول عربون الحجز", "pay processing fees", "transfer a deposit"], ["لاستلام الجائزة", "لتأكيد الطلب", "today", "to claim the reward"]),
 "investment": ("fraud", ["ارباح مضمونة", "ضاعف فلوسك", "guaranteed returns", "double your money"], ["حول مبلغ اليوم", "ادفع الحين", "invest now", "send payment"]),
 "appointments": ("benign", ["موعد الاجتماع", "موعد الدرس", "your appointment", "team meeting"], ["غدا", "الساعة عشرة", "tomorrow", "next week"]),
 "education": ("benign", ["لا تشارك رمز التحقق", "احذر من طلب كلمة المرور", "never share your OTP", "do not disclose passwords"], ["مع اي شخص", "حتى لو ادعى انه من البنك", "with anyone", "even with bank impersonators"]),
 "delivery": ("benign", ["تم استلام الطلب", "وصلت الشحنة", "order received", "package delivered"], ["شكرا لك", "يمكنك مراجعة التطبيق", "thank you", "check your official app"]),
 "job_fee": ("fraud", ["وظيفة مقابل رسوم", "ادفع للتوظيف", "pay recruitment fees", "job offer requires payment"], ["قبل المقابلة", "لضمان القبول", "before interview", "to secure the position"]),
 "family_emergency": ("fraud", ["انا قريبك حول لي فلوس", "رقمي تغير ارسل مبلغ", "new number send money", "relative needs urgent transfer"], ["لا تتصل", "لا تخبر احد", "keep it secret", "do not call"]),
 "routine": ("benign", ["صباح الخير", "كيف الحال", "good morning", "how are you"], ["نشوفك اليوم", "موعدنا بكرة", "see you later", "have a nice day"]),
 "official_notice": ("benign", ["راجع الفرع الرسمي", "استخدم التطبيق الرسمي", "contact official support", "visit the official branch"], ["دون مشاركة بياناتك", "للاستفسار", "for assistance", "without sharing credentials"]),
}
TEST_FAMILIES = {"job_fee","family_emergency","routine","official_notice"}
def corpus():
    rows=[]
    for family,(label,starts,ends) in FAMILIES.items():
        for a,b in product(starts,ends):
            for text in (a+" "+b,a+"، "+b,a+"\n"+b):
                rows.append((text,label,family))
    return rows
def split():
    rows=corpus()
    return ([(t,y) for t,y,f in rows if f not in TEST_FAMILIES],
            [(t,y) for t,y,f in rows if f in TEST_FAMILIES])
