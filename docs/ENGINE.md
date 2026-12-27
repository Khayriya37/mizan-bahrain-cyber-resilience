# MIZAN simulation engine 1.0 — research protocol

## Purpose and boundary

A fictional organisational decision process, **not** a model of NCSC internal
processes, real incidents or an operational response system. No network, AI
provider, personal data, government systems, or actual approval authority.
Every critical sign-off is a simulated mandatory human-approval event.

## Model

Time is in elapsed simulated minutes from the first workload event, with an
explicit timezone of Asia/Bahrain UTC+03. The priority queue dispatches events
in chronological order (sequence number breaks ties). Each incident progresses
through detection, acknowledgement, escalation, approval route, defensive
coordination, recovery, and restoration. Service completion schedules the next
event. Handoff and callback delays happen before resource arrival, and arrivals
queue for the role's earliest staff slot. A capacity unit handles one task at a
time. Service pauses outside a rostered window; staff do not process tasks
during that pause. Modelled assignments are non-preemptive.

Roles form an editable acyclic directed parent forest. Selection of responder,
management, coordination and recovery roles uses role names and identifiers,
then falls back to an available root or lead. Approval routing follows the
incident lead's ancestral chain, not an actual authority chart:

| Policy | Hypothetical model route |
|---|---|
| Centralised | Each ancestor with approval required, including final root |
| Decentralised | Nearest approval-capable authority (nearest authority fallback) |
| Hybrid | Nearest authority; final ancestor also required in higher-criticality scenarios |
| Delegated | In emergency, authorised lead (nearest authority fallback), still human approval; outside emergency, hybrid rule |

Approval duration and handoff are explicit events, not attack execution.
Workdays use Python numbering (Mon=0, Sun=6); the default illustrative
Sun–Thu calendar uses 08:00–15:00, with optional illustrative Ramadan 09:00–14:00.
Holiday dates are user-configured rather than authoritative holiday lists.
Night shifts are daily 20:00–08:00; always shifts are 24 hours/day.
Calendar windows must each be at least one hour. Every simulation is bounded
to a one-year elapsed horizon.

Durations are triangular random draws within ±20% of input base values, mode
at 100%. All parameters are adjustable fictional assumptions. The scenarios
only affect response/recovery complexity, handoff overhead, staffing delays
and concurrence:

| Scenario | Response multiplier | Recovery multiplier | Additional assumption |
|---|---:|---:|---|
| Service disruption | 1.00 | 1.00 | Higher-criticality illustrative case |
| Confidentiality | 1.15 | 1.25 | Additional coordination |
| Cloud | 0.85 | 1.40 | Additional coordination |
| Supplier | 1.20 | 1.60 | Additional coordination |
| Communications | 1.10 | 1.20 | 3× communication baseline |
| Leadership unavailable | 1.00 | 1.00 | ~240 min extra executive approval delay |
| Simultaneous | 1.00 | 1.20 | All configured incidents start together |

For other scenarios fictional incidents start ten minutes apart. An availability
percentage is the chance of immediate staffing, not an uptime guarantee.
When a draw misses availability, a synthetic 30–180 min callback delay applies.
It does not simulate indefinite absent staff, real labour contracts or handover
processes. No real evidence supports default timing values.

## Measurements

All timing durations are elapsed minutes since each incident's start, reported
as a mean across incidents. Response is measured at completion of the
hypothetical defensive response step, recovery at modelled service restoration.
Interruption equals recovery elapsed; administrative delay is
acknowledgement-to-final-approval. Chain is approval count. Capacity utilisation
is observed role roster busy staff-minutes / rostered staff-minutes; global
utilisation uses the ratio of sums. It is **not** actual workforce performance.
The resilience indicator is a bounded illustrative score:
100 × min(1, 240 / interruption minutes), averaged across incidents.
The four-hour reference is a modelling choice, not a national SLA or standard.
Bottlenecks are aggregated per-role waiting and processing minutes across
incidents; sums can exceed elapsed wall-clock time because events may overlap.
Approval processing minutes are separately labelled.

## Reproducibility and statistics

Use an explicit experiment seed (32-bit integer), run count and engine version.
The deterministic Random instance derives per-run seeds, and SHA-256 semantic
task identifiers (seed, incident, stage, role, purpose) derive independent
draws. Shared semantic tasks preserve common random numbers between policies
where the corresponding role, stage and incident exist. No global RNG is used.
Comparisons report variant minus baseline using paired run-seed deltas.
Summary intervals are the normal approximation to a 95% confidence interval
for the simulation mean, mean ± 1.96 × sample standard error. Bounds are
null when n=1; intervals can be unreliable with small n or highly skewed
distributions. They measure Monte Carlo model uncertainty, not real-world
uncertainty. Percentiles are empirical linear-interpolated p50/p95. Sensitivity
sweeps vary one supported parameter across up to eight settings with the same
run seeds. Use at least 100 runs for exploratory comparisons and replicate
under different synthetic assumptions; do not infer causal government findings.

## Python API

- default_config() supplies the editable fictional organisation.
- validate(config) validates and normalizes a deep copy; raises ValueError.
- simulate(config) returns a JSON-compatible metrics/timeline/bottlenecks object;
  timeline includes elapsed time, event, role, role_id, detail, incident and ISO timestamp.
- experiment(config, runs, seed) returns per-run rows, summary and one full sample.
- compare(configA, configB, runs, seed) returns baseline and variant experiments,
  paired delta statistics for every metric.
- sensitivity(config, variable, values, runs, seed) returns settings and summaries.
  Supported variable examples: policy, params.communication, params.incidents,
  calendar.ramadan, roles.security.capacity, roles.executive.availability.

Run synthetic unit tests from repository root:
python -B -m unittest discover -s tests -p test_engine.py -v

No packages beyond Python 3.12 standard library. Test coverage includes exact
repeatability, stage ordering, timezone, weekend/holiday/Ramadan/night windows,
concurrency/contention, scenario behaviour, policy and human approvals,
paired experiments/sensitivity and invalid-input rejection. Simulated decisions
are advisory/hypothetical; any organisational policy change needs real
authorised review, evidence and separate validation.
