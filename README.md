# MIZAN | ميزان
**Independent Bahrain cyber-resilience research laboratory • v0.1.0**

MIZAN turns the research question "How do organisational hierarchies and approval chains affect cyber incident response?" into a configurable, reproducible offline simulation. It is a research prototype for discussion, not a national operational system, an audit, certification, or an NCSC-endorsed product. Every organisation, scenario and observation is synthetic. Never enter real government structures, personnel, incidents, credentials or confidential information.

![Research dashboard](screenshots/overview.jpg)

![Architecture](docs/architecture.svg)

## Quick start
On Windows with Python 3.12 already installed, double-click LaunchMizan.cmd, or open a terminal at the repository root:

    python -B server.py

Open http://127.0.0.1:8770/. It works without internet, API keys, paid software or a model download. Stop the foreground instance with Ctrl+C. Run tests and regenerate sample research outputs:

    python -B -m unittest discover -s tests -v
    python -B examples/generate_example.py

The flag --test-server --port 8771 runs a disposable in-memory SQLite instance. Default storage is outside the repository at %LOCALAPPDATA%\MizanResearch\mizan.sqlite3 on Windows or ~/.local/share/MizanResearch/mizan.sqlite3 on other platforms. Use --data-dir <path> for explicit placement. The application binds loopback only, validates Host and Origin, rejects cross-origin mutation, uses a local request header and CSP, and never calls an external service. Local SQLite is not encrypted and does not provide multi-user authentication; protect with OS access controls and device encryption.

## Features
| Workspace | Implemented |
|---|---|
| Overview | Five-tab EN/AR dashboard; saved synthetic studies and outcome indicators |
| Organisation | Editable hierarchy, drag-and-drop reparenting and accessible parent selector, roles, authority, approval, delays, capacity and availability; save/load fictional templates |
| Simulation | Discrete-event queue, finite resource capacity, seven crisis scenarios, four governance policies, office/night/24h schedules, configured Bahrain weekends, Ramadan and dates; event playback, bottlenecks, all ten metrics |
| Experiments | Seeded Monte Carlo, sampling CI, quantiles, paired common-random-number comparisons, single-variable variant, communication sensitivity sweep, CSV dataset export |
| Reports | Six optional deterministic advisory roles with evidence, assumptions, uncertainty and alternatives; human research review log; bilingual Markdown report and browser print/PDF |

Technical stack: HTML/CSS/JavaScript ES modules + Python standard library + SQLite. The preferred React/FastAPI/SimPy stack was not available in the local environment; a smaller dependency-free alternative guarantees offline execution. No external AI provider: optional agents are deterministic rule-based research advisors, not an LLM or autonomous agent network. Simulation independently computes all outcomes.

## Reproduce a study
1. Open Organisation; start from the fictional template, adjust one role or policy, then Save organisation.
2. Open Simulation; choose a synthetic crisis scenario, start timestamp, seed, service times, communication delay and incidents. Run. Inspect metrics, timeline and simulated human approval events.
3. Open Experiments; set 100 trials, common seed 42, change just the decision policy to Emergency delegation, and Compare variant. Results are computed, not hardcoded. Paired differences and 95% sampling intervals relate only to these fictional assumptions. Select CSV dataset to export trial rows.
4. Open Reports; inspect evidence and alternatives. Human review records accept-for-discussion, defer or reject plus rationale. It cannot authorise a real-world response. Download both report languages. Toggle Arabic for RTL.
5. Use the Saved studies table to replay stored results; saved organisations can be loaded from Organisation.

## Research package
- [Engine methodology and assumptions](docs/ENGINE.md)
- [Bahrain and NIST strategy alignment](docs/STRATEGY_ALIGNMENT.md)
- [Academic paper outline](docs/ACADEMIC_OUTLINE.md)
- [Five-minute executive demonstration script](docs/DEMO_SCRIPT.md)
- [Database schema and architecture](docs/ARCHITECTURE.md)
- [Example generator and trial CSV/JSON](examples/)
- [Verification and limitations](docs/TESTING.md)
- [Actual synthetic browser screenshots](screenshots/README.md)

## Limits and future work
No real government data, agency system integration, official timings, accreditation, compliance claims or empirically validated resilience index. Exact statistical assumptions and definitions are documented. Inputs and scenarios need expert calibration before any real-world interpretation. No offensive cyber operations, network scans, automated operational approvals, real crisis coordination or policy execution. No exposed network or multi-tenant deployment. Arabic UI and report headings are localized; raw engine evidence, original role labels and diagnostic strings can remain in English. HTML drag/drop implementation is present; parent selector was browser-tested, drag gesture itself was not independently verified. A local research prototype, not a government-grade production service.

**ميزان** نموذج بحثي مستقل يعمل دون اتصال لمحاكاة أثر الهيكل التنظيمي وسلاسل الموافقات على الاستجابة للأزمات السيبرانية. جميع البيانات افتراضية؛ لا يمثل المركز الوطني للأمن السيبراني ولا يحل محل الإجراءات المعتمدة.
