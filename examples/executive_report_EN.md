# MIZAN | ميزان — Executive research report

> Independent research prototype. Fictional simulation, not operational guidance, official endorsement or compliance assessment.

## Executive summary

Organisation: **Fictional Digital Services Authority**  
Scenario: Digital service disruption  
Policy: Centralised  
Seed: 42  
Start / time zone: 2027-01-03T02:00 / Asia/Bahrain

Time to acknowledge: 21.3 min; Time to authorise: 429.72 min; Time to respond: 489.16 min; Time to recover: 629.83 min; Service interruption: 629.83 min.

The model computes outcomes for a fictional run, not actual national performance.

## Simulation assumptions

- Configured calendar: {"holidays": [], "office_end": 15, "office_start": 8, "ramadan": false, "ramadan_end": 14, "ramadan_start": 9, "workdays": [6, 0, 1, 2, 3]}
- Configured parameters: {"communication": 8, "detection": 12, "emergency": true, "incidents": 2, "recovery": 120, "response": 45}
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

## Observed metrics

| Measurement | Value | Unit |
| --- | --- | --- |
| Time to acknowledge | 21.3 | min |
| Time to escalate | 47.59 | min |
| Time to authorise | 429.72 | min |
| Time to respond | 489.16 | min |
| Time to recover | 629.83 | min |
| Approval chain length | 3 | count |
| Administrative delay | 408.42 | min |
| Resource utilisation | 9.48 | % |
| Service interruption | 629.83 | min |
| Model-defined resilience indicator | 38.11 | /100 |

## Timeline reconstruction

Raw event labels and details are retained for auditability; no invented events are added.

| Minute | Incident | Event | Role | Detail |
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

## Organisational bottlenecks

| Role | Minutes | Recorded reason |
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

## Comparative performance

| Metric | Baseline mean | Baseline interval | Variant mean | Variant interval | Difference of means |
| --- | --- | --- | --- | --- | --- |
| Time to acknowledge | 22.68 | 21.1 – 24.26 | 22.68 | 21.1 – 24.26 | 0 |
| Time to escalate | 46.91 | 44.89 – 48.92 | 46.91 | 44.89 – 48.92 | 0 |
| Time to authorise | 435.17 | 433.24 – 437.1 | 69.38 | 67.22 – 71.54 | -365.79 |
| Time to respond | 493.03 | 490.51 – 495.54 | 127.24 | 124.29 – 130.19 | -365.79 |
| Time to recover | 627.54 | 624.08 – 631 | 261.75 | 257.86 – 265.64 | -365.79 |
| Approval chain length | 3 | 3 – 3 | 1 | 1 – 1 | -2 |
| Administrative delay | 412.49 | 410.03 – 414.94 | 46.7 | 45.21 – 48.18 | -365.79 |
| Resource utilisation | 8.91 | 8.82 – 9 | 19.93 | 19.58 – 20.29 | 11.02 |
| Service interruption | 627.54 | 624.08 – 631 | 261.75 | 257.86 – 265.64 | -365.79 |
| Model-defined resilience indicator | 38.3 | 38.12 – 38.49 | 92.31 | 91.3 – 93.31 | 54 |

Intervals supplied by the engine; differences of means are descriptive, not paired confidence intervals or statistical significance.

## Evidence-based advisory and policy options

Deterministic expert rules; no LLM, external provider or automatic action. Human approval is mandatory for every option.

### Governance Agent

Prioritise paired comparison of the current approval chain with narrowly scoped emergency delegation, preserving human approval and legal accountability.

- **Evidence:** Approval chain length: 3 count; Administrative delay: 408.42 min; Time to recover: 629.83 min. Administrative-delay/recovery-time ratio: 64.8% (descriptive, not causal). Largest reported bottleneck: Department director, 265.39 min.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions. Illustrative triggers: 25% ratio or three approvals, not official limits.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Retain the approval path and change availability.
  - Test an alternate approver with the same decision rights.
- **Human approval:** Required; no decision is executed.

### Incident Coordination Agent

Compare a designated coordination owner and backup contact against the current escalation assumptions.

- **Evidence:** Time to acknowledge: 21.3 min; Time to escalate: 47.59 min; Time to authorise: 429.72 min. Escalation minus acknowledgement: 26.3 min.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions. Illustrative trigger: 15 min, not an escalation SLA.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Test shift handover coverage.
  - Vary communication latency with a fixed hierarchy.
- **Human approval:** Required; no decision is executed.

### Business Continuity Agent

Prioritise restoration staffing and continuity handover comparisons while keeping approvals fixed.

- **Evidence:** Time to respond: 489.16 min; Time to recover: 629.83 min; Service interruption: 629.83 min. Recovery minus response: 140.66 min.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions. Illustrative trigger: 60 min, not a recovery target.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Test a staffed shift without changing approvals.
  - Repeat with a longer recovery distribution.
- **Human approval:** Required; no decision is executed.

### Risk Assessment Agent

Compare single and simultaneous incident workloads under matched seeds; review modelled resource contention and indicator uncertainty.

- **Evidence:** Resource utilisation: 9.48 %; Model-defined resilience indicator: 38.11 /100; Service interruption: 629.83 min. Reported timeline contains 51 events, not an incident count.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Vary capacity at fixed policy and arrival times.
  - Stress-test availability assumptions.
- **Human approval:** Required; no decision is executed.

### Policy Evaluation Agent

Duplicate the reference configuration, change one assumption, and compare paired outcomes with confidence intervals and sensitivity checks.

- **Evidence:** Time to authorise: 429.72 min; Administrative delay: 408.42 min; Time to recover: 629.83 min; Approval chain length: 3 count.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions. A single run cannot establish a comparative effect.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Keep the no-change reference.
  - Test hybrid policy separately.
- **Human approval:** Required; no decision is executed.

### Executive Reporting Agent

Present the timeline, assumptions, seed, outcomes and bottlenecks as simulation evidence. Obtain authorised human review before any real-world policy.

- **Evidence:** Time to acknowledge: 21.3 min; Time to authorise: 429.72 min; Time to respond: 489.16 min; Time to recover: 629.83 min; Service interruption: 629.83 min.
- **Assumptions:** Synthetic Digital service disruption scenario; Centralised policy. Timings depend on configured distributions.
- **Uncertainty:** A simulated observation, not a measured real-world effect. Repeat with paired seeds and alternative assumptions before proposing any policy.
- **Alternatives:**
  - Provide the reproducible dataset.
  - Present aggregate outcomes with limitations.
- **Human approval:** Required; no decision is executed.

## Research limitations

- Synthetic organisations and distributions only. Generalisation requires authorised validation.
- Utilisation is a model percentage; resilience is a model-defined score, not official maturity or actual national resilience.
- A simulated result cannot establish causality without controlled comparisons, repeatability and sensitivity analysis.
- No government infrastructure, confidential records or real incident procedures are used; no NCSC affiliation or endorsement is claimed.
- Consult the strategy alignment document for public references; alignment is conceptual, not compliance.

**Approval status:** research output only; proposed policy options pending authorised human review.
