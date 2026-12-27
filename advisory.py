"""Offline deterministic expert advice and bilingual research reports.
No LLM, network, external data or automatic response. recommend() returns six
dictionaries; text keys are strings except alternatives/alternatives_ar (lists),
and requires_approval (always True). report() returns Markdown strings en/ar.
"""
from __future__ import annotations
from math import isfinite
from typing import Any, Mapping

DISCLAIMER = "Independent research prototype. Fictional simulation, not operational guidance, official endorsement or compliance assessment."
DISCLAIMER_AR = "نموذج بحثي مستقل ببيانات افتراضية، وليس توجيهاً تشغيلياً أو اعتماداً رسمياً أو تقييماً للامتثال."
METRICS = {
    "acknowledge": ("Time to acknowledge", "زمن الإقرار بالحادثة", "min", "دقيقة"),
    "escalate": ("Time to escalate", "زمن التصعيد", "min", "دقيقة"),
    "authorise": ("Time to authorise", "زمن التفويض", "min", "دقيقة"),
    "respond": ("Time to respond", "زمن الاستجابة", "min", "دقيقة"),
    "recover": ("Time to recover", "زمن التعافي", "min", "دقيقة"),
    "approval_chain": ("Approval chain length", "طول سلسلة الموافقات", "count", "عدد"),
    "admin_delay": ("Administrative delay", "التأخير الإداري", "min", "دقيقة"),
    "utilisation": ("Resource utilisation", "استخدام الموارد", "%", "%"),
    "interruption": ("Service interruption", "مدة انقطاع الخدمة", "min", "دقيقة"),
    "resilience": ("Model-defined resilience indicator", "مؤشر المرونة وفق النموذج", "/100", "/100"),
}
POLICIES = {
    "centralised": ("Centralised", "مركزية"),
    "decentralised": ("Decentralised", "لامركزية"),
    "hybrid": ("Hybrid", "هجينة"),
    "delegated": ("Emergency delegated", "تفويض صلاحيات الطوارئ"),
}
SCENARIOS = {
    "service_disruption": ("Digital service disruption", "انقطاع خدمة رقمية"),
    "confidentiality": ("Confidentiality incident", "حادثة سرية البيانات"),
    "cloud": ("Cloud service interruption", "انقطاع خدمة سحابية"),
    "supplier": ("Third-party service failure", "تعطل خدمة طرف ثالث"),
    "comms": ("Communication outage", "انقطاع الاتصالات"),
    "leadership_unavailable": ("Leadership unavailable", "عدم توفر القيادة"),
    "simultaneous": ("Simultaneous emergencies", "حالات طوارئ متزامنة"),
}

def _num(value: Any):
    return float(value) if not isinstance(value, bool) and isinstance(value, (int,float)) and isfinite(value) else None

def _fmt(value: Any, ar=False):
    n = _num(value)
    return ("غير متاح" if ar else "unavailable") if n is None else f"{n:,.2f}".rstrip("0").rstrip(".")

def _evidence(m: Mapping, keys, ar=False):
    return ("؛ " if ar else "; ").join(f"{METRICS[k][int(ar)]}: {_fmt(m.get(k),ar)}" + (" "+METRICS[k][2+int(ar)] if _num(m.get(k)) is not None else "") for k in keys) + "."

def recommend(config: dict, result: dict) -> list[dict]:
    """Transparent prioritisation based only on supplied run observations.
    Thresholds are illustrative research triggers, not official service levels.
    All options require authorisation by a human and execute nothing.
    """
    m = result.get("metrics") or {}
    scenario = str(config.get("scenario", "unspecified"))
    policy = str(config.get("policy", "unspecified"))
    s_en,s_ar=SCENARIOS.get(scenario,(scenario,scenario))
    p_en,p_ar=POLICIES.get(policy,(policy,policy))
    assumptions=f"Synthetic {s_en} scenario; {p_en} policy. Timings depend on configured distributions."
    assumptions_ar=f"سيناريو افتراضي: {s_ar}؛ سياسة {p_ar}. الأزمنة تتبع التوزيعات المضبوطة."
    uncertainty="A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy."
    uncertainty_ar="ملاحظة محاكاة وليست أثراً مقاساً في مؤسسة حقيقية. أعد التجربة ببذور مقترنة وافتراضات بديلة قبل اقتراح سياسة."
    def option(agent, agent_ar, en, ar, keys, alt, alt_ar, detail="", detail_ar="", extra="", extra_ar=""):
        return dict(agent=agent,agent_ar=agent_ar,recommendation=en,recommendation_ar=ar,
            evidence=_evidence(m,keys)+(" "+detail if detail else ""),evidence_ar=_evidence(m,keys,True)+(" "+detail_ar if detail_ar else ""),
            assumptions=assumptions+(" "+extra if extra else ""),assumptions_ar=assumptions_ar+(" "+extra_ar if extra_ar else ""),
            uncertainty=uncertainty,uncertainty_ar=uncertainty_ar,alternatives=alt,alternatives_ar=alt_ar,requires_approval=True)
    recover,admin,chain=(_num(m.get(k)) for k in ("recover","admin_delay","approval_chain"))
    ack,esc,respond=(_num(m.get(k)) for k in ("acknowledge","escalate","respond"))
    ratio=admin/recover if admin is not None and recover is not None and recover>0 else None
    gov_priority=(ratio is not None and ratio>=.25) or (chain is not None and chain>=3)
    detail=("" if ratio is None else f"Administrative-delay/recovery-time ratio: {ratio:.1%} (descriptive, not causal).")
    detail_ar=("" if ratio is None else f"نسبة التأخير الإداري إلى زمن التعافي: {ratio:.1%} (وصفية وليست سببية).")
    rows=[b for b in result.get("bottlenecks",[]) if isinstance(b,dict) and _num(b.get("minutes")) is not None]
    if rows:
        largest=max(rows,key=lambda b:b["minutes"])
        detail+=f" Largest reported bottleneck: {largest.get('role','unspecified')}, {_fmt(largest['minutes'])} min."
        detail_ar+=f" أكبر اختناق مسجل: {largest.get('role','غير محدد')}، {_fmt(largest['minutes'])} دقيقة."
    gap=esc-ack if esc is not None and ack is not None and esc>=ack else None
    rgap=recover-respond if recover is not None and respond is not None and recover>=respond else None
    count=len(result.get("timeline") or [])
    return [
       option("Governance Agent","وكيل الحوكمة",
            "Prioritise paired comparison of the current approval chain with narrowly scoped emergency delegation, preserving human approval and legal accountability." if gov_priority else "Keep the current approval chain as the baseline; test delegation as an alternative rather than assuming a shorter chain is preferable.",
            "أعط الأولوية لمقارنة السلسلة الحالية مع تفويض طارئ محدود النطاق مع الإبقاء على الموافقة البشرية والمساءلة القانونية." if gov_priority else "احتفظ بالسلسلة الحالية كحالة مرجعية واختبر التفويض كبديل دون افتراض أن تقصير السلسلة أفضل.",
            ["approval_chain","admin_delay","recover"],["Retain the approval path and change availability.","Test an alternate approver with the same decision rights."],["احتفظ بالمسار واختبر التوفر.","اختبر معتمداً بديلاً بنفس الصلاحيات."],detail.strip(),detail_ar.strip(),
            "Illustrative triggers: 25% ratio or three approvals, not official limits.","عتبات استكشافية: نسبة 25% أو ثلاث موافقات؛ ليست حدوداً رسمية."),
       option("Incident Coordination Agent","وكيل تنسيق الحوادث",
            "Compare a designated coordination owner and backup contact against the current escalation assumptions." if gap is not None and gap>=15 else "Test communication delay and coordinator coverage one factor at a time before attributing escalation delays to hierarchy.",
            "قارن مسؤول تنسيق محدداً ونقطة اتصال احتياطية بافتراضات التصعيد الحالية." if gap is not None and gap>=15 else "اختبر تأخير الاتصال وتغطية التنسيق كل عامل على حدة قبل عزو التأخير إلى التسلسل الإداري.",
            ["acknowledge","escalate","authorise"],["Test shift handover coverage.","Vary communication latency with a fixed hierarchy."],["اختبر تغطية تسليم المناوبات.","غيّر زمن الاتصال مع تثبيت الهيكل."],
            "" if gap is None else f"Escalation minus acknowledgement: {_fmt(gap)} min.",
            "" if gap is None else f"الفرق الوصفي بين التصعيد والإقرار: {_fmt(gap)} دقيقة.",
            "Illustrative trigger: 15 min, not an escalation SLA.","عتبة استكشافية: 15 دقيقة وليست اتفاقية مستوى خدمة."),
       option("Business Continuity Agent","وكيل استمرارية الأعمال",
            "Prioritise restoration staffing and continuity handover comparisons while keeping approvals fixed." if rgap is not None and rgap>=60 else "Test continuity staffing and restoration assumptions separately from approval policy.",
            "أعط الأولوية لمقارنة طاقم الاستعادة وتسليم الاستمرارية مع تثبيت الموافقات." if rgap is not None and rgap>=60 else "اختبر افتراضات طاقم الاستمرارية والاستعادة بمعزل عن سياسة الموافقات.",
            ["respond","recover","interruption"],["Test a staffed shift without changing approvals.","Repeat with a longer recovery distribution."],["اختبر مناوبة مغطاة دون تغيير الموافقات.","أعد التجربة بتوزيع تعاف أطول."],
            "" if rgap is None else f"Recovery minus response: {_fmt(rgap)} min.",
            "" if rgap is None else f"الفرق الوصفي بين التعافي والاستجابة: {_fmt(rgap)} دقيقة.",
            "Illustrative trigger: 60 min, not a recovery target.","عتبة استكشافية: 60 دقيقة وليست هدف تعاف رسمي."),
       option("Risk Assessment Agent","وكيل تقييم المخاطر",
            "Compare single and simultaneous incident workloads under matched seeds; review modelled resource contention and indicator uncertainty.",
            "قارن أحمال الحادثة الواحدة والحوادث المتزامنة ببذور متطابقة وراجع التنافس على الموارد وعدم اليقين في المؤشرات.",
            ["utilisation","resilience","interruption"],["Vary capacity at fixed policy and arrival times.","Stress-test availability assumptions."],["غيّر السعة مع تثبيت السياسة والأوقات.","اختبر حساسية افتراضات التوفر."],
            f"Reported timeline contains {count} events, not an incident count.",f"التسلسل الزمني يتضمن {count} حدثاً وليس هذا عدد الحوادث."),
       option("Policy Evaluation Agent","وكيل تقييم السياسات",
            "Duplicate the reference configuration, change one assumption, and compare paired outcomes with confidence intervals and sensitivity checks.",
            "انسخ الإعداد المرجعي وغيّر افتراضاً واحداً وقارن النتائج المقترنة بفترات الثقة واختبارات الحساسية.",
            ["authorise","admin_delay","recover","approval_chain"],["Keep the no-change reference.","Test hybrid policy separately."],["احتفظ بالمرجع دون تغيير.","اختبر السياسة الهجينة بشكل منفصل."],
            extra="A single run cannot establish a comparative effect.",extra_ar="لا تكفي تجربة واحدة لإثبات أثر مقارن."),
       option("Executive Reporting Agent","وكيل التقارير التنفيذية",
            "Present the timeline, assumptions, seed, outcomes and bottlenecks as simulation evidence. Obtain authorised human review before any real-world policy.",
            "اعرض التسلسل والافتراضات والبذرة والنتائج والاختناقات كأدلة محاكاة واطلب مراجعة بشرية مخولة قبل أي سياسة فعلية.",
            ["acknowledge","authorise","respond","recover","interruption"],["Provide the reproducible dataset.","Present aggregate outcomes with limitations."],["قدم مجموعة بيانات قابلة للتكرار.","اعرض النتائج الإجمالية وحدود النموذج."]),
    ]

def _clean(value):
    """One-line Markdown-safe representation, retaining original event evidence."""
    if isinstance(value,(dict,list,tuple)):
        import json
        value=json.dumps(value,ensure_ascii=False,sort_keys=True)
    return str(value if value is not None else "").replace("\\","\\\\").replace("|","\\|").replace("\r"," ").replace("\n"," ").replace("<","&lt;").replace(">","&gt;")

def _table(headers, rows):
    return ["| "+" | ".join(_clean(h) for h in headers)+" |","| "+" | ".join("---" for _ in headers)+" |",*("| "+" | ".join(_clean(x) for x in r)+" |" for r in rows)]

def _summary(side):
    return (side.get("summary") or side) if isinstance(side,dict) else {}

def _ci(row, ar=False):
    return f"{_fmt(row.get('low'),ar)} – {_fmt(row.get('high'),ar)}"

def _cmp_rows(comparison, ar):
    a,b=_summary(comparison.get("baseline")),_summary(comparison.get("variant"))
    rows=[]
    for k,labels in METRICS.items():
        a0,b0=a.get(k),b.get(k)
        if not isinstance(a0,dict) or not isinstance(b0,dict):
            continue
        am,bm=_num(a0.get("mean")),_num(b0.get("mean"))
        delta=bm-am if am is not None and bm is not None else None
        rows.append((labels[int(ar)],_fmt(am,ar),_ci(a0,ar),_fmt(bm,ar),_ci(b0,ar),_fmt(delta,ar)))
    return rows

def report(config: dict, result: dict, recommendations: list[dict], comparison: dict|None=None)->dict[str,str]:
    """Return English and Arabic Markdown. No findings are fabricated.
    Intervals are engine outputs; displayed mean differences are descriptive,
    not paired confidence intervals. Original engine events are retained.
    """
    m=result.get("metrics") or {}
    events=result.get("timeline") or []
    bottlenecks=result.get("bottlenecks") or []
    assumptions=result.get("assumptions") or []
    scenario=str(config.get("scenario","unspecified"))
    policy=str(config.get("policy","unspecified"))
    name=_clean(config.get("name") or "Fictional organisation")
    sl=SCENARIOS.get(scenario,(scenario,scenario))
    pl=POLICIES.get(policy,(policy,policy))
    seed=_clean(config.get("seed","not supplied"))
    start=_clean(config.get("start","not supplied"))
    tz=_clean(config.get("timezone","Asia/Bahrain"))
    out={}
    for ar in (False,True):
        t=lambda en,ara:ara if ar else en
        lines=[t("# MIZAN | ميزان — Executive research report","# ميزان | MIZAN — تقرير البحث التنفيذي"),"",
               "> "+t(DISCLAIMER,DISCLAIMER_AR),"",
               t("## Executive summary","## الملخص التنفيذي"),"",
               f"{t('Organisation','المؤسسة')}: **{name}**  ",
               f"{t('Scenario','السيناريو')}: {_clean(sl[int(ar)])}  ",
               f"{t('Policy','سياسة القرار')}: {_clean(pl[int(ar)])}  ",
               f"{t('Seed','بذرة العشوائية')}: {seed}  ",
               f"{t('Start / time zone','البداية / المنطقة الزمنية')}: {start} / {tz}","",
               _evidence(m,["acknowledge","authorise","respond","recover","interruption"],ar),"",
               t("The model computes outcomes for a fictional run, not actual national performance.","يحسب النموذج نتائج تجربة افتراضية ولا تعكس أداء وطنياً فعلياً."),"",
               t("## Simulation assumptions","## افتراضات المحاكاة"),"",
               f"- {t('Configured calendar','التقويم المضبوط')}: {_clean(config.get('calendar') or {})}",
               f"- {t('Configured parameters','المعلمات المضبوطة')}: {_clean(config.get('params') or {})}"]
        lines += [f"- {_clean(v)}" for v in assumptions] if assumptions else [t("- No additional engine assumptions supplied.","- لم تُقدم افتراضات إضافية من المحاكاة.")]
        lines += ["",t("## Observed metrics","## المقاييس الملحوظة"),""]
        lines += _table([t("Measurement","المقياس"),t("Value","القيمة"),t("Unit","الوحدة")],
                        [(labels[int(ar)],_fmt(m.get(k),ar),labels[2+int(ar)]) for k,labels in METRICS.items()])
        lines += ["",t("## Timeline reconstruction","## إعادة بناء التسلسل الزمني"),"",
                  t("Raw event labels and details are retained for auditability; no invented events are added.","تُعرض الأحداث المسجلة وتفاصيلها الأصلية لأغراض التدقيق دون اختلاق أحداث."),""]
        if events:
            lines += _table([t("Minute","الدقيقة"),t("Incident","الحادثة"),t("Event","الحدث"),t("Role","الدور"),t("Detail","التفاصيل")],
                [(e.get("time"),e.get("incident"),e.get("event"),e.get("role"),e.get("detail_ar",e.get("detail")) if ar else e.get("detail")) for e in events if isinstance(e,dict)])
        else:
            lines += [t("No timeline events supplied.","لا توجد أحداث تسلسل زمني مقدمة.")]
        lines += ["",t("## Organisational bottlenecks","## الاختناقات التنظيمية"),""]
        if bottlenecks:
            lines += _table([t("Role","الدور"),t("Minutes","الدقائق"),t("Recorded reason","السبب المسجل")],
                [(b.get("role"),_fmt(b.get("minutes"),ar),b.get("reason_ar",b.get("reason")) if ar else b.get("reason")) for b in bottlenecks if isinstance(b,dict)])
        else:
            lines += [t("No bottlenecks returned. This does not establish that none exist.","لم تُعد المحاكاة اختناقات في البيانات المقدمة وهذا لا يثبت عدم وجودها.")]
        lines += ["",t("## Comparative performance","## مقارنة الأداء"),""]
        if comparison:
            rows=_cmp_rows(comparison,ar)
            if rows:
                lines += _table([t("Metric","المقياس"),t("Baseline mean","متوسط المرجع"),t("Baseline interval","فترة المرجع"),t("Variant mean","متوسط البديل"),t("Variant interval","فترة البديل"),t("Difference of means","فرق المتوسطين")],rows)
                lines += ["",t("Intervals supplied by the engine; differences of means are descriptive, not paired confidence intervals or statistical significance.","الفترات من المحاكاة؛ فروق المتوسطات وصفية وليست فترات ثقة مقترنة أو دليلاً على دلالة إحصائية.")]
            else:
                lines += [t("A comparison was supplied without comparable metric summaries.","قُدمت مقارنة دون ملخصات مقاييس قابلة للمقارنة.")]
        else:
            lines += [t("No comparator selected. No comparative effect is claimed.","لم يُحدد بديل للمقارنة ولا يُدعى أثر مقارن.")]
        lines += ["",t("## Evidence-based advisory and policy options","## التوصيات المبنية على الأدلة وخيارات السياسة"),"",
                  t("Deterministic expert rules; no LLM, external provider or automatic action. Human approval is mandatory for every option.","قواعد خبراء حتمية دون نموذج لغوي أو مزود خارجي أو إجراء تلقائي؛ الموافقة البشرية إلزامية لجميع الخيارات.")]
        if not recommendations:
            lines += ["",t("No advisory output supplied, or advisory disabled.","لم تُقدم مخرجات استشارية أو جرى تعطيل الوحدة.")]
        for r in recommendations or []:
            if not isinstance(r,dict):
                continue
            key=lambda en:_clean(r.get(en+"_ar",r.get(en,"")) if ar else r.get(en,""))
            lines += ["",f"### {key('agent')}","",key("recommendation"),"",
                      f"- **{t('Evidence','الدليل')}:** {key('evidence')}",
                      f"- **{t('Assumptions','الافتراضات')}:** {key('assumptions')}",
                      f"- **{t('Uncertainty','عدم اليقين')}:** {key('uncertainty')}",
                      f"- **{t('Alternatives','البدائل')}:**"]
            opts=r.get("alternatives_ar",r.get("alternatives",[])) if ar else r.get("alternatives",[])
            if isinstance(opts,str):opts=[opts]
            lines += ["  - "+_clean(v) for v in opts]
            lines += [f"- **{t('Human approval','الموافقة البشرية')}:** {t('Required; no decision is executed.','إلزامية؛ لا يُنفذ قرار تلقائياً.')}"]
        lines += ["",t("## Research limitations","## حدود البحث"),"",
                  t("- Synthetic organisations and distributions only. Generalisation requires authorised validation.","- المؤسسات وتوزيعات المدخلات افتراضية فقط. يتطلب التعميم تحققاً مخولاً."),
                  t("- Utilisation is a model percentage; resilience is a model-defined score, not official maturity or actual national resilience.","- استخدام الموارد نسبة في النموذج والمرونة درجة وفق النموذج وليست درجة نضج رسمية أو مرونة وطنية فعلية."),
                  t("- A simulated result cannot establish causality without controlled comparisons, repeatability and sensitivity analysis.","- لا تثبت المحاكاة السببية دون مقارنات مضبوطة وقابلية التكرار وتحليل الحساسية."),
                  t("- No government infrastructure, confidential records or real incident procedures are used; no NCSC affiliation or endorsement is claimed.","- لا تُستخدم بنية حكومية أو سجلات سرية أو إجراءات حقيقية للحوادث ولا يُدعى ارتباط أو اعتماد من المركز الوطني للأمن السيبراني."),
                  t("- Consult the strategy alignment document for public references; alignment is conceptual, not compliance.","- راجع وثيقة مواءمة الاستراتيجية للمراجع العامة؛ المواءمة مفاهيمية وليست امتثالاً."),"",
                  t("**Approval status:** research output only; proposed policy options pending authorised human review.","**حالة الموافقة:** مخرج بحثي فقط وتبقى خيارات السياسة خاضعة لمراجعة بشرية مخولة."),""]
        out["ar" if ar else "en"]="\n".join(lines)
    return out
