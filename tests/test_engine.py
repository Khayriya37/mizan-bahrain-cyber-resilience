"""Synthetic MIZAN validation and reproducibility tests, no external dependencies."""
import unittest
from copy import deepcopy
from datetime import datetime, timezone, timedelta
import json
import engine


class MizanEngineTests(unittest.TestCase):
    def test_reproducibility(self):
        c = engine.default_config()
        original = deepcopy(c)
        first = engine.simulate(c)
        self.assertEqual(first, engine.simulate(c))
        self.assertEqual(c, original)
        self.assertNotEqual(first["metrics"], engine.simulate(dict(c, seed=98))["metrics"])
        json.dumps(first, allow_nan=False)
        self.assertEqual(set(first["metrics"]), set(engine.METRICS))

    def test_timeline_and_stage_order(self):
        r = engine.simulate()
        times=[x["time"] for x in r["timeline"]]
        self.assertEqual(times,sorted(times))
        self.assertTrue(all(x["role_id"] for x in r["timeline"]))
        self.assertTrue(all(datetime.fromisoformat(x["timestamp"]).utcoffset()==timedelta(hours=3)
                            for x in r["timeline"]))
        for i in r["incidents"]:
            self.assertLessEqual(i["acknowledge"], i["escalate"])
            self.assertLessEqual(i["escalate"], i["authorise"])
            self.assertLessEqual(i["authorise"], i["respond"])
            self.assertLessEqual(i["respond"], i["recover"])
            self.assertAlmostEqual(i["admin_delay"], i["authorise"]-i["acknowledge"], places=2)
            self.assertEqual(i["interruption"], i["recover"])
            self.assertTrue(0<=i["resilience"]<=100)
        for role in r["roles"]:
            self.assertTrue(0<=role["utilisation"]<=100)

    def test_policy_human_approval(self):
        cfg=engine.default_config()
        c=engine.simulate(cfg)
        d=engine.simulate(dict(cfg,policy="delegated"))
        self.assertGreater(c["metrics"]["approval_chain"],d["metrics"]["approval_chain"])
        self.assertGreater(c["metrics"]["admin_delay"],d["metrics"]["admin_delay"])
        for x in (c,d):
            self.assertEqual(sum(e["event"]=="Human approval (simulated)" for e in x["timeline"]),
                             len(x["approval_route"])*cfg["params"]["incidents"])
        # Non-emergency delegation must not turn into automatic sign-off.
        n=engine.simulate(dict(cfg, policy="delegated",params=dict(cfg["params"],emergency=False)))
        self.assertNotIn("Emergency delegation",[e["event"] for e in n["timeline"]])

    def test_calendar_weekend_holiday_ramadan(self):
        c=engine.default_config()
        all_office=[dict(r,availability=100,shift="office") for r in c["roles"]]
        c["roles"]=all_office
        c["params"]["incidents"]=1
        c["start"]="2027-01-01T02:00" # Friday
        r=engine.simulate(c)
        self.assertGreater(r["metrics"]["acknowledge"],48*60)
        self.assertTrue(any("Outside staffed hours" in b["reason"] for b in r["bottlenecks"]))
        c["calendar"]["holidays"]=["2027-01-03"]
        h=engine.simulate(c)
        self.assertGreater(h["metrics"]["acknowledge"],r["metrics"]["acknowledge"]+20*60)
        c["calendar"]["ramadan"]=True
        ram=engine.simulate(c)
        self.assertGreater(ram["metrics"]["acknowledge"],h["metrics"]["acknowledge"]+50)

    def test_capacity_contention(self):
        c=engine.default_config()
        c["scenario"]="simultaneous"
        c["params"]["incidents"]=6
        c["roles"]=[dict(x, shift="always",availability=100,capacity=1) for x in c["roles"]]
        q=engine.simulate(c)
        self.assertTrue(any(x["reason"]=="Staff capacity queue" for x in q["bottlenecks"]))
        self.assertTrue(all(x["start"]==0 for x in q["incidents"]))
        expanded=engine.simulate(dict(c,roles=[dict(r,capacity=10) for r in c["roles"]]))
        self.assertGreater(q["metrics"]["recover"], expanded["metrics"]["recover"])
        self.assertFalse(any(x["reason"]=="Staff capacity queue" for x in expanded["bottlenecks"]))

    def test_leadership_and_communications_scenarios(self):
        base=engine.simulate({"scenario":"service_disruption"})
        absent=engine.simulate({"scenario":"leadership_unavailable"})
        self.assertGreater(absent["metrics"]["admin_delay"],base["metrics"]["admin_delay"])
        comms=engine.simulate({"scenario":"comms"})
        def comm(r): return sum(x["minutes"] for x in r["bottlenecks"] if x["reason"]=="Communication handoff")
        self.assertGreater(comm(comms),comm(base))
        for scenario in engine.SCENARIOS:
            self.assertTrue(engine.simulate({"scenario":scenario})["timeline"])

    def test_experiments_common_seeds_and_deltas(self):
        c=engine.default_config()
        a=engine.experiment(c,12,13)
        self.assertEqual(a,engine.experiment(c,12,13))
        self.assertEqual(len(a["rows"]),12)
        self.assertEqual(a["summary"]["recover"]["mean"],round(sum(x["recover"] for x in a["rows"])/12,3))
        self.assertLessEqual(a["summary"]["recover"]["low"],a["summary"]["recover"]["high"])
        self.assertIsNone(engine.experiment(c,1,13)["summary"]["recover"]["low"])
        same=engine.compare(c,c,12,13)
        self.assertTrue(all(v["mean"]==v["low"]==v["high"]==0 for v in same["deltas"].values()))
        b=engine.compare(c,dict(c,policy="delegated"),12,13)
        self.assertEqual([r["seed"] for r in b["baseline"]["rows"]],[r["seed"] for r in b["variant"]["rows"]])
        self.assertLess(b["deltas"]["recover"]["mean"],0)
        json.dumps(b, allow_nan=False)
        sens=engine.sensitivity(c,"params.communication",[1,30],5,13)
        self.assertGreater(sens["settings"][1]["summary"]["recover"]["mean"],sens["settings"][0]["summary"]["recover"]["mean"])

    def test_invalid_values(self):
        c=engine.default_config()
        for bad in [dict(c,seed=-1),dict(c,policy="unsupported"),dict(c,start="oops"),
                    dict(c,timezone="Europe/London"),dict(c,roles=[]),
                    dict(c,roles=[*c["roles"],c["roles"][0]]),
                    dict(c,roles=[dict(c["roles"][0],parent="director"),*c["roles"][1:]]),
                    dict(c,roles=[dict(c["roles"][0],parent="unknown"),*c["roles"][1:]]),
                    dict(c,roles=[dict(c["roles"][0],availability=101),*c["roles"][1:]]),
                    dict(c,roles=[dict(c["roles"][0],capacity=0),*c["roles"][1:]]),
                    dict(c,params=dict(response=float("nan"))),
                    dict(c,calendar=dict(ramadan_end=7,ramadan_start=8))]:
            with self.subTest(bad=repr(bad)[:100]),self.assertRaises(ValueError):
                engine.simulate(bad)
        with self.assertRaises(ValueError):
            engine.experiment(c,1001,42)

    def test_calendar_night_shift(self):
        c=engine.validate({"start":"2027-01-01T12:00"})
        cal=engine.Calendar(c)
        start,end,pause=cal.service(0,60,"night")
        self.assertEqual((start,end,pause),(480,540,0))
        start,end,pause=cal.service(1139,2,"night") # next day's 06:59, working
        self.assertEqual((start,end,pause),(1139,1141,0))


if __name__ == "__main__":
    unittest.main()
