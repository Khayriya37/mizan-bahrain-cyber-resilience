"""Regenerate included synthetic example datasets from actual model execution."""
from pathlib import Path
import json,csv,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from engine import default_config,simulate,compare
from advisory import recommend,report
def main():
    c=default_config();v=dict(c,policy="delegated");r=simulate(c);x=compare(c,v,100,42)
    (HERE/"baseline.json").write_text(json.dumps(c,indent=2,ensure_ascii=False),encoding="utf-8")
    (HERE/"variant.json").write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding="utf-8")
    (HERE/"comparison_summary.json").write_text(json.dumps({"baseline":x["baseline"]["summary"],"variant":x["variant"]["summary"],"deltas":x["deltas"],"seed":42,"runs":100},indent=2),encoding="utf-8")
    keys=list(x["baseline"]["rows"][0].keys())
    with (HERE/"paired_trials.csv").open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=["group"]+keys);w.writeheader()
        for group in ("baseline","variant"):
            for row in x[group]["rows"]:w.writerow({"group":group,**row})
    rep=report(c,r,recommend(c,r),x)
    (HERE/"executive_report_EN.md").write_text(rep["en"],encoding="utf-8")
    (HERE/"executive_report_AR.md").write_text(rep["ar"],encoding="utf-8")
    print("Generated 100 paired synthetic trials, config, model summaries and bilingual reports.")
if __name__=="__main__":main()
