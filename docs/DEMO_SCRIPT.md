# MIZAN | ميزان — Five-minute executive demonstration

**Audience:** cybersecurity governance, public-sector executives and researchers.  
**Purpose:** explore how organisational decision structures affect hypothetical incident-response timing, not evaluate any real ministry.

**Pre-flight:** start the local application following the README, open the working demo, verify the fictional-data banner, and choose a sample organisation and fixed seed. No internet or confidential input is needed. Record the actual selected scenario, inputs and run count. If a control is absent in the installed version, say so rather than pretending it works.

| Time | Action | Presenter wording |
| --- | --- | --- |
| 0:00–0:40 | Open Overview; identify the independent research project. | “MIZAN is a research prototype inspired by my MSc investigation of organisational hierarchy and incident response. It models fictional organisations within Bahrain's configurable context. It is not an NCSC product or official compliance assessment.” |
| 0:40–1:30 | Open Organisation; show hierarchy, approval roles, availability and policy assumptions. | “The model represents authority and availability rather than copying real government procedures. I can change a relationship or staffing schedule and test it independently.” |
| 1:30–2:25 | Open Simulation; select digital service disruption, overnight start and known seed. Step through model events. | “Notice the timings of acknowledgement, authorisation and recovery as the engine records each event. These timings are outputs of a mathematical discrete-event model, not real-world measurements.” |
| 2:25–3:35 | Open Experiments; duplicate baseline, change only decision policy (or one available setting), and run both with the same seed set and sufficiently many replications. | “We test two policies with matched randomness. The chart and intervals are computed from these runs. I will not quote a performance benefit unless the displayed result shows it. This does not establish a real-world effect.” |
| 3:35–4:20 | Inspect optional advisory output and its evidence, assumptions, uncertainty, alternatives and approval flag. | “The decision-support rules are deterministic and transparent, not an external generative AI service. Every option requires human approval. The simulation works independently of advisory output.” |
| 4:20–5:00 | Open Reports, switch Arabic/English, export actual report and research dataset. | “The reproducible output records the inputs, seed, metrics and limitations. A next step would be formal, authorised model validation, not operational deployment or automatic policy adoption.” |

## Closing line in Arabic
ميزان نموذج بحثي مستقل لدراسة أثر الهيكل التنظيمي والموافقات الإدارية على أزمنة الاستجابة للحوادث السيبرانية الافتراضية. يتيح المقارنة القابلة للتكرار مع توثيق الافتراضات والحدود واشتراط المراجعة البشرية. لا يدعي ارتباطاً أو اعتماداً رسمياً أو استخدام بيانات تشغيلية فعلية.

## Presenter guardrails
- Never show identifiable government systems, organisational procedures, real cases or live records.
- Say “the simulation produced…” rather than “Bahrain achieves…”.
- Avoid invented benchmarks and policy mandates. Distinguish public framework alignment from compliance or endorsement.
- State that the resilience score and timing distributions are model-defined, not official performance indicators.
- Explain interval and paired-seed limitations; sensitivity depends on chosen assumptions.
- Retain exported output, exact configuration, engine version and seed for reproducibility.
