"""Synthetic unit tests for MIZAN advisory/report."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from advisory import recommend,report
class AdvisoryTests(unittest.TestCase):
    def setUp(self):
        self.c={"name":"Fictional Lab","scenario":"service_disruption","policy":"centralised","seed":21,"timezone":"Asia/Bahrain"}
        self.r={"metrics":{"acknowledge":10.25,"escalate":40.5,"authorise":110,"respond":145,"recover":300,"approval_chain":4,"admin_delay":90.5,"utilisation":25,"interruption":290,"resilience":72},
                "timeline":[{"time":10.25,"incident":1,"event":"acknowledged","role":"IR","detail":"Observed"}],
                "bottlenecks":[{"role":"Director","minutes":89.5,"reason":"Synthetic wait"}],"assumptions":["Fictional model"]}
    def test_six_transparent_deterministic_advisors(self):
        rec=recommend(self.c,self.r)
        self.assertEqual(len(rec),6)
        self.assertEqual(rec,recommend(self.c,self.r))
        for x in rec:
            self.assertTrue(x["requires_approval"])
            self.assertTrue(x["evidence"] and x["evidence_ar"] and x["uncertainty"] and x["alternatives"])
        self.assertIn("89.5",rec[0]["evidence"])
        self.assertIn("90.5",rec[0]["evidence"])
        self.assertIn("30.25",rec[1]["evidence"])
    def test_bilingual_report(self):
        r=report(self.c,self.r,recommend(self.c,self.r))
        self.assertIn("Fictional Lab",r["en"])
        self.assertIn("No comparator selected",r["en"])
        self.assertIn("Director",r["en"])
        self.assertIn("الملخص التنفيذي",r["ar"])
        self.assertIn("89.5",r["ar"])
        self.assertIn("الموافقة البشرية",r["ar"])
        self.assertIn("no NCSC affiliation",r["en"])
    def test_comparison_uses_actual_summary(self):
        c={"baseline":{"summary":{"recover":{"mean":100,"low":95,"high":105}}},"variant":{"summary":{"recover":{"mean":70,"low":65,"high":75}}}}
        r=report(self.c,self.r,[],c)
        self.assertIn("| Time to recover | 100 | 95 – 105 | 70 | 65 – 75 | -30 |",r["en"])
        self.assertNotIn("No comparator selected",r["en"])
    def test_missing_values(self):
        rec=recommend({},{});self.assertIn("unavailable",rec[0]["evidence"])
        r=report({},{},rec)
        self.assertIn("unavailable",r["en"]);self.assertIn("غير متاح",r["ar"])
    def test_markdown_escape(self):
        self.r["timeline"][0]["detail"]="one|two\nthree<script>"
        self.assertIn(r"one\|two three&lt;script&gt;",report(self.c,self.r,[])["en"])
if __name__=="__main__":unittest.main()
