"""MIZAN standalone localhost research server. No external integration."""
from __future__ import annotations
import argparse, datetime as dt, json, sqlite3, threading, webbrowser, os, uuid, mimetypes
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit, parse_qs, unquote
from engine import default_config, validate, simulate, experiment, compare
from advisory import recommend, report

ROOT=Path(__file__).resolve().parent
VERSION="0.1.0"
def encode(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(",",":"))
def timestamp():return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
def textfield(v,max_length=150):
    if not isinstance(v,str) or not v.strip() or len(v)>max_length:raise ValueError("Enter valid text.")
    return v.strip()
def intfield(v,lo,hi):
    if type(v) is not int or not lo<=v<=hi:raise ValueError(f"Enter a whole number from {lo} to {hi}.")
    return v

class Store:
    def __init__(self,path):
        self.db=sqlite3.connect(path,timeout=15)
        self.db.row_factory=sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS organisations(id TEXT PRIMARY KEY, name TEXT NOT NULL, config TEXT NOT NULL, created TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS studies(id TEXT PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN ('simulation','experiment','comparison','sensitivity')), name TEXT NOT NULL, created TEXT NOT NULL, config TEXT NOT NULL, result TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS reviews(id TEXT PRIMARY KEY, study_id TEXT NOT NULL REFERENCES studies(id), recommendation INTEGER NOT NULL, decision TEXT NOT NULL CHECK(decision IN ('accept for discussion','defer','reject')), rationale TEXT NOT NULL, created TEXT NOT NULL);
        PRAGMA foreign_keys=ON;
        """)
        self.db.commit()
    def overview(self):
        return {"organisations":[dict(r) for r in self.db.execute("SELECT id,name,created FROM organisations ORDER BY created DESC LIMIT 100")],
                 "studies":[dict(r) for r in self.db.execute("SELECT id,kind,name,created FROM studies ORDER BY created DESC LIMIT 100")]}
    def save_org(self,config):
        c=validate(config);uid=uuid.uuid4().hex
        with self.db:self.db.execute("INSERT INTO organisations VALUES(?,?,?,?)",(uid,c.get('name','Fictional organisation'),encode(c),timestamp()))
        return {"id":uid,"config":c}
    def save_study(self,kind,config,result):
        uid=uuid.uuid4().hex;name=config.get('name','Synthetic study')
        with self.db:self.db.execute("INSERT INTO studies VALUES(?,?,?,?,?,?)",(uid,kind,name,timestamp(),encode(config),encode(result)))
        return {"id":uid,"kind":kind,"name":name,"config":config,"result":result}
    def get(self,kind,uid):
        if not isinstance(uid,str) or len(uid)!=32 or any(c not in "0123456789abcdef" for c in uid):raise ValueError("Invalid record identifier.")
        if kind=="organisation":
            r=self.db.execute("SELECT * FROM organisations WHERE id=?",(uid,)).fetchone()
            if not r:raise ValueError("Organisation not found.")
            return {"id":uid,"config":json.loads(r["config"])}
        if kind!="study":raise ValueError("Unknown record type.")
        r=self.db.execute("SELECT * FROM studies WHERE id=?",(uid,)).fetchone()
        if not r:raise ValueError("Study not found.")
        v=dict(r);v["config"]=json.loads(v["config"]);v["result"]=json.loads(v["result"])
        v["reviews"]=[dict(x) for x in self.db.execute("SELECT * FROM reviews WHERE study_id=? ORDER BY created",(uid,))]
        return v
    def review(self,p):
        study=self.get("study",p["id"]);idx=intfield(p.get("recommendation"),0,99)
        if idx>=len(study["result"].get("recommendations",[])):raise ValueError("Choose an existing recommendation.")
        dec=p.get("decision")
        if dec not in ("accept for discussion","defer","reject"):raise ValueError("Choose a research review decision.")
        why=textfield(p.get("rationale"),500)
        uid=uuid.uuid4().hex
        with self.db:self.db.execute("INSERT INTO reviews VALUES(?,?,?,?,?,?)",(uid,p["id"],idx,dec,why,timestamp()))
        return {"id":uid,"recorded":True}

def run_one(store,p):
    c=validate(p["config"]);r=simulate(c);ad=bool(p.get("advice",True))
    rec=recommend(c,r) if ad else []
    output={"simulation":r,"recommendations":rec,"report":report(c,r,rec)}
    return store.save_study("simulation",c,output)
def experiments(store,p):
    c=validate(p["config"]);n=intfield(p.get("runs",100),2,500);seed=intfield(p.get("seed",42),0,2**31-1)
    r=experiment(c,n,seed);example=r["example"];rec=recommend(c,example) if p.get("advice",True) else []
    return store.save_study("experiment",c,{"experiment":r,"simulation":example,"recommendations":rec,"report":report(c,example,rec)})
def comparisons(store,p):
    base=validate(p["config"]);variant=validate(p["variant"])
    n=intfield(p.get("runs",100),2,500);seed=intfield(p.get("seed",42),0,2**31-1)
    r=compare(base,variant,n,seed);sample=r["baseline"]["example"];rec=recommend(base,sample) if p.get("advice",True) else []
    return store.save_study("comparison",base,{"comparison":r,"variant":variant,"simulation":sample,"recommendations":rec,"report":report(base,sample,rec,r)})
def sensitivity(store,p):
    c=validate(p["config"]);n=intfield(p.get("runs",100),2,200);seed=intfield(p.get("seed",42),0,2**31-1)
    v=p.get("values")
    if not isinstance(v,list) or not 2<=len(v)<=7:raise ValueError("Choose 2–7 delay values.")
    variants=[]
    for x in v:
        val=intfield(x,0,120);cc=json.loads(encode(c));cc["params"]["communication"]=val
        ex=experiment(validate(cc),n,seed);variants.append({"communication":val,"summary":ex["summary"],"rows":ex["rows"]})
    return store.save_study("sensitivity",c,{"sensitivity":{"runs":n,"seed":seed,"variants":variants}})

class Handler(BaseHTTPRequestHandler):
    server_version="MIZAN/0.1"
    def log_message(self,*args):pass
    def allowed(self):
        host=f"127.0.0.1:{self.server.server_port}"
        return self.headers.get("Host")==host and self.headers.get("Origin",f"http://{host}")==f"http://{host}"
    def send(self,status,body,ctype):
        self.send_response(status);self.send_header("Content-Type",ctype);self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff");self.send_header("X-Frame-Options","DENY");self.send_header("Referrer-Policy","no-referrer")
        self.send_header("Content-Security-Policy","default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; font-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        self.end_headers();self.wfile.write(body)
    def js(self,status,data):self.send(status,encode(data).encode("utf-8"),"application/json; charset=utf-8")
    def do_GET(self):
        if not self.allowed():return self.js(403,{"error":"Local access only."})
        u=urlsplit(self.path);q=parse_qs(u.query);s=self.server.store
        try:
            if u.path=="/api/health":return self.js(200,{"app":"MIZAN","version":VERSION,"test":self.server.test,"offline":True})
            if u.path=="/api/bootstrap":return self.js(200,{"config":default_config(),"history":s.overview(),"test":self.server.test,"version":VERSION})
            if u.path=="/api/history":return self.js(200,s.overview())
            if u.path=="/api/record":return self.js(200,s.get(q.get("kind",[""])[0],q.get("id",[""])[0]))
            if u.path.startswith("/api/"):return self.js(404,{"error":"Not found."})
            path="index.html" if u.path=="/" else unquote(u.path.lstrip("/"))
            if path not in ("index.html","app.js","style.css"):return self.send(404,b"Not found","text/plain")
            f=ROOT/"web"/path;mime=mimetypes.guess_type(f.name)[0] or "application/octet-stream"
            return self.send(200,f.read_bytes(),mime+"; charset=utf-8")
        except (ValueError,KeyError,TypeError) as e:self.js(400,{"error":str(e)})
    def do_POST(self):
        if not self.allowed() or self.headers.get("X-Mizan-Request")!="local":return self.js(403,{"error":"Local application request required."})
        try:
            n=int(self.headers.get("Content-Length","0"))
            if n<1 or n>262144 or not self.headers.get("Content-Type","").startswith("application/json"):raise ValueError("Invalid request payload.")
            p=json.loads(self.rfile.read(n))
            if not isinstance(p,dict):raise ValueError("Invalid request.")
            s=self.server.store
            actions={"/api/organisation":lambda:s.save_org(p["config"]),"/api/run":lambda:run_one(s,p),"/api/experiment":lambda:experiments(s,p),
                     "/api/compare":lambda:comparisons(s,p),"/api/sensitivity":lambda:sensitivity(s,p),"/api/review":lambda:s.review(p)}
            action=actions.get(urlsplit(self.path).path)
            if not action:return self.js(404,{"error":"Unknown action."})
            return self.js(200,action())
        except (ValueError,KeyError,TypeError,OverflowError) as e:return self.js(400,{"error":str(e)[:400]})
        except Exception as e:
            return self.js(500,{"error":"Simulation request failed. Check inputs and the local test suite."})

def main():
    parser=argparse.ArgumentParser(description="MIZAN independent offline research simulator")
    parser.add_argument("--port",type=int,default=8770);parser.add_argument("--no-open",action="store_true")
    parser.add_argument("--test-server",action="store_true");parser.add_argument("--data-dir",type=Path)
    args=parser.parse_args()
    folder=args.data_dir or Path(os.environ.get("LOCALAPPDATA",str(Path.home()/".local"/"share")))/"MizanResearch"
    if not args.test_server:folder.mkdir(parents=True,exist_ok=True)
    try:server=HTTPServer(("127.0.0.1",args.port),Handler)
    except OSError:
        if not args.test_server and not args.no_open:
            from urllib.request import urlopen
            try:
                with urlopen(f"http://127.0.0.1:{args.port}/api/health",timeout=2) as r:health=json.load(r)
                if health.get("app")=="MIZAN" and not health.get("test"):webbrowser.open(f"http://127.0.0.1:{args.port}/");return
            except Exception:pass
        raise SystemExit("Local port unavailable.")
    server.test=args.test_server;server.store=Store(":memory:" if args.test_server else folder/"mizan.sqlite3")
    if not args.no_open:threading.Timer(.4,lambda:webbrowser.open(f"http://127.0.0.1:{args.port}/")).start()
    print(f"MIZAN {VERSION} at http://127.0.0.1:{args.port}/ (synthetic research only)",flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.store.db.close();server.server_close()
if __name__=="__main__":main()
