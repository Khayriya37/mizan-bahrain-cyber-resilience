# Academic paper outline — MIZAN | ميزان

**Working title:** *Organizational Decision Authority and Cyber Incident Response: A Reproducible Simulation Approach for Bahrain-Relevant Fictional Settings*

**Status:** proposal / research design only. No empirical findings, completed study, affiliations, approvals or predicted numerical improvements are claimed. Author contribution, supervisor and ethics requirements must be decided before submission.

## 1. Abstract (to write after results)

Context: approval hierarchies and resource availability can affect the coordination of cybersecurity incidents. Aim: simulate the consequences of alternative organizational decision arrangements. Method: parameterized discrete-event model with synthetic organizational roles, calendars, incidents and delayed messages; paired stochastic experiments; sensitivity analysis. Results: report outputs generated and independently checked; do not invent numerical results. Contribution: a transparent research prototype and research protocol. Limitations: synthetic assumptions, model simplification and no external validation against operational government data.

## 2. Introduction

- Motivation: resilience of digital services and organizational incident governance, in the context of Bahrain's publicly documented strategy.
- Gap: timed and reproducible exploration of decision-authority alternatives as a complement to qualitative discussion of incident-response governance. Do not assert a literature gap without a systematic literature review.
- Describe MIZAN as independent, not an NCSC affiliation, commissioned system or operational simulator.
- Research questions:
  - RQ1: Under identical synthetic scenario inputs, how do alternate approval patterns affect modeled time to authorize, respond and restore a service?
  - RQ2: How do availability schedules, communication delays and resource capacity interact with hierarchy?
  - RQ3: Which parameters contribute most to variability and adverse tails under the modeled assumptions?
  - RQ4: What accountability and governance considerations would a human reviewer need to examine before considering a proposed alternative authority policy?
- Example directional hypotheses (pre-register, not conclusions): increasing serial approval requirements may lengthen authorization latency; delegation may reduce availability-related waiting but could affect accountability and must preserve authorized human review; contention may have a nonlinear effect under concurrent simulated incidents.

## 3. Background and related work

- Review peer-reviewed evidence on organizational hierarchy, decision latency, incident management, administrative overhead, resilience and discrete-event simulation. Record databases, query strategy, screening rules and inclusion dates; separate theoretical claims from empirical findings.
- Connect findings with the author's own prior MSc dissertation only after verifying its exact title and methods; do not attribute unavailable dissertation data or re-use confidential interviews.
- Public strategy and standards: see [STRATEGY_ALIGNMENT.md](STRATEGY_ALIGNMENT.md) for official primary sources (Bahrain NCSC, NIST CSF 2.0 and SP 800-61r3). Treat them as context, not a validation dataset or compliance verdict.

## 4. Methods and model specification

- Describe organizational graph, directed edges, fictional role attributes, model calendar (Asia/Bahrain local time assumptions), human authorization events, arrival pattern, staffing/capacity and response stages exactly as implemented.
- Explain event scheduling, priority rules, queue service discipline, stochastic distributions, any retries/time-outs, definitions of start/end of each metric, thresholds and bounds. Document approximations and events not modeled. Include pseudocode and parameter schema.
- Define independent variables: policy variant, approval-chain structure, modeled communications delay, schedule, staffing and incident concurrency. Hold scenario class, starting state and other parameters fixed for a single-factor experiment.
- Specify dependent variables precisely before interpreting: time-to-acknowledgment/escalation/authorization/response/recovery (state whether measured from incident or previous phase), modeled outage duration, waiting or administrative delay, approval-chain count, utilization, and any composite resilience proxy (formula, weighting and nonofficial status).
- Propose paired Monte Carlo replications using equal seed sets between baseline and variant. Run a reproducibility check using the same code/configuration/seed. If model variants change the order of random draws, identical initial seeds are not necessarily fully matched random streams; document the actual random-number design and interpret cautiously.
- Define number of replications using pilot variance or target interval precision, then record the actual number. Report mean, median, upper-tail quantiles and a confidence interval for the relevant mean; for a difference, compute uncertainty from per-replication paired differences rather than treating interval overlap as a paired significance test. Avoid treating multiple incidents in the same replication as statistically independent.
- Sensitivity: vary one input at a time across plausible declared synthetic ranges while maintaining controls; optionally add a pre-specified factorial design for interactions. Distinguish this screening analysis from global sensitivity or causal inference about real institutions.
- Version all inputs, assumptions, software and exported observations. Separate reproducibility checks (same outputs given identical inputs) from model validity (does the model adequately represent the intended phenomenon?).

## 5. Example research matrix (fictional, planned)

| Trial family | Baseline | Single intended change | Outcome of interest |
|---|---|---|---|
| Approval architecture | Centralized | Hybrid or decentralized approval routing | Authorization latency and modeled service interruption |
| Availability | Always available | One fictional role office-hours only | Waiting time and delay distribution |
| Communication | Declared baseline communication delay | Higher delay | Escalation time |
| Staffing | Fixed modeled capacity | Higher/lower capacity | Queues and utilization |
| Concurrent crisis | One synthetic incident | Two simultaneous synthetic incidents | Tail delays, resource competition |
| Emergency delegation | No alternate authority | Explicitly permitted fictional delegation | Authorization time, approval path and human review requirements |

Record baseline configuration and seed before each experiment; do not infer a real organizational weakness from fictional simulations.

## 6. Verification and validation

- Unit tests: configurable graph validity, deterministic seed repeatability, time-order invariants, nonnegative delays, calendar boundaries, contention and approval-route constraints.
- Check hand-computable deterministic cases; inspect event traces and use monotonicity tests only where such behavior is a documented model invariant.
- Where implemented, test exported datasets and compare computed summary statistics to a separate reference calculation.
- Face validation: invite independent reviewers to assess model semantics using synthetic examples; obtain required approvals before any institutional participation. Empirical calibration would require future authorized, de-identified data with an approved protocol, not this prototype.
- Record test scope, software version and any known defects. Automated tests establish specified behavior, not security certification or external validity.

## 7. Results section (placeholder)

Populate with **actual outputs** from saved, versioned simulation runs. Include configuration hashes or equivalent version identifiers, sample size, seed, metric units and uncertainty. Suggested figures: single event timeline, paired baseline/variant response-time comparison, waiting-time decomposition, tail statistics and sensitivity plot. Exclude fabricated values and speculative claims.

## 8. Discussion, limitations and ethics

Interpret modeled effects only within the declared assumptions. Discuss why results may differ across calendar rules, resource queues, incident severity and unknown parameters. Delays alone do not establish response quality, legal compliance or acceptable risk. Faster authorization may trade off against accountability or decision quality. Explain any simplifications: static role graph, abstract incident process, limited dependencies, fictional distributions, no actual regulatory notification, no validated national benchmarks, potential omitted variables, and optional advisory logic not expert authority.

Use synthetic data exclusively. Do not model real internal government procedures, personnel, identities, incident logs or restricted infrastructure. Report only aggregate and simulated observations. Any real-world deployment, empirical evaluation or policy recommendation needs institutional authorization, ethics review as applicable and independent security/governance assessment.

## 9. Conclusion (to write after evaluation)

Summarize tested software behavior and conditional experimental findings, not unsupported national claims. Discuss next validation steps and possible research extensions. Cite official sources with their versions and clearly state independent project status.

## 10. Reproducibility appendix

- Repository/version and install instructions.
- Simulation input schema and representative synthetic fixtures.
- Run configuration, seeds, experiment count, and machine/software information.
- Metric definitions and confidence-interval method.
- Exported raw records and code that produced each figure.
- Completed tests, known defects and explicitly untested functionality.
- Research-ethics/data-handling statement.

