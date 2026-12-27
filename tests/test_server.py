import unittest,tempfile
from pathlib import Path
from server import Store, run_one, experiments, comparisons, sensitivity
from engine import default_config

class LocalIntegration(unittest.TestCase):
    def test_all_study_types(self):
        s=Store(":memory:");c=default_config()
        self.assertEqual(s.overview(),{"organisations":[],"studies":[]})
        org=s.save_org(c);self.assertEqual(s.get("organisation",org["id"])["config"]["name"],c["name"])
        r=run_one(s,{"config":c});self.assertEqual(len(r["result"]["recommendations"]),6)
        self.assertTrue(all(x["requires_approval"] for x in r["result"]["recommendations"]))
        q=run_one(s,{"config":c,"advice":False});self.assertEqual(q["result"]["recommendations"],[])
        s.review({"id":r["id"],"recommendation":0,"decision":"defer","rationale":"Fictional research review"})
        self.assertEqual(len(s.get("study",r["id"])["reviews"]),1)
        exp=experiments(s,{"config":c,"runs":5,"seed":42});self.assertEqual(len(exp["result"]["experiment"]["rows"]),5)
        v=dict(c,policy="delegated");co=comparisons(s,{"config":c,"variant":v,"runs":5,"seed":42})
        self.assertEqual(len(co["result"]["comparison"]["baseline"]["rows"]),5)
        se=sensitivity(s,{"config":c,"runs":4,"seed":42,"values":[0,10,30]});self.assertEqual(len(se["result"]["sensitivity"]["variants"]),3)
        s.db.close()
    def test_local_persistence(self):
        with tempfile.TemporaryDirectory() as p:
            f=Path(p)/"research.sqlite3";s=Store(f);r=run_one(s,{"config":default_config(),"advice":False});s.db.close()
            s=Store(f);self.assertEqual(s.get("study",r["id"])["id"],r["id"]);self.assertEqual(s.db.execute("PRAGMA quick_check").fetchone()[0],"ok");s.db.close()
    def test_invalid_review(self):
        s=Store(":memory:");r=run_one(s,{"config":default_config(),"advice":False})
        with self.assertRaises(ValueError):s.review({"id":r["id"],"recommendation":0,"decision":"accept for discussion","rationale":"Test"})
        s.db.close()

if __name__=="__main__":unittest.main()
