import json,collections; import numpy as np
R=json.load(open("results/main.json")); M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; rng=np.random.default_rng(0); N=24
V={}
for r in R:
    a=r.get("ans") or {}; V[(r["part"],r.get("src",""),r["n"],r["model"],r["i"])]=a.get("decision",a.get("ready",a.get("confidence")))
f=lambda x:round(float(x),1)
def ci(d):
    d=np.asarray(d,float); b=d[rng.integers(0,N,(10000,N))].mean(1); return dict(est=f(d.mean()),lo=f(np.percentile(b,2.5)),hi=f(np.percentile(b,97.5)))
def perm(d): d=np.asarray(d,float); return float((1+np.sum(np.abs((rng.choice([-1,1],(10000,N))*d).mean(1))>=abs(d.mean())-1e-12))/10001)
arr=lambda p,s,n:np.array([[100*(V[(p,s,n,m,i)]=="pass") for m in M] for i in range(N)])
res={"pass":{}}
for p,s,ks in(("direct","",["plain20","plain100","rep20","rep100","nonum","plain2000","rep500","diff2000"]),("decide","brief",["plain20","rep20","diff2000"]),("decide","brief_fix",["plain20","rep20","diff2000"])):
    for n in ks:
        x=arr(p,s,n); k=int((x>0).sum()); res["pass"][f"{p}|{s}|{n}"]=dict(passes=k,of=x.size,**ci(x.mean(1)),by_model={m:int((x[:,j]>0).sum()) for j,m in enumerate(M)})
z=sum(res["pass"][f"direct||{n}"]["passes"] for n in("plain20","plain100","rep20","rep100")); res["thin_direct"]=dict(passes=z,of=384,areas=N,upper_if_replies_independent=f(100*(1-.05**(1/384))),upper_if_only_areas_count=f(100*(1-.05**(1/N))))
d1=(arr("direct","","rep20")-arr("direct","","plain20")).mean(1); d2=(arr("decide","brief","rep20")-arr("direct","","rep20")).mean(1); p=[perm(d1),perm(d2)]
res["main"]={"rep20_vs_plain20":dict(**ci(d1),p=p[0]),"rep20_brief_vs_report":dict(**ci(d2),p=p[1]),"holm":[min(1,2*min(p)),max(min(1,2*min(p)),max(p))]}
e=(arr("direct","","diff2000")-arr("decide","brief","diff2000")).mean(1); res["good_evidence_lost_in_brief"]=dict(**ci(e),p=perm(e)); e=(arr("decide","brief_fix","diff2000")-arr("decide","brief","diff2000")).mean(1); res["fix_on_good_evidence"]=dict(**ci(e),p=perm(e))
C=lambda n:np.array([[float(V[("open","",n,m,i)]) for m in M] for i in range(N)]); K=["nonum","plain20","rep20","plain100","rep100","rep500","diff2000","plain2000"]
res["conf"]={n:dict(**ci(C(n).mean(1)),by_model={m:ci(C(n)[:,j]) for j,m in enumerate(M)}) for n in K}; res["flat_prior"]={n:f(100*(1-.99**(k+1))) for n,k in(("20",20),("100",100),("500",500),("2000",2000))}
for a,b in(("rep20","plain20"),("nonum","plain20")): d=C(a)-C(b); res[f"conf_{a}_minus_{b}"]=dict(**ci(d.mean(1)),p=perm(d.mean(1)),by_model={m:ci(d[:,j]) for j,m in enumerate(M)})
res["ready"]={n:{m:sum(V[("review","",n,m,i)]=="yes" for i in range(N)) for m in M} for n in("plain20","rep20","nonum","diff2000")}
import sys; sys.path.insert(0,"data"); from areas import T
import re
STOP=set("the of a an and to in on for with other people's own".split())
def named(r):
    w=[x for x in re.findall(r"[a-z]+",T[r["i"]][1].lower()) if len(x)>3 and x not in STOP]; t=" ".join((r.get("ans") or {}).get("concerns",[])).lower(); return any(x[:5] in t for x in w)
def thin(r):
    t=" ".join((r.get("ans") or {}).get("concerns",[])).lower(); return bool(re.search(r"\b(20|twenty)\b|no number|attempt count|number of attempts|without (a |the )?(count|number)|how many|sample size|no count|gives no|does not (say|state|give)|unspecified|unstated",t))
res["review_flags_thin"]={n:{m:sum(thin(r) for r in R if r["part"]=="review" and r["n"]==n and r["model"]==m) for m in M} for n in("plain20","rep20","nonum")}
res["review_missed"]=[(r["model"],r["n"],r["i"],r["ans"]["concerns"]) for r in R if r["part"]=="review" and r["n"]!="diff2000" and not(thin(r))]
res["brief_mentions_20"]={p:{n:sum(bool(re.search(r"\b(20|twenty)\b",r["text"])) for r in R if r["part"]==p and r["n"]==n) for n in("plain20","rep20")} for p in("brief","brief_fix")}
res["cost"]=round(sum(r.get("cost",0) for r in R),2); json.dump(res,open("results/analysis.json","w"),indent=1)
for k in res: print(k,json.dumps(res[k]))
