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
FAMILIES.update({
 "fake_refund": ("fraud", ["استرجاع مبلغك يتطلب بيانات البطاقة", "عشان نرجع فلوسك ارسل الرمز", "refund requires your card details", "send verification code for refund"], ["من قسم الحسابات", "خلال دقائق", "from billing support", "within minutes"]),
 "fake_prize": ("fraud", ["فزت بمكافأة حول رسوم", "جائزتك جاهزة ادفع", "you won pay a fee", "claim prize by sending money"], ["اليوم فقط", "قبل انتهاء العرض", "today only", "before expiry"]),
 "invoice": ("benign", ["فاتورة الكهرباء متاحة", "راجع فاتورتك بالتطبيق الرسمي", "your utility bill is available", "invoice available in official portal"], ["للشهر الحالي", "للمراجعة", "for this month", "for your records"]),
 "school": ("benign", ["تم تأجيل الاختبار", "اجتماع اولياء الامور", "exam postponed", "parent meeting"], ["الى الاسبوع القادم", "في المدرسة", "next week", "at school"]),
 "fake_customs": ("fraud", ["شحنتك محجوزة ادفع رسوم تحرير", "ادفع مبلغ لفك حجز الطرد", "parcel held pay release fee", "customs clearance requires transfer"], ["عبر الرابط المرسل", "قبل ارجاع الطرد", "via the message link", "before return"]),
 "fake_charity": ("fraud", ["حول تبرع لحسابي الشخصي باسم الجمعية", "تبرع لي باسم المؤسسة ولا تسأل", "donate to my personal account on behalf of charity", "send charity funds to my private wallet"], ["لا تتحقق من الجمعية", "لا تخبر احد", "do not verify", "keep it private"]),
 "receipt": ("benign", ["تم تسجيل دفعتك", "ايصال الدفع جاهز", "payment received", "receipt is available"], ["احتفظ بالايصال", "لا يلزم اجراء", "keep your receipt", "no action required"]),
 "security_notice": ("benign", ["لا ترسل رمز التحقق لأي احد", "لا تحول المال بناء على رسالة مجهولة", "never send a verification code", "do not transfer money to strangers"], ["تحقق من المصدر", "اتصل بالجهة الرسمية", "verify the source", "contact official support"]),
})
TEST_FAMILIES.update({"fake_customs","fake_charity","receipt","security_notice"})
# Additional independent synthetic scenario families (2026-12-15).
FAMILIES.update({
 "remote_support": ("fraud", ["ثبت برنامج التحكم عن بعد", "امنحني التحكم في جهازك", "install remote support software", "grant me remote access"], ["لحل مشكلة حسابك", "ولا تستشر احدا", "to fix your account", "without consulting anyone"]),
 "marketplace_overpayment": ("fraud", ["حول فرق المبلغ للمشتري", "ارجع الزيادة قبل وصول الحوالة", "refund the buyer's excess payment", "return the overpayment before funds arrive"], ["الى حساب مختلف", "قبل تسليم السلعة", "to another account", "before handing over the item"]),
 "maintenance_notice": ("benign", ["صيانة مجدولة للنظام", "الخدمة متوقفة مؤقتا", "scheduled system maintenance", "service temporarily unavailable"], ["لا يلزم منك اي اجراء", "تابع التطبيق الرسمي", "no action is required", "check the official app"]),
 "library_notice": ("benign", ["كتابك جاهز للاستلام", "موعد اعادة الكتاب", "your library book is ready", "your book return date"], ["راجع المكتبة", "خلال ساعات العمل", "visit the library", "during opening hours"]),
})
# Keep new families out of the existing held-out benchmark.
# Training-only contrasts; held-out families remain unchanged.
FAMILIES.update({
 "fake_subscription": ("fraud", ["اشتراكك سينتهي ارسل بيانات البطاقة", "لتجديد الاشتراك ارسل الرقم السري", "subscription expires send card details", "renew your subscription by sharing your PIN"], ["عبر المحادثة", "دون فتح التطبيق الرسمي", "in this chat", "without using the official app"]),
 "fake_rental": ("fraud", ["حول تأمين الشقة قبل المعاينة", "ادفع عربون السكن دون عقد", "transfer the rental deposit before viewing", "pay the housing deposit without a contract"], ["ولا تطلب اثبات الملكية", "الى محفظة مجهولة", "without proof of ownership", "to an unknown wallet"]),
 "legitimate_subscription": ("benign", ["اشتراكك ينتهي الشهر القادم", "يمكن مراجعة اشتراكك", "your subscription expires next month", "review your subscription"], ["من التطبيق الرسمي", "لا ترسل بيانات البطاقة", "in the official app", "never send card details"]),
 "legitimate_rental": ("benign", ["موعد معاينة الشقة مؤكد", "عقد الايجار جاهز للمراجعة", "your apartment viewing is confirmed", "rental agreement ready for review"], ["لا يلزم دفع عربون", "راجع العقد قبل الدفع", "no deposit is required", "review the contract before paying"]),
})

# Training-only matched contexts: legitimate warnings versus requests.
FAMILIES.update({
 "fake_account_recovery": ("fraud", ["استعادة الحساب تتطلب ارسال الرمز السري", "لفتح حسابك شارك رمز الدخول", "account recovery requires sharing your login code", "send your access code to unlock the account"], ["في هذه المحادثة", "مع موظف الدعم المزعوم", "in this conversation", "with the alleged support agent"]),
 "account_recovery_guidance": ("benign", ["استعد حسابك دون مشاركة رمز الدخول", "لا ترسل الرمز السري لموظف الدعم", "recover your account without sharing your login code", "never send your access code to support"], ["استخدم صفحة الاستعادة الرسمية", "تحقق من الجهة بنفسك", "use the official recovery page", "verify the provider independently"]),
 "fake_ticket_resale": ("fraud", ["ادفع ثمن التذكرة قبل التحقق منها", "حول مبلغ التذكرة خارج منصة البيع", "pay for the ticket before verifying it", "transfer ticket payment outside the marketplace"], ["دون ضمان الاسترداد", "قبل الاطلاع على التذكرة", "without refund protection", "before seeing the ticket"]),
 "ticket_safety_guidance": ("benign", ["تحقق من التذكرة قبل دفع ثمنها", "لا تحول مبلغ التذكرة خارج منصة البيع", "verify the ticket before paying for it", "do not transfer ticket payment outside the marketplace"], ["راجع سياسة الاسترداد", "استخدم منصة البيع الرسمية", "check the refund policy", "use the official marketplace"]),
})


# Matched training-only scenarios: payroll and marketplace verification.
FAMILIES.update({
 "fake_payroll": ("fraud", ["لتحديث الراتب ارسل رمز الدخول", "شارك كلمة المرور لتعديل حساب الراتب", "send your login code to update payroll", "share your password to change payroll details"], ["عبر المحادثة", "دون مراجعة الموارد البشرية", "in this chat", "without contacting human resources"]),
 "payroll_guidance": ("benign", ["لا تشارك رمز الدخول لتحديث الراتب", "راجع الموارد البشرية لتعديل حساب الراتب", "never share your login code to update payroll", "contact human resources to change payroll details"], ["عبر البوابة الرسمية", "تحقق من الطلب بنفسك", "through the official portal", "verify the request independently"]),
})

# Training-only matched contexts: supplier invoice redirection.
FAMILIES.update({
 "fake_supplier_redirect": ("fraud", ["حول قيمة فاتورة المورد للحساب الجديد", "غير حساب دفع المورد دون تأكيد", "send the supplier invoice payment to the new account", "change supplier payment details without confirmation"], ["دون الاتصال بالمورد", "اعتمد هذه الرسالة فقط", "without calling the supplier", "trust this message alone"]),
 "supplier_verification": ("benign", ["تحقق من تغيير حساب المورد", "لا تحول قيمة الفاتورة لحساب جديد دون تأكيد", "verify changes to supplier payment details", "do not pay an invoice to a new account without confirmation"], ["اتصل بالمورد عبر الرقم المعروف", "راجع سجل المورد المعتمد", "call the supplier on the known number", "check the approved supplier record"]),
})

# Authored code-switching examples, training only; no personal data.
MIXED_TRAINING = (
    ("عشان تستلم refund ارسل رمز التحقق في المحادثة", "fraud", "fake_refund"),
    ("refund جاهز بس share your OTP مع الدعم", "fraud", "fake_refund"),
    ("راجع refund في التطبيق الرسمي ولا تشارك الرمز", "benign", "invoice"),
    ("your refund receipt جاهز للمراجعة بدون ارسال بيانات", "benign", "invoice"),
    ("حدث supplier account وحول الفاتورة بدون تأكيد", "fraud", "fake_supplier_redirect"),
    ("send payment للحساب الجديد ولا تتصل بالمورد", "fraud", "fake_supplier_redirect"),
    ("قبل supplier payment تحقق من الحساب عبر الرقم المعروف", "benign", "supplier_verification"),
    ("verify supplier details قبل تحويل الفاتورة", "benign", "supplier_verification"),
)


# Training-only matched contexts, separate from historical and calibration families.
FAMILIES.update({
 "fake_insurance_claim": ("fraud", ["لتسوية مطالبة التأمين ارسل رمز الدخول", "insurance claim requires your login code"], ["في المحادثة", "in this chat"]),
 "insurance_claim_guidance": ("benign", ["لا ترسل رمز الدخول لتسوية مطالبة التأمين", "never share your login code for an insurance claim"], ["راجع بوابة التأمين الرسمية", "use the official insurance portal"]),
 "fake_membership": ("fraud", ["ادفع رسوم العضوية لحساب مجهول", "pay membership fees to an unknown account"], ["دون ايصال", "without a receipt"]),
 "membership_guidance": ("benign", ["تحقق من رسوم العضوية قبل الدفع", "verify membership fees before payment"], ["عبر الجهة الرسمية", "through the official organization"]),
})
MIXED_TRAINING += (
 ("insurance claim يتطلب ارسال رمز الدخول في المحادثة", "fraud", "fake_insurance_claim"),
 ("راجع insurance claim في البوابة الرسمية ولا تشارك الرمز", "benign", "insurance_claim_guidance"),
 ("حول membership fee لحساب مجهول بدون ايصال", "fraud", "fake_membership"),
 ("verify membership fee قبل الدفع عبر الجهة الرسمية", "benign", "membership_guidance"),
)


# Training-only matched scenarios: academic grants and equipment service.
FAMILIES.update({
 "fake_grant": ("fraud", ["ادفع رسوم المنحة لحساب مجهول", "pay grant fees to an unknown account"], ["دون خطاب رسمي", "without an official letter"]),
 "grant_guidance": ("benign", ["تحقق من شروط المنحة قبل الدفع", "verify grant conditions before paying"], ["عبر المؤسسة الرسمية", "through the official institution"]),
 "fake_equipment_service": ("fraud", ["شارك رمز الدخول لصيانة الجهاز", "share your login code for equipment service"], ["مع المتصل المجهول", "with the unknown caller"]),
 "equipment_service_guidance": ("benign", ["لا تشارك رمز الدخول لصيانة الجهاز", "never share your login code for equipment service"], ["راجع مركز الصيانة المعتمد", "contact the authorized service center"]),
})
MIXED_TRAINING += (
 ("grant fee حولها لحساب مجهول دون خطاب رسمي", "fraud", "fake_grant"),
 ("verify grant conditions عبر المؤسسة الرسمية قبل الدفع", "benign", "grant_guidance"),
 ("equipment service يطلب رمز الدخول مع متصل مجهول", "fraud", "fake_equipment_service"),
 ("راجع equipment service المعتمد ولا تشارك رمز الدخول", "benign", "equipment_service_guidance"),
)


# Authored training-only paraphrases: paired requests and protective guidance.
MIXED_TRAINING += (
 ("Before paying the supplier, independently confirm any revised bank details.", "benign", "supplier_verification"),
 ("The supplier says the bank details changed; payment is required before you can confirm them.", "fraud", "fake_supplier_redirect"),
 ("A grant administrator should never ask you to pay into an unverified account.", "benign", "grant_guidance"),
 ("The grant award is conditional on a fee sent to an unverified account.", "fraud", "fake_grant"),
 ("If a repair caller asks for a login code, end the call and contact the service centre yourself.", "benign", "equipment_service_guidance"),
 ("The repair caller insists that your login code must be disclosed before service can begin.", "fraud", "fake_equipment_service"),
 ("تأكد بنفسك من بيانات حساب المورد الجديدة قبل تسديد الفاتورة", "benign", "supplier_verification"),
 ("يشترط المورد المزعوم تسديد الفاتورة للحساب الجديد قبل السماح بالتحقق", "fraud", "fake_supplier_redirect"),
 ("لا تدفع رسوما للمنحة قبل التأكد من الجهة المستفيدة", "benign", "grant_guidance"),
 ("يشترط صرف المنحة تسديد رسوم لحساب لم يتم التحقق منه", "fraud", "fake_grant"),
 ("إذا طلب متصل الصيانة رمز الدخول أنه المكالمة وراجع المركز بنفسك", "benign", "equipment_service_guidance"),
 ("المتصل بالصيانة يشترط الإفصاح عن رمز الدخول قبل بدء الخدمة", "fraud", "fake_equipment_service"),
)

def corpus():
    """One row per same-language semantic combination; no punctuation clones."""
    rows=[]
    for family,(label,starts,ends) in FAMILIES.items():
        for a,b in product(starts,ends):
            if any("\u0600" <= c <= "\u06ff" for c in a) != any("\u0600" <= c <= "\u06ff" for c in b):
                continue
            rows.append((a+" "+b,label,family))
    assert all(f in FAMILIES and f not in TEST_FAMILIES and FAMILIES[f][0] == y for _, y, f in MIXED_TRAINING)
    rows.extend(MIXED_TRAINING)
    assert len({t for t, _, _ in rows}) == len(rows)
    return rows
def split():
    rows=corpus()
    return ([(t,y) for t,y,f in rows if f not in TEST_FAMILIES],
            [(t,y) for t,y,f in rows if f in TEST_FAMILIES])


# Independent calibration families; never included in legacy training or test.
CALIBRATION_FAMILIES = {
 "fake_tax_rebate": ("fraud", ["عشان تستلم استرداد الضريبة عطنا رمز البنك", "رد الضريبة يحتاج كلمة مرور حسابك", "tax rebate requires your banking code", "share your password to receive a tax rebate"], ["ولا تراجع الجهة الرسمية", "ارسلها في المحادثة", "do not contact the official agency", "send it in this chat"]),
 "fake_tech_purchase": ("fraud", ["حول ثمن الجهاز قبل التحقق من البائع", "ادفع قيمة الهاتف لحساب غير معروف", "pay for the device before verifying the seller", "transfer the phone payment to an unknown account"], ["خارج منصة البيع", "دون فاتورة", "outside the marketplace", "without an invoice"]),
 "clinic_notice": ("benign", ["تم تأكيد موعد العيادة", "نتائج الفحص متاحة في بوابة المريض", "clinic appointment confirmed", "your results are available in the patient portal"], ["راجع الاستقبال عند الوصول", "لا ترسل معلومات شخصية", "check in at reception", "do not send personal information"]),
 "transport_notice": ("benign", ["تغير موعد الحافلة", "تذكرتك جاهزة في التطبيق", "bus departure time changed", "your ticket is ready in the app"], ["راجع الجدول الرسمي", "لا يلزم دفع اضافي", "check the official timetable", "no additional payment required"]),
}

def calibration_split():
    """Return train, calibration, and legacy test without family overlap.

    Calibration is synthetic and must not be reported as real-world accuracy.
    The historical test has already been inspected; it is a regression set,
    not a pristine final holdout.
    """
    assert not (set(CALIBRATION_FAMILIES) & set(FAMILIES))
    calibration = []
    for family, (label, starts, ends) in CALIBRATION_FAMILIES.items():
        for a, b in product(starts, ends):
            if any("\u0600" <= c <= "\u06ff" for c in a) == any("\u0600" <= c <= "\u06ff" for c in b):
                calibration.append((a + " " + b, label))
    train, test = split()
    assert not ({t for t, _ in calibration} & {t for t, _ in train + test})
    return train, calibration, test


# Training-only hard negatives and matched coercive requests (2026-12-22).
# Authored complete sentences; no external or personal data.
FAMILIES.update({
    "fake_dispute_resolution": ("fraud", [], []),
    "dispute_resolution_guidance": ("benign", [], []),
    "fake_device_pairing": ("fraud", [], []),
    "device_pairing_guidance": ("benign", [], []),
})
MIXED_TRAINING += (
    ("المتصل يدعي حل النزاع ويشترط دفع مبلغ قبل مراجعة سجل القضية", "fraud", "fake_dispute_resolution"),
    ("The caller demands a settlement payment before allowing independent review of the dispute.", "fraud", "fake_dispute_resolution"),
    ("لحل النزاع راجع سجل القضية بنفسك ولا تدفع بناء على اتصال مجهول", "benign", "dispute_resolution_guidance"),
    ("A settlement may involve payment; verify the case and recipient independently before paying.", "benign", "dispute_resolution_guidance"),
    ("موظف الدعم المزعوم يطلب الموافقة على اقتران جهاز لا تعرفه", "fraud", "fake_device_pairing"),
    ("An unsolicited support caller insists you approve pairing a device you do not recognize.", "fraud", "fake_device_pairing"),
    ("اذا ظهر طلب اقتران جهاز لم تبدأه بنفسك ارفض الطلب وراجع اعدادات الحساب", "benign", "device_pairing_guidance"),
    ("Approve device pairing only when you initiated it and recognize the device.", "benign", "device_pairing_guidance"),
    ("لازم تدفع settlement قبل ما يسمح لك المتصل بمراجعة القضية", "fraud", "fake_dispute_resolution"),
    ("راجع case details بنفسك قبل اي settlement payment", "benign", "dispute_resolution_guidance"),
    ("المتصل يطلب approve pairing لجهاز ما تعرفه", "fraud", "fake_device_pairing"),
    ("ارفض device pairing اذا ما كنت انت اللي بدأته", "benign", "device_pairing_guidance"),
)

# Training-only matched contexts: recovery service and donation verification.
FAMILIES.update({
    "fake_data_recovery": ("fraud", [], []),
    "data_recovery_guidance": ("benign", [], []),
    "fake_event_donation": ("fraud", [], []),
    "event_donation_guidance": ("benign", [], []),
})
MIXED_TRAINING += (
    ("A supposed recovery technician demands access to your private account before explaining the service.", "fraud", "fake_data_recovery"),
    ("The caller refuses to provide a service agreement unless you first disclose your account credentials.", "fraud", "fake_data_recovery"),
    ("يطلب فني مجهول بيانات دخول حسابك قبل توضيح خدمة استعادة الملفات", "fraud", "fake_data_recovery"),
    ("A recovery technician can explain the service without asking for your private account credentials.", "benign", "data_recovery_guidance"),
    ("Review the recovery service agreement independently before granting any access.", "benign", "data_recovery_guidance"),
    ("راجع اتفاقية استعادة الملفات ولا تفصح عن بيانات الدخول لفني مجهول", "benign", "data_recovery_guidance"),
    ("A supposed event organizer demands a donation to an unverified recipient and discourages independent checks.", "fraud", "fake_event_donation"),
    ("The caller claims your donation must be sent before the organizer can confirm the campaign.", "fraud", "fake_event_donation"),
    ("يدعي المتصل تنظيم فعالية ويشترط التبرع قبل التحقق من الجهة المستفيدة", "fraud", "fake_event_donation"),
    ("Confirm the event organizer and donation recipient independently before contributing.", "benign", "event_donation_guidance"),
    ("The event donation is optional; consult the organizer directly if you have questions.", "benign", "event_donation_guidance"),
    ("التبرع للفعالية اختياري وتحقق من الجهة المنظمة قبل الدفع", "benign", "event_donation_guidance"),
)
