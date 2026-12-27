# MIZAN | ميزان — Public strategy alignment
**Independent research demonstrator • Reference check: 27 December 2026 • Draft for expert review**

> MIZAN is an independent, synthetic decision-simulation research prototype. It is not an NCSC product, an official exercise, a certification, an approved government system, or a compliance determination. It does not contact or reconstruct real government systems, people, procedures or reporting channels. Any use beyond controlled academic demonstration requires the relevant authority's permission and governance/security review.

## Executive summary

MIZAN investigates how decision authority, escalation structure, availability and coordination can change modeled incident-response outcomes. The closest public strategic connection is Bahrain's National Cyber Security Strategy (2025–2028), particularly pillar 1's crisis and incident-response objective. Pillars 2–5 also support a rationale for investigating accountability, cooperation, workforce preparedness and national research capability [S1]. The NCSC's public National Cyber Drill description supports synthetic exercises for testing readiness [S2]. The baseline controls identify concrete areas — such as defined responsibilities, response plans and incident escalation — that can be represented abstractly in a research model [S3]. NIST CSF 2.0 and SP 800-61 Revision 3 provide an international vocabulary for risk management and response [S4–S5].

MIZAN explores **relative effects under declared fictional assumptions**. Its scores are not official maturity scores, actual incident times, expected real-world improvement, sector rankings, or evidence that any control is implemented. The mapping below is this project's interpretation of publicly available documents, not an official crosswalk.

## ملخص تنفيذي

«ميزان» نموذج بحثي مستقل يدرس أثر التسلسل الإداري والصلاحيات وتوافر المسؤولين والتنسيق في زمن الاستجابة للحوادث السيبرانية من خلال محاكاة قابلة للتكرار لجهات وسيناريوهات افتراضية. يرتبط موضوعه بأهداف الاستراتيجية الوطنية للأمن السيبراني في مملكة البحرين (2025–2028)، ولا سيما المرونة السيبرانية وإدارة الأزمات والحوكمة والتعاون وتطوير الكفاءات والبحث والابتكار. يستند الربط إلى وثائق منشورة للعامة، ولا يمثل اعتماداً أو توصية رسمية من المركز الوطني للأمن السيبراني. النتائج تقديرات ناتجة عن النموذج وافتراضاته وليست بيانات تشغيلية أو قياساً لجهة حقيقية أو إثباتاً للامتثال. وتبقى قرارات الاستجابة الفعلية من مسؤولية الأشخاص والجهات المخولة.

## 1. Bahrain's national strategy, 2025–2028

The official English strategy summary, copyright 2025, organizes policy around five pillars; relevant objectives are listed in its contents and discussed on printed pp. 18–38 [S1]. Below, pillar descriptions are paraphrased. These are proposed analytical connections, not evidence of institutional adoption.

| Public strategic area | MIZAN research connection | Demonstration evidence / test objective | Limits |
|---|---|---|---|
| Pillar 1: resilience (particularly crisis and response, objective 3, p. 21) | Fictional interruptions, escalation and restoration timelines; exercise alternative decision policies. | Measure acknowledgment, escalation, authorization, response and recovery and show the delay distribution with an event log. | Does not detect attacks, restore real systems or measure national readiness. |
| Pillar 2: governance (pp. 22–26) | Configurable authority, role accountability, approval routing and delegation. | Compare a central approval chain against a variant with expressly configured alternative authority, holding other assumptions constant. | Cannot assess actual legal authority or grant permission. |
| Pillar 3: coordination and partnerships (pp. 28–30) | Model communication or coordination delays and third-party dependencies in fictional organizations. | Inspect bottleneck paths and test communication-delay sensitivity. | No real external notification, threat intelligence, contact list or inter-agency integration. |
| Pillar 4: awareness and workforce (pp. 32–34) | Tabletop exercise design, staffing and alternate shifts; bilingual research communication. | Inspect behavior with staff unavailability and compare configurations after a simulated run. | Not an accredited training programme or workforce performance assessment. |
| Pillar 5: research and innovation (pp. 36–38) | Reproducible experiments, local/offline execution, transparent metrics and exportable synthetic results. | Record versions, inputs and random seeds; repeat a run and evaluate model sensitivity. | No claim of validated national policy advice, endorsement, commercialization or maturity. |

The strategy recognizes the need for coordination and periodic exercises in crisis preparation [S1, pp. 20–21]. Testing and eventual empirical validation of an independently developed decision simulator would be consistent with that research direction; this interpretation does not establish that MIZAN is part of any government programme.

## 2. National Cyber Drill

The NCSC publicly describes a recurring exercise programme that tests readiness and develops specialist capability through hypothetical cybersecurity incidents, including stages of detection, incident handling and recovery [S2]. Its indexed August 2025 news announcement also identifies a national exercise called Cyber Shield 2025, launched 26 August 2025 [S2a]. These two programme/news webpages were discoverable in the official-domain search index, but direct retrieval through the research browser was unavailable. The drill distinction is therefore documented cautiously; neither the actual exercise plan nor its outcomes was reviewed.

**Suggested independent tabletop use:** a facilitator selects a fictional service outage or supplier interruption, asks participants to predict escalation and authorization delays, runs MIZAN with declared parameters, alters one variable and reviews the difference. The exercise is about governance and business continuity, not technical offensive activity. Compare predictions to simulated timelines, discuss whether the alternate decision policy would be lawful and authorized, and document uncertainties. This is supplementary research/training, not a reproduction, replacement or simulation of the NCSC's actual National Cyber Drill.

## 3. Bahrain Baseline Cyber Security Controls (2022)

The authoritative public PDF [S3] is document NCSC-CP-D22-0001. Its introduction describes scope for public/private organisations, with mandatory application stated for entities forming part of Bahrain's CNI and encouragement for other entities. Consult current official requirements and the responsible sector regulator before applying it to a real entity. NCSC's indexed CNI standards information also indicates more sector-specific standards exist [S3a]; those detailed controls were not accessed, and are not mapped here. The 2025 strategy's CNI sector scope differs from older public listings; this simulator does not presume that any fictional entity represents a real or designated CNI operator.

| Baseline source identifier (printed pages) | Research representation | Not demonstrated |
|---|---|---|
| 1.2.2–1.2.3 (pp. 7–8): assigned cybersecurity function and senior-management support | Role graph, decision ownership and alternate availability | Real staffing qualification, organizational accountability or actual role separation |
| 1.3.1–1.3.5 (pp. 8–10): risk planning, assessment, treatment, review and communication | State assumptions, scenarios, comparative risk-related metrics and evidence for human review | Formal risk register, acceptance or national risk compliance |
| 1.5 (pp. 12–13): continuity arrangements | Synthetic restoration stage and service interruption duration | Real business-impact analysis, recovery capability or continuity verification |
| 4.1.2, 4.1.4 (pp. 26–27): time consistency and log protection | Order simulated events by time and preserve output for repeatable comparisons | Synchronized real logs, forensic chain of custody, tamper-proof records or retention compliance |
| 4.2.1, 4.2.3–4.2.5 (pp. 27–28): preparation, reporting, classification and notification/escalation | Experiment with hypothetical reporting steps, modeled escalation and fictional external-coordination roles | Regulatory severity classification or actual obligation to notify; no notifications are sent |
| 4.2.6–4.2.9 (pp. 28–29): incident handling, evidence, reporting, reference knowledge | Simulated response/recovery, reconstructed event sequence, decision notes and report | Actual containment, evidence acquisition, formal statutory notification or an official incident report/playbook |
| 5.1 and 5.2 (pp. 30–31): third-party and cloud risk | Fictional supplier/cloud service scenarios | Contract, vendor security, cloud technical controls or audits |

This limited mapping is not a control audit. Review real control text and evidence with an authorized regulator/assessor.

## 4. NIST CSF 2.0 and SP 800-61 Revision 3

CSF 2.0, NIST CSWP 29, published 26 February 2024, is an outcome taxonomy for cybersecurity risk management rather than a prescriptive implementation checklist [S4]. NIST SP 800-61r3 is the final April 2025 Community Profile published on 3 April 2025; it supersedes Revision 2 (2012) and integrates incident response with all six CSF 2.0 functions [S5]. The first three functions provide organizational preparation as well as ongoing risk-management context; the latter three relate to incident activities. Selected connections:

| CSF 2.0 function / selected references | Research interpretation in MIZAN |
|---|---|
| Govern (GV.RR-01/02/03, GV.PO-01) | Explicit role responsibility, authorization boundaries, staffing and declared rules. |
| Identify (ID.RA, ID.IM) | Fictional risk-oriented scenarios, compare designs, record uncertainties and propose improvements. |
| Protect (PR.IR) | Explore continuity assumptions and resilience of response resources; not a technical control implementation. |
| Detect (DE.AE) | Input a modeled detection/acknowledgement delay; no real telemetry or monitoring. |
| Respond (RS.MA-01/04/05, RS.CO-02/03) | Abstract plan execution, escalation, recovery initiation, information flow and coordination. |
| Recover (RC.RP-01, RC.CO-03) | Simulated restoration timing and recovery communication discussion. |

SP 800-61r3 discusses authority and responsibility under GV.RR-02 (see section 3), and authorization to perform recovery under RC.RP-01; these provide a conceptual foundation for MIZAN's decision-rights experiments. Its high-level lifecycle (figure 2) supports considering preparation as routine organizational cybersecurity risk management and incorporating learning after incident activities. No mapping means certification, official compliance or a substitute for the organization's prescribed response process.

## 5. Research integrity, governance & evaluation

- Use only fictional organization names, roles, service labels, availability probabilities, delay distributions, experimental observations and event records. The model must not infer actual Bahrain government workflows or use restricted documents.
- All decisions shown as events are simulated. Real-world changes to permissions, escalation, public notification, staffing or response require explicit human review by authorized decision-makers and legal/organizational approval.
- Compare alternatives using declared input parameters and controlled seeds; record what was changed, what was held constant, replicate count, version and exported observations. Inspect a single timeline to understand the mechanism, and replicate to characterize variability. A confidence interval quantifies sampling uncertainty conditional on the model; it cannot validate its fictional inputs.
- Disclose assumptions behind calendar rules, working hours, holidays, availability and resource queues. Local-time examples are research configurations, not official schedules. Use a separately verified calendar policy with suitable approval if adapting the model later.
- Make a distinction between observed simulation metrics and proposed policy. Report trade-offs, not just time reduction: authority accountability, quality, risk and resource constraints matter. Any recommendations should be advisory and derived from explicitly logged simulated events.
- Evaluate the prototype through known-input unit tests, deterministic replay, queue/capacity and calendar boundary cases, counterfactual comparisons, independent domain-expert face validity, sensitivity analysis and eventual approved empirical validation. Keep the results labeled synthetic. Record which of these tests were actually performed and never mark a planned check as completed.

## 6. Public source register

Reference check performed on 27 December 2026. Direct links are included for human review. MIZAN does not require these links to resolve during offline operation.

- **S1.** National Cyber Security Center, Kingdom of Bahrain. *National Cyber Security Strategy (2025–2028)*, published 2025. [English strategy summary PDF](https://www.ncsc.gov.bh/assets/images/National_Cyber_Security_Strategy_Summary_2025_2028_1517a02fac.pdf) (official PDF text accessible; printed pages 16–38; p. 21 is particularly relevant). [Strategy landing page](https://ncsc.gov.bh/en/national-strategy/bahrain-national-cyber-security-strategy-2025-2028.html) (official search index accessible; direct webpage open unavailable).
- **S2.** National Cyber Security Center, Kingdom of Bahrain. *National Cyber Drill*. Undated public programme description. [Training and capacity-building page](https://www.ncsc.gov.bh/en/training-capacity-building/national-cyber-drill) (indexed official text accessed; direct open unavailable; no exercise materials inspected).
- **S2a.** National Cyber Security Center, Kingdom of Bahrain. Official launch announcement for *Cyber Shield 2025* (exercise launch: 26 August 2025). [News announcement](https://www.ncsc.gov.bh/en/media-center/news/133.html) (indexed official text accessed; direct open unavailable). No exercise statistics, participant performance or operational information imported.
- **S3.** National Cyber Security Center, Ministry of Interior, Kingdom of Bahrain. *Baseline Cyber Security Controls* (2022). Document NCSC-CP-D22-0001. [Public PDF](https://www.ncsc.gov.bh/assets/images/baseline_cybersecurity_controls_v1_80828fdb7d.pdf) (official PDF text accessible; governance, continuity and incident-management controls as identified above). [Standards and Controls directory](https://ncsc.gov.bh/en/standards-controls) (indexed; direct open unavailable).
- **S3a.** National Cyber Security Center, Kingdom of Bahrain. *CNI Cybersecurity Controls*. [Public description of CNI standards](https://www.ncsc.gov.bh/en/standards-controls/CNI-cybersecurity-controls) (official-domain search index only; not used to assert specific sector-level requirements).
- **S4.** NIST. *The NIST Cybersecurity Framework (CSF) 2.0*. NIST CSWP 29, 26 February 2024. [Official publication record](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final); [DOI](https://doi.org/10.6028/NIST.CSWP.29); [PDF, Appendix A outcome identifiers](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf). Official publication record and PDF accessible.
- **S5.** Nelson, A., Rekhi, S., Souppaya, M., & Scarfone, K. *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile*. NIST SP 800-61 Rev. 3, April 2025 (final 3 April). [Official publication record](https://csrc.nist.gov/pubs/sp/800/61/r3/final); [DOI](https://doi.org/10.6028/NIST.SP.800-61r3); [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). Official publication record and PDF accessible.

The national strategy and controls are cited, not replicated. No official logos or endorsement are implied. Re-verify current source editions and applicability before future institutional use.

