"""MIZAN synthetic governance simulator. Python 3.12 standard library only.

All timings are simulated assumptions in elapsed minutes. No live systems,
real incident records, or automated authority to act. Human approvals are
represented as events for research and never delegate real-world authority.
"""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from datetime import datetime, date, timedelta, timezone
from hashlib import sha256
from heapq import heappop, heappush
from math import ceil, isfinite, sqrt
from random import Random
from statistics import mean, stdev
from typing import Any

VERSION = "1.0.0"
BAHRAIN = timezone(timedelta(hours=3), "Asia/Bahrain")  # fixed UTC+03, no zoneinfo DB dependency
METRICS = (
    "acknowledge", "escalate", "authorise", "respond", "recover",
    "approval_chain", "admin_delay", "utilisation", "interruption", "resilience",
)
SCENARIOS = {
    "service_disruption": (1.0, 1.0, True, "Fictional public service degradation"),
    "confidentiality": (1.15, 1.25, True, "Synthetic confidentiality incident"),
    "cloud": (0.85, 1.4, False, "Synthetic cloud interruption"),
    "supplier": (1.2, 1.6, False, "Fictional third-party service interruption"),
    "comms": (1.1, 1.2, True, "Synthetic coordination outage"),
    "leadership_unavailable": (1.0, 1.0, True, "Fictional leadership absence"),
    "simultaneous": (1.0, 1.2, True, "Concurrent fictional emergencies"),
}
POLICIES = {"centralised", "decentralised", "hybrid", "delegated"}
MAX_HORIZON = 60 * 24 * 365
MAX_ROLES = 40
MAX_RUNS = 1000

def default_config() -> dict:
    """Synthetic illustrative organisation; editable, not official Bahrain procedure."""
    def role(id, name, name_ar, parent, authority, approval, delay, service,
             availability=100, shift="office", capacity=1):
        return dict(id=id, name=name, name_ar=name_ar, parent=parent,
                    authority=authority, approval=approval, delay=delay,
                    service=service, availability=availability, shift=shift,
                    capacity=capacity)
    return {
        "name": "Fictional Digital Services Authority",
        "scenario": "service_disruption",
        "policy": "centralised",
        "start": "2027-01-03T02:00",
        "timezone": "Asia/Bahrain",
        "seed": 42,
        "roles": [
            role("executive", "Executive leadership", "القيادة التنفيذية", None, 4, True, 15, 25, 95),
            role("director", "Department director", "مدير الإدارة", "executive", 3, True, 10, 18, 95),
            role("security", "Cybersecurity management", "إدارة الأمن السيبراني", "director", 2, True, 8, 15, 98, "always"),
            role("response", "Incident response team", "فريق الاستجابة للحوادث", "security", 1, True, 4, 10, 99, "always", 2),
            role("it", "IT recovery team", "فريق استعادة تقنية المعلومات", "director", 1, False, 5, 12, 99, "always", 2),
            role("legal", "Legal coordination", "التنسيق القانوني", "director", 1, False, 8, 12),
            role("communications", "Communications", "الاتصالات", "director", 1, False, 6, 10, 98, "always"),
            role("external", "External coordination", "التنسيق الخارجي", "executive", 1, False, 8, 15, 98, "always"),
        ],
        "calendar": {
            "workdays": [6, 0, 1, 2, 3], "office_start": 8, "office_end": 15,
            "ramadan": False, "ramadan_start": 9, "ramadan_end": 14,
            "holidays": [],
        },
        "params": {
            "detection": 12, "response": 45, "recovery": 120, "communication": 8,
            "emergency": True, "incidents": 2,
        },
    }

def _num(value: Any, label: str, lo: float, hi: float, integer=False):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be numeric.")
    try:
        n = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be numeric.") from None
    if not isfinite(n) or not lo <= n <= hi or (integer and not n.is_integer()):
        raise ValueError(f"{label} must be {'an integer' if integer else 'a number'} between {lo} and {hi}.")
    return int(n) if integer else n

def _bool(value, label):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, str)):
        s = str(value).strip().lower()
        if s in {"1", "true", "yes", "required", "approve", "mandatory", "on"}:
            return True
        if s in {"0", "false", "no", "optional", "none", "not required", "off"}:
            return False
    raise ValueError(f"{label} must be a boolean.")

def _str(value, label, limit=160):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{label} must be text of 1–{limit} characters.")
    return value.strip()

def _authority(value, label):
    if isinstance(value, str):
        aliases = {
            "none": 0, "staff": 0, "operational": 1, "team": 1, "local": 1,
            "manager": 2, "management": 2, "department": 3, "director": 3,
            "executive": 4, "leadership": 4, "senior": 4, "high": 4,
        }
        value = aliases.get(value.strip().lower(), value)
    return _num(value, label, 0, 4, True)

def validate(config: dict | None) -> dict:
    """Return a validated normalized configuration without modifying input."""
    if config is None:
        config = {}
    if not isinstance(config, dict):
        raise ValueError("Configuration must be an object.")
    d = default_config()
    for key in ("name", "scenario", "policy", "start", "timezone", "seed", "roles"):
        if key in config:
            d[key] = deepcopy(config[key])
    for key in ("calendar", "params"):
        incoming = config.get(key, {})
        if not isinstance(incoming, dict):
            raise ValueError(f"{key} must be an object.")
        d[key].update(deepcopy(incoming))
    d["name"] = _str(d["name"], "Organisation name")
    if not isinstance(d["scenario"], str) or d["scenario"] not in SCENARIOS:
        raise ValueError("Unknown fictional scenario.")
    if not isinstance(d["policy"], str) or d["policy"] not in POLICIES:
        raise ValueError("Unknown approval policy.")
    if d["timezone"] != "Asia/Bahrain":
        raise ValueError("Timezone must be Asia/Bahrain.")
    try:
        start = datetime.fromisoformat(d["start"])
        start = start.replace(tzinfo=BAHRAIN) if start.tzinfo is None else start.astimezone(BAHRAIN)
        if not 2000 <= start.year <= 2099:
            raise ValueError
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Start must be an ISO datetime in years 2000–2099 (Asia/Bahrain).") from None
    d["start"] = start.isoformat()
    d["seed"] = _num(d["seed"], "Random seed", 0, 2**32-1, True)
    roles = d["roles"]
    if not isinstance(roles, list) or not 1 <= len(roles) <= MAX_ROLES:
        raise ValueError(f"Configure 1–{MAX_ROLES} roles.")
    seen = set()
    normalized = []
    for i, r in enumerate(roles):
        if not isinstance(r, dict):
            raise ValueError("Each organisational role must be an object.")
        id = _str(r.get("id"), f"Role {i+1} identifier", 80)
        if id in seen:
            raise ValueError(f"Duplicate role identifier: {id}")
        seen.add(id)
        parent = r.get("parent")
        if parent == "":
            parent = None
        if parent is not None:
            parent = _str(parent, f"{id} parent", 80)
        name = _str(r.get("name", id), f"{id} name")
        name_ar = r.get("name_ar", "")
        if not isinstance(name_ar, str) or len(name_ar) > 160:
            raise ValueError(f"{id} Arabic name must be text up to 160 characters.")
        shift = r.get("shift", "office")
        if not isinstance(shift, str) or shift not in {"office", "always", "night"}:
            raise ValueError(f"{id} shift must be office, always, or night.")
        normalized.append(dict(
            id=id, name=name, name_ar=name_ar, parent=parent,
            authority=_authority(r.get("authority", 1), f"{id} authority"),
            approval=_bool(r.get("approval", True), f"{id} approval"),
            delay=_num(r.get("delay", 5), f"{id} communication delay", 0, 1440),
            service=_num(r.get("service", 10), f"{id} processing time", 0, 1440),
            availability=_num(r.get("availability", 100), f"{id} availability", 0, 100),
            shift=shift, capacity=_num(r.get("capacity", 1), f"{id} capacity", 1, 20, True)
        ))
    ids = {r["id"]: r for r in normalized}
    for r in normalized:
        if r["parent"] is not None and r["parent"] not in ids:
            raise ValueError(f"Unknown parent for role {r['id']}.")
        trail = {r["id"]}
        node = r
        while node["parent"] is not None:
            p = node["parent"]
            if p in trail:
                raise ValueError("The organisational hierarchy contains a cycle.")
            trail.add(p)
            node = ids[p]
    d["roles"] = normalized
    cal = d["calendar"]
    days = cal["workdays"]
    if not isinstance(days, list) or not days:
        raise ValueError("Select at least one working weekday (Python Monday=0, Sunday=6).")
    cal["workdays"] = sorted({_num(v, "Working weekday", 0, 6, True) for v in days})
    for key in ("office_start", "office_end", "ramadan_start", "ramadan_end"):
        cal[key] = _num(cal[key], key, 0, 24)
    if cal["office_end"]-cal["office_start"] < 1 or cal["ramadan_end"]-cal["ramadan_start"] < 1:
        raise ValueError("Office and Ramadan work periods must each be at least one hour.")
    cal["ramadan"] = _bool(cal["ramadan"], "Ramadan schedule")
    holidays = cal["holidays"]
    if isinstance(holidays, str):
        holidays = [s.strip() for s in holidays.split(",") if s.strip()]
    if not isinstance(holidays, list) or len(holidays) > 365:
        raise ValueError("Holidays must be an array of at most 365 ISO dates.")
    try:
        cal["holidays"] = sorted(set(date.fromisoformat(x).isoformat() for x in holidays))
    except (TypeError, ValueError):
        raise ValueError("Holidays must use YYYY-MM-DD.") from None
    params = d["params"]
    for key in ("detection", "response", "recovery", "communication"):
        params[key] = _num(params[key], key, 0 if key == "communication" else 1, 1440)
    params["emergency"] = _bool(params["emergency"], "Emergency flag")
    params["incidents"] = _num(params["incidents"], "Incident count", 1, 12, True)
    return d

def _random(seed: int, *key: Any) -> Random:
    # Semantic random streams preserve common random numbers on shared stages
    # even when a policy variant adds, delegates or removes approval events.
    digest = sha256(repr((seed, *key)).encode("utf-8")).digest()
    return Random(int.from_bytes(digest[:16], "big"))

def _jitter(seed, incident, stage, role, purpose, base, spread=.2):
    if base == 0:
        return 0.0
    return base * _random(seed, incident, stage, role, purpose).triangular(1-spread, 1+spread, 1)

class Calendar:
    def __init__(self, cfg):
        self.origin = datetime.fromisoformat(cfg["start"])
        self.workdays = set(cfg["calendar"]["workdays"])
        self.holidays = set(cfg["calendar"]["holidays"])
        cal = cfg["calendar"]
        self.begin = cal["ramadan_start"] if cal["ramadan"] else cal["office_start"]
        self.end = cal["ramadan_end"] if cal["ramadan"] else cal["office_end"]

    def timestamp(self, minute):
        return self.origin + timedelta(minutes=minute)

    def offset(self, dt):
        return (dt-self.origin).total_seconds()/60

    def windows(self, day, shift):
        midnight = datetime.combine(day, datetime.min.time(), BAHRAIN)
        if shift == "always":
            return [(self.offset(midnight), self.offset(midnight+timedelta(days=1)))]
        if shift == "night":
            return [(self.offset(midnight), self.offset(midnight+timedelta(hours=8))),
                    (self.offset(midnight+timedelta(hours=20)), self.offset(midnight+timedelta(days=1)))]
        if day.weekday() not in self.workdays or day.isoformat() in self.holidays:
            return []
        return [(self.offset(midnight+timedelta(hours=self.begin)),
                 self.offset(midnight+timedelta(hours=self.end)))]

    def next_window(self, minute, shift):
        if minute >= MAX_HORIZON-1e-8:
            raise ValueError("Simulation exceeded its one-year research horizon.")
        if shift == "always":
            return minute, MAX_HORIZON
        day = self.timestamp(minute).date()
        for i in range(367):
            for begin, end in self.windows(day+timedelta(days=i), shift):
                if end > minute+1e-8:
                    if max(begin, minute) > MAX_HORIZON:
                        raise ValueError("No staffing window within the one-year simulation horizon.")
                    return max(begin, minute), end
        raise ValueError("No staffing window within the one-year simulation horizon.")

    def service(self, ready, minutes, shift):
        """Return first start, completion, calendar pause minutes."""
        start, limit = self.next_window(ready, shift)
        remaining, t, pause = minutes, start, 0.0
        while remaining > max(0, limit-t)+1e-8:
            remaining -= max(0, limit-t)
            next_start, next_end = self.next_window(limit, shift)
            pause += next_start-limit
            t, limit = next_start, next_end
        finish = t+remaining
        if finish > MAX_HORIZON:
            raise ValueError("Simulation exceeded its one-year research horizon.")
        return start, finish, pause

    def available_minutes(self, shift, duration):
        if shift == "always":
            return duration
        first, last = self.origin.date(), self.timestamp(duration).date()
        return sum(max(0.0, min(duration, end)-max(0.0, begin))
                   for i in range((last-first).days+1)
                   for begin, end in self.windows(first+timedelta(days=i), shift))

def _role_choice(roles, tokens, fallback):
    # Role selection uses role labels/IDs, not hidden data or actual procedures.
    for token in tokens:
        for r in roles:
            if token in f"{r['id']} {r['name']}".lower():
                return r
    return fallback

def _approval_route(cfg, lead, executive):
    by_id = {r["id"]: r for r in cfg["roles"]}
    full = []
    r = lead
    while r["parent"] is not None:
        r = by_id[r["parent"]]
        full.append(r)
    if not full:
        full = [lead]
    # Require human approval even if the user marks every role optional.
    nearest = next((r for r in full if r["approval"] and r["authority"] >= 1),
                   next((r for r in full if r["authority"]>=1), full[0]))
    top = full[-1]
    if cfg["policy"] == "centralised":
        route = [r for r in full if r["approval"]]
        if top not in route:
            route.append(top)
    elif cfg["policy"] == "decentralised":
        route = [nearest]
    elif cfg["policy"] == "delegated" and cfg["params"]["emergency"]:
        route = [lead if lead["authority"] >= 1 else nearest]
    else:  # hybrid or non-emergency delegated
        route = [nearest]
        if SCENARIOS[cfg["scenario"]][2] and top not in route:
            route.append(top)
    return route or [top]

def simulate(config: dict | None = None) -> dict:
    cfg = validate(config)
    roles, params, seed = cfg["roles"], cfg["params"], cfg["seed"]
    scenario = cfg["scenario"]
    response_mul, recovery_mul, _, label = SCENARIOS[scenario]
    root = max((r for r in roles if r["parent"] is None), key=lambda r: r["authority"])
    lead = _role_choice(roles, ("incident response", "response", "soc", "cybersecurity", "security"), root)
    executive = _role_choice(roles, ("executive", "leadership", "director"), root)
    it = _role_choice(roles, ("it recovery", "technical", "restoration", "network", "it team", "it"), lead)
    coordination = _role_choice(roles, ("external coordination", "communications", "coordination", "comms"), lead)
    management = _role_choice(roles, ("cybersecurity management", "security", "management", "manager"), lead)
    route = _approval_route(cfg, lead, executive)
    cal = Calendar(cfg)
    # The event queue is ordered by event readiness and insertion sequence. Each
    # role has finite staff slots, reserved until service completes including pauses.
    queue, seq, timeline = [], 0, []
    slots = {r["id"]: [0.0]*r["capacity"] for r in roles}
    busy = defaultdict(float)
    blocked = defaultdict(float)
    incident_data = {}
    def emit(t, event, role, detail, inc):
        timeline.append(dict(time=round(t, 3), event=event, role=role["name"],
                             role_id=role["id"], detail=detail, incident=inc,
                             timestamp=cal.timestamp(t).isoformat(timespec="seconds")))
    def schedule(t, inc, stage, index=0):
        nonlocal seq
        seq += 1
        heappush(queue, (t, seq, inc, stage, index))
    def wait_reason(role, inc, stage, value, reason, ready):
        if value > .001:
            blocked[(role["id"], role["name"], reason)] += value
            emit(ready, "Wait", role, f"{reason}: {value:.1f} min", inc)

    def service(t, inc, stage, role, base, done, index=0, communication=True):
        random_stage = "approval" if stage.startswith("approval") else stage
        delay = _jitter(seed, inc, random_stage, role["id"], "comms",
                        (params["communication"] * (3 if scenario == "comms" else 1)+role["delay"]) if communication else 0)
        wait_reason(role, inc, stage, delay, "Communication handoff", t)
        ready = t + delay
        # Availability is an assumed chance of staffing at the time a task
        # arrives; failure incurs a bounded stochastic callback delay, not
        # permanent failure. Explicit leadership absence adds a further delay.
        random = _random(seed, inc, random_stage, role["id"], "availability")
        unavail = random.uniform(30, 180) if random.random()*100 >= role["availability"] else 0
        if scenario == "leadership_unavailable" and role["id"] == executive["id"] and stage.startswith("approval"):
            unavail += _jitter(seed, inc, random_stage, role["id"], "leadership absence", 240)
        wait_reason(role, inc, stage, unavail, "Temporary staff unavailability", ready)
        ready += unavail
        schedule(ready, inc, "service_arrive", (stage, role, base, done, index))

    def assign(ready, inc, task):
        stage, role, base, done, index = task
        # Resource dispatch takes place at actual arrival after handoff and
        # callback delays, not when the preceding stage is first requested.
        slot_idx = min(range(len(slots[role["id"]])), key=slots[role["id"]].__getitem__)
        queued = max(0.0, slots[role["id"]][slot_idx]-ready)
        wait_reason(role, inc, stage, queued, "Staff capacity queue", ready)
        slot_ready = ready + queued
        duration = _jitter(seed, inc, "approval" if stage.startswith("approval") else stage, role["id"], "work", base)
        start, finish, pause = cal.service(slot_ready, duration, role["shift"])
        wait_reason(role, inc, stage, start-slot_ready, "Outside staffed hours / holiday", slot_ready)
        wait_reason(role, inc, stage, pause, "Service pause outside staffed hours", start)
        emit(start, "Stage start", role, stage, inc)
        slots[role["id"]][slot_idx] = finish
        busy[role["id"]] += duration
        if stage.startswith("approval"):
            blocked[(role["id"], role["name"], "Approval processing")] += duration
        schedule(finish, inc, done, index)

    n = params["incidents"]
    # Concurrent scenario begins all incidents together, other scenarios use a
    # synthetic 10 min spacing (seeded workload stimuli are identical in A/B).
    for i in range(n):
        inc = f"I{i+1}"
        start = 0.0 if scenario == "simultaneous" else float(i*10)
        incident_data[inc] = {"start": start}
        schedule(start, inc, "detect")
    while queue:
        t, _, inc, stage, index = heappop(queue)
        rec = incident_data[inc]
        if stage == "service_arrive":
            assign(t, inc, index)
        elif stage == "detect":
            emit(t, "Incident starts", lead, label, inc)
            detect = t+_jitter(seed, inc, "detection", "system", "detection", params["detection"])
            emit(detect, "Alert received", lead, "Synthetic alert available", inc)
            schedule(detect, inc, "ack")
        elif stage == "ack":
            service(t, inc, "acknowledgement", lead, max(1, lead["service"]), "ack_done", communication=False)
        elif stage == "ack_done":
            rec["acknowledge"] = t-rec["start"]
            emit(t, "Acknowledged", lead, "Incident acknowledged by simulated responder", inc)
            schedule(t, inc, "escalate")
        elif stage == "escalate":
            service(t, inc, "escalation", management, max(1, management["service"]*.5), "escalate_done")
        elif stage == "escalate_done":
            rec["escalate"] = t-rec["start"]
            emit(t, "Escalated", management, "Referred for simulated human decision", inc)
            if cfg["policy"] == "delegated" and params["emergency"]:
                emit(t, "Emergency delegation", route[0], "Hypothetical delegated authority; simulated approval still required", inc)
            schedule(t, inc, "approval", 0)
        elif stage == "approval":
            approver = route[index]
            service(t, inc, f"approval {index+1}", approver, max(1, approver["service"]), "approval_done", index)
        elif stage == "approval_done":
            approver = route[index]
            emit(t, "Human approval (simulated)", approver, "Modelled sign-off only; no operational action authorised", inc)
            if index+1 < len(route):
                schedule(t, inc, "approval", index+1)
            else:
                rec["authorise"] = t-rec["start"]
                emit(t, "Authorised (simulated)", approver, "All modelled approval requirements completed", inc)
                schedule(t, inc, "respond")
        elif stage == "respond":
            service(t, inc, "defensive response", lead, params["response"]*response_mul, "respond_done")
        elif stage == "respond_done":
            rec["respond"] = t-rec["start"]
            emit(t, "Response completed", lead, "Hypothetical defensive coordination completed", inc)
            schedule(t, inc, "recovery")
        elif stage == "recovery":
            # External handoff is explicit for supplier/cloud/confidentiality.
            if scenario in {"supplier", "cloud", "confidentiality"}:
                service(t, inc, "external coordination", coordination, max(1, coordination["service"]), "restore")
            else:
                schedule(t, inc, "restore")
        elif stage == "restore":
            service(t, inc, "service restoration", it, params["recovery"]*recovery_mul, "restored")
        elif stage == "restored":
            rec["recover"] = t-rec["start"]
            rec["interruption"] = rec["recover"]
            rec["admin_delay"] = rec["authorise"]-rec["acknowledge"]
            rec["approval_chain"] = len(route)
            # Transparent bounded *illustrative* score, not a national metric:
            # 1 if interruption within the 4-hour target, inversely downweighted thereafter.
            rec["resilience"] = 100*min(1, 240/max(.001, rec["interruption"]))
            rec["end"] = t
            emit(t, "Service restored", it, "Hypothetical restoration complete; no real service affected", inc)
    horizon = max(r["end"] for r in incident_data.values())
    cap = {r["id"]: cal.available_minutes(r["shift"], horizon)*r["capacity"] for r in roles}
    total_cap = sum(cap.values())
    metrics = {k: round(mean(r[k] for r in incident_data.values()), 3) for k in METRICS if k != "utilisation"}
    metrics["utilisation"] = round(min(100.0, 100*sum(busy.values())/total_cap) if total_cap else 0.0, 3)
    metrics = {k: metrics[k] for k in METRICS}
    timeline.sort(key=lambda x: x["time"])
    bottlenecks = sorted(
        [dict(role=name, role_id=id, minutes=round(v, 3), reason=why)
         for (id, name, why), v in blocked.items() if v > .001],
        key=lambda b: (-b["minutes"], b["role"], b["reason"]))
    return dict(
        engine_version=VERSION, config=cfg, metrics=metrics, timeline=timeline,
        bottlenecks=bottlenecks,
        approval_route=[r["id"] for r in route],
        incidents=[dict(id=inc, **{k:round(v,3) for k,v in rec.items()}) for inc,rec in incident_data.items()],
        roles=[dict(id=r["id"], name=r["name"], busy_minutes=round(busy[r["id"]],3),
                    available_minutes=round(cap[r["id"]],3),
                    utilisation=round(min(100, 100*busy[r["id"]]/cap[r["id"]]) if cap[r["id"]] else 0,3))
               for r in roles],
        assumptions=[
            "Synthetic model only: no actual organisation, governmental procedure, incident or service data.",
            "Asia/Bahrain fixed UTC+03. Python weekdays Monday=0 through Sunday=6. Office roles wait outside configured hours and holidays.",
            "Night staffing is assumed 20:00–08:00 daily; always/on-call staffing is continuously available. Off-duty periods pause work.",
            "Availability is probability of immediate staffing; missed availability adds a 30–180 minute callback delay, not an infinite absence. Leadership scenario adds a synthetic four-hour absence.",
            "Service and communication durations have triangular ±20% relative variation (mode at the base); synthetic scenario multipliers modify response/recovery.",
            "Each role has finite parallel capacity; non-preemptive first-ready scheduling. Shared capacity includes all synthetic incidents.",
            "Each scenario requires simulated human approval. Delegated authority changes the hypothetical approver only and never authorises operational activity.",
            "Stage metrics are elapsed minutes from each incident's start and averaged across incidents; admin delay is acknowledgement-to-authorisation. Response completes at modelled defensive response completion. Interruption equals incident-to-restoration.",
            "Utilisation is total busy staff-minutes divided by total rostered capacity-minutes over the observed horizon. Resilience is illustrative 100 × min(1, 240 / interruption minutes), not a validated national indicator.",
            "Concurrent scenario starts all incidents at time zero. Other scenarios start fictional incidents 10 minutes apart.",
        ],
    )

def _quantile(s, p):
    if not s:
        return 0.0
    s = sorted(s)
    pos = (len(s)-1)*p
    lo = int(pos)
    return s[lo]+(s[min(lo+1,len(s)-1)]-s[lo])*(pos-lo)

def _stat(s):
    center = mean(s)
    # Normal approximation to confidence interval for simulation mean.
    # n=1 has no variance estimate; mark explicitly with null, not zero width.
    half = 1.96*stdev(s)/sqrt(len(s)) if len(s)>1 else None
    return dict(mean=round(center,3),
                low=round(center-half,3) if half is not None else None,
                high=round(center+half,3) if half is not None else None,
                p50=round(_quantile(s,.5),3), p95=round(_quantile(s,.95),3))

def experiment(config, runs=100, seed=42):
    cfg = validate(config)
    n = _num(runs, "Monte Carlo runs", 1, MAX_RUNS, True)
    seed = _num(seed, "Experiment seed", 0, 2**32-1, True)
    stream = Random(seed)
    rows, example = [], None
    for i in range(n):
        run_seed = stream.getrandbits(32)
        r = simulate(dict(cfg, seed=run_seed))
        if i==0:
            example = r
        rows.append(dict(seed=run_seed, run=i+1, **r["metrics"]))
    return dict(runs=n, seed=seed, engine_version=VERSION,
                summary={k:_stat([r[k] for r in rows]) for k in METRICS},
                rows=rows, example=example,
                methodology="Independent deterministic run seeds derived from experiment seed. Approximate 95% normal mean CI (null bounds for one run); empirical linear-interpolated p50/p95. Conditional on synthetic assumptions, not real-world uncertainty.")

def compare(configA, configB, runs=100, seed=42):
    a = experiment(configA, runs, seed)
    b = experiment(configB, runs, seed)
    deltas = {k:_stat([y[k]-x[k] for x,y in zip(a["rows"], b["rows"])]) for k in METRICS}
    return dict(baseline=a, variant=b, deltas=deltas,
                methodology="Paired common run seeds and stable semantic random streams; deltas = variant − baseline. Approximate 95% normal confidence intervals on paired differences.")


def sensitivity(config, variable, values, runs=100, seed=42):
    """Single-variable sweep using the same run seeds at each setting.

    Supported variables: policy, params.{detection,response,recovery,communication,
    emergency,incidents}, calendar.{office_start,office_end,ramadan}, or
    roles.<id>.{availability,capacity,service,delay,shift,approval,authority}.
    """
    cfg=validate(config)
    if not isinstance(variable,str) or not isinstance(values,list) or not 1<=len(values)<=8:
        raise ValueError("Sensitivity sweep needs a variable and 1–8 values.")
    n=_num(runs,"Monte Carlo runs",1,MAX_RUNS,True)
    if n*len(values)>2000:
        raise ValueError("Limit sensitivity sweeps to 2,000 total simulations.")
    settings=[]
    for value in values:
        v=deepcopy(cfg); path=variable.split(".")
        if path==["policy"]:
            v["policy"]=value
        elif len(path)==2 and ((path[0]=="params" and path[1] in ("detection","response","recovery","communication","emergency","incidents")) or (path[0]=="calendar" and path[1] in ("office_start","office_end","ramadan"))):
            v[path[0]][path[1]]=value
        elif len(path)==3 and path[0]=="roles" and path[2] in ("availability","capacity","service","delay","shift","approval","authority"):
            role=next((r for r in v["roles"] if r["id"]==path[1]),None)
            if role is None:
                raise ValueError("Unknown sensitivity role.")
            role[path[2]]=value
        else:
            raise ValueError("Unsupported sensitivity variable.")
        result=experiment(v,n,seed)
        settings.append(dict(value=value,summary=result["summary"],rows=result["rows"]))
    return dict(variable=variable,runs=n,seed=seed,settings=settings,methodology="One-variable sweep; identical run seeds for every setting.")
