# ميزان | MIZAN — تقرير البحث التنفيذي

> نموذج بحثي مستقل ببيانات افتراضية، وليس توجيهاً تشغيلياً أو اعتماداً رسمياً أو تقييماً للامتثال.

## الملخص التنفيذي

المؤسسة: **Fictional Digital Services Authority**  
السيناريو: انقطاع خدمة رقمية  
سياسة القرار: مركزية  
بذرة العشوائية: 42  
البداية / المنطقة الزمنية: 2027-01-03T02:00 / Asia/Bahrain

زمن الإقرار بالحادثة: 21.3 دقيقة؛ زمن التفويض: 429.72 دقيقة؛ زمن الاستجابة: 489.16 دقيقة؛ زمن التعافي: 629.83 دقيقة؛ مدة انقطاع الخدمة: 629.83 دقيقة.

يحسب النموذج نتائج تجربة افتراضية ولا تعكس أداء وطنياً فعلياً.

## افتراضات المحاكاة

- التقويم المضبوط: {"holidays": [], "office_end": 15, "office_start": 8, "ramadan": false, "ramadan_end": 14, "ramadan_start": 9, "workdays": [6, 0, 1, 2, 3]}
- المعلمات المضبوطة: {"communication": 8, "detection": 12, "emergency": true, "incidents": 2, "recovery": 120, "response": 45}
- Synthetic model only: no actual organisation, governmental procedure, incident or service data.
- Asia/Bahrain fixed UTC+03. Python weekdays Monday=0 through Sunday=6. Office roles wait outside configured hours and holidays.
- Night staffing is assumed 20:00–08:00 daily; always/on-call staffing is continuously available. Off-duty periods pause work.
- Availability is probability of immediate staffing; missed availability adds a 30–180 minute callback delay, not an infinite absence. Leadership scenario adds a synthetic four-hour absence.
- Service and communication durations have triangular ±20% relative variation (mode at the base); synthetic scenario multipliers modify response/recovery.
- Each role has finite parallel capacity; non-preemptive first-ready scheduling. Shared capacity includes all synthetic incidents.
- Each scenario requires simulated human approval. Delegated authority changes the hypothetical approver only and never authorises operational activity.
- Stage metrics are elapsed minutes from each incident's start and averaged across incidents; admin delay is acknowledgement-to-authorisation. Response completes at modelled defensive response completion. Interruption equals incident-to-restoration.
- Utilisation is total busy staff-minutes divided by total rostered capacity-minutes over the observed horizon. Resilience is illustrative 100 × min(1, 240 / interruption minutes), not a validated national indicator.
- Concurrent scenario starts all incidents at time zero. Other scenarios start fictional incidents 10 minutes apart.

## المقاييس الملحوظة

| المقياس | القيمة | الوحدة |
| --- | --- | --- |
| زمن الإقرار بالحادثة | 21.3 | دقيقة |
| زمن التصعيد | 47.59 | دقيقة |
| زمن التفويض | 429.72 | دقيقة |
| زمن الاستجابة | 489.16 | دقيقة |
| زمن التعافي | 629.83 | دقيقة |
| طول سلسلة الموافقات | 3 | عدد |
| التأخير الإداري | 408.42 | دقيقة |
| استخدام الموارد | 9.48 | % |
| مدة انقطاع الخدمة | 629.83 | دقيقة |
| مؤشر المرونة وفق النموذج | 38.11 | /100 |

## إعادة بناء التسلسل الزمني

تُعرض الأحداث المسجلة وتفاصيلها الأصلية لأغراض التدقيق دون اختلاق أحداث.

| الدقيقة | الحادثة | الحدث | الدور | التفاصيل |
| --- | --- | --- | --- | --- |
| 0.0 | I1 | Incident starts | Incident response team | Fictional public service degradation |
| 10.0 | I2 | Incident starts | Incident response team | Fictional public service degradation |
| 12.616 | I1 | Alert received | Incident response team | Synthetic alert available |
| 12.616 | I1 | Stage start | Incident response team | acknowledgement |
| 21.145 | I2 | Alert received | Incident response team | Synthetic alert available |
| 21.145 | I2 | Stage start | Incident response team | acknowledgement |
| 22.853 | I1 | Acknowledged | Incident response team | Incident acknowledged by simulated responder |
| 22.853 | I1 | Wait | Cybersecurity management | Communication handoff: 18.6 min |
| 29.74 | I2 | Acknowledged | Incident response team | Incident acknowledged by simulated responder |
| 29.74 | I2 | Wait | Cybersecurity management | Communication handoff: 16.6 min |
| 41.414 | I1 | Stage start | Cybersecurity management | escalation |
| 46.374 | I2 | Wait | Cybersecurity management | Staff capacity queue: 2.9 min |
| 49.24 | I2 | Stage start | Cybersecurity management | escalation |
| 49.24 | I1 | Escalated | Cybersecurity management | Referred for simulated human decision |
| 49.24 | I1 | Wait | Cybersecurity management | Communication handoff: 13.9 min |
| 55.942 | I2 | Escalated | Cybersecurity management | Referred for simulated human decision |
| 55.942 | I2 | Wait | Cybersecurity management | Communication handoff: 16.0 min |
| 63.186 | I1 | Stage start | Cybersecurity management | approval 1 |
| 71.955 | I2 | Wait | Cybersecurity management | Staff capacity queue: 6.4 min |
| 78.367 | I2 | Stage start | Cybersecurity management | approval 1 |
| 78.367 | I1 | Human approval (simulated) | Cybersecurity management | Modelled sign-off only; no operational action authorised |
| 78.367 | I1 | Wait | Department director | Communication handoff: 16.2 min |
| 93.541 | I2 | Human approval (simulated) | Cybersecurity management | Modelled sign-off only; no operational action authorised |
| 93.541 | I2 | Wait | Department director | Communication handoff: 17.2 min |
| 94.606 | I1 | Wait | Department director | Outside staffed hours / holiday: 265.4 min |
| 110.742 | I2 | Wait | Department director | Staff capacity queue: 264.4 min |
| 360.0 | I1 | Stage start | Department director | approval 2 |
| 375.123 | I2 | Stage start | Department director | approval 2 |
| 375.123 | I1 | Human approval (simulated) | Department director | Modelled sign-off only; no operational action authorised |
| 375.123 | I1 | Wait | Executive leadership | Communication handoff: 21.5 min |
| 395.371 | I2 | Human approval (simulated) | Department director | Modelled sign-off only; no operational action authorised |
| 395.371 | I2 | Wait | Executive leadership | Communication handoff: 22.6 min |
| 396.606 | I1 | Stage start | Executive leadership | approval 3 |
| 417.99 | I2 | Wait | Executive leadership | Staff capacity queue: 4.2 min |
| 422.183 | I2 | Stage start | Executive leadership | approval 3 |
| 422.183 | I1 | Human approval (simulated) | Executive leadership | Modelled sign-off only; no operational action authorised |
| 422.183 | I1 | Authorised (simulated) | Executive leadership | All modelled approval requirements completed |
| 422.183 | I1 | Wait | Incident response team | Communication handoff: 11.3 min |
| 433.522 | I1 | Stage start | Incident response team | defensive response |
| 447.256 | I2 | Human approval (simulated) | Executive leadership | Modelled sign-off only; no operational action authorised |
| 447.256 | I2 | Authorised (simulated) | Executive leadership | All modelled approval requirements completed |
| 447.256 | I2 | Wait | Incident response team | Communication handoff: 10.3 min |
| 457.566 | I2 | Stage start | Incident response team | defensive response |
| 484.95 | I1 | Response completed | Incident response team | Hypothetical defensive coordination completed |
| 484.95 | I1 | Wait | IT recovery team | Communication handoff: 11.6 min |
| 496.541 | I1 | Stage start | IT recovery team | service restoration |
| 503.378 | I2 | Response completed | Incident response team | Hypothetical defensive coordination completed |
| 503.378 | I2 | Wait | IT recovery team | Communication handoff: 13.2 min |
| 516.609 | I2 | Stage start | IT recovery team | service restoration |
| 630.693 | I1 | Service restored | IT recovery team | Hypothetical restoration complete; no real service affected |
| 638.965 | I2 | Service restored | IT recovery team | Hypothetical restoration complete; no real service affected |

## الاختناقات التنظيمية

| الدور | الدقائق | السبب المسجل |
| --- | --- | --- |
| Department director | 265.39 | Outside staffed hours / holiday |
| Department director | 264.38 | Staff capacity queue |
| Cybersecurity management | 65.15 | Communication handoff |
| Executive leadership | 50.65 | Approval processing |
| Executive leadership | 44.1 | Communication handoff |
| Department director | 35.37 | Approval processing |
| Department director | 33.44 | Communication handoff |
| Cybersecurity management | 30.36 | Approval processing |
| IT recovery team | 24.82 | Communication handoff |
| Incident response team | 21.65 | Communication handoff |
| Cybersecurity management | 9.28 | Staff capacity queue |
| Executive leadership | 4.19 | Staff capacity queue |

## مقارنة الأداء

| المقياس | متوسط المرجع | فترة المرجع | متوسط البديل | فترة البديل | فرق المتوسطين |
| --- | --- | --- | --- | --- | --- |
| زمن الإقرار بالحادثة | 22.68 | 21.1 – 24.26 | 22.68 | 21.1 – 24.26 | 0 |
| زمن التصعيد | 46.91 | 44.89 – 48.92 | 46.91 | 44.89 – 48.92 | 0 |
| زمن التفويض | 435.17 | 433.24 – 437.1 | 69.38 | 67.22 – 71.54 | -365.79 |
| زمن الاستجابة | 493.03 | 490.51 – 495.54 | 127.24 | 124.29 – 130.19 | -365.79 |
| زمن التعافي | 627.54 | 624.08 – 631 | 261.75 | 257.86 – 265.64 | -365.79 |
| طول سلسلة الموافقات | 3 | 3 – 3 | 1 | 1 – 1 | -2 |
| التأخير الإداري | 412.49 | 410.03 – 414.94 | 46.7 | 45.21 – 48.18 | -365.79 |
| استخدام الموارد | 8.91 | 8.82 – 9 | 19.93 | 19.58 – 20.29 | 11.02 |
| مدة انقطاع الخدمة | 627.54 | 624.08 – 631 | 261.75 | 257.86 – 265.64 | -365.79 |
| مؤشر المرونة وفق النموذج | 38.3 | 38.12 – 38.49 | 92.31 | 91.3 – 93.31 | 54 |

الفترات من المحاكاة؛ فروق المتوسطات وصفية وليست فترات ثقة مقترنة أو دليلاً على دلالة إحصائية.

## التوصيات المبنية على الأدلة وخيارات السياسة

قواعد خبراء حتمية دون نموذج لغوي أو مزود خارجي أو إجراء تلقائي؛ الموافقة البشرية إلزامية لجميع الخيارات.

### وكيل الحوكمة

أعط الأولوية لمقارنة السلسلة الحالية مع تفويض طارئ محدود النطاق مع الإبقاء على الموافقة البشرية والمساءلة القانونية.

- **الدليل:** طول سلسلة الموافقات: 3 عدد؛ التأخير الإداري: 408.42 دقيقة؛ زمن التعافي: 629.83 دقيقة. نسبة التأخير الإداري إلى زمن التعافي: 64.8% (وصفية وليست سببية). أكبر اختناق مسجل: Department director، 265.39 دقيقة.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة. عتبات استكشافية: نسبة 25% أو ثلاث موافقات؛ ليست حدوداً رسمية.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - احتفظ بالمسار واختبر التوفر.
  - اختبر معتمداً بديلاً بنفس الصلاحيات.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

### وكيل تنسيق الحوادث

قارن مسؤول تنسيق محدداً ونقطة اتصال احتياطية بافتراضات التصعيد الحالية.

- **الدليل:** زمن الإقرار بالحادثة: 21.3 دقيقة؛ زمن التصعيد: 47.59 دقيقة؛ زمن التفويض: 429.72 دقيقة. الفرق الوصفي بين التصعيد والإقرار: 26.3 دقيقة.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة. عتبة استكشافية: 15 دقيقة وليست اتفاقية مستوى خدمة.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - اختبر تغطية تسليم المناوبات.
  - غيّر زمن الاتصال مع تثبيت الهيكل.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

### وكيل استمرارية الأعمال

أعط الأولوية لمقارنة طاقم الاستعادة وتسليم الاستمرارية مع تثبيت الموافقات.

- **الدليل:** زمن الاستجابة: 489.16 دقيقة؛ زمن التعافي: 629.83 دقيقة؛ مدة انقطاع الخدمة: 629.83 دقيقة. الفرق الوصفي بين التعافي والاستجابة: 140.66 دقيقة.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة. عتبة استكشافية: 60 دقيقة وليست هدف تعاف رسمي.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - اختبر مناوبة مغطاة دون تغيير الموافقات.
  - أعد التجربة بتوزيع تعاف أطول.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

### وكيل تقييم المخاطر

قارن أحمال الحادثة الواحدة والحوادث المتزامنة ببذور متطابقة وراجع التنافس على الموارد وعدم اليقين في المؤشرات.

- **الدليل:** استخدام الموارد: 9.48 %؛ مؤشر المرونة وفق النموذج: 38.11 /100؛ مدة انقطاع الخدمة: 629.83 دقيقة. التسلسل الزمني يتضمن 51 حدثاً وليس هذا عدد الحوادث.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - غيّر السعة مع تثبيت السياسة والأوقات.
  - اختبر حساسية افتراضات التوفر.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

### وكيل تقييم السياسات

انسخ الإعداد المرجعي وغيّر افتراضاً واحداً وقارن النتائج المقترنة بفترات الثقة واختبارات الحساسية.

- **الدليل:** زمن التفويض: 429.72 دقيقة؛ التأخير الإداري: 408.42 دقيقة؛ زمن التعافي: 629.83 دقيقة؛ طول سلسلة الموافقات: 3 عدد.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة. لا تكفي تجربة واحدة لإثبات أثر مقارن.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - احتفظ بالمرجع دون تغيير.
  - اختبر السياسة الهجينة بشكل منفصل.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

### وكيل التقارير التنفيذية

اعرض التسلسل والافتراضات والبذرة والنتائج والاختناقات كأدلة محاكاة واطلب مراجعة بشرية مخولة قبل أي سياسة فعلية.

- **الدليل:** زمن الإقرار بالحادثة: 21.3 دقيقة؛ زمن التفويض: 429.72 دقيقة؛ زمن الاستجابة: 489.16 دقيقة؛ زمن التعافي: 629.83 دقيقة؛ مدة انقطاع الخدمة: 629.83 دقيقة.
- **الافتراضات:** سيناريو افتراضي: انقطاع خدمة رقمية؛ سياسة مركزية. الأزمنة تتبع التوزيعات المضبوطة.
- **عدم اليقين:** ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة.
- **البدائل:**
  - قدم مجموعة بيانات قابلة للتكرار.
  - اعرض النتائج الإجمالية وحدود النموذج.
- **الموافقة البشرية:** إلزامية؛ لا يُنفذ قرار تلقائياً.

## حدود البحث

- المؤسسات وتوزيعات المدخلات افتراضية فقط. يتطلب التعميم تحققاً مخولاً.
- استخدام الموارد نسبة في النموذج والمرونة درجة وفق النموذج وليست درجة نضج رسمية أو مرونة وطنية فعلية.
- لا تثبت المحاكاة السببية دون مقارنات مضبوطة وقابلية التكرار وتحليل الحساسية.
- لا تُستخدم بنية حكومية أو سجلات سرية أو إجراءات حقيقية للحوادث ولا يُدعى ارتباط أو اعتماد من المركز الوطني للأمن السيبراني.
- راجع وثيقة مواءمة الاستراتيجية للمراجع العامة؛ المواءمة مفاهيمية وليست امتثالاً.

**حالة الموافقة:** مخرج بحثي فقط وتبقى خيارات السياسة خاضعة لمراجعة بشرية مخولة.
