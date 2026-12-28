"""Run many cached calls at once. A request the provider blocks is recorded as missing and never sent again."""
import hashlib, json, re
from concurrent.futures import ThreadPoolExecutor
import anthropic, openai, llm
def one(j,cap):
    k=hashlib.sha256(json.dumps([j["model"],j["system"],j["user"],j.get("sample",0)]).encode()).hexdigest()[:32]; b=llm.CACHE/f"blocked_{k}.json"
    if b.exists(): return {**j["meta"],"model":j["model"],"sample":j.get("sample",0),"missing":True}
    try: r=llm.call(j["model"],j["system"],j["user"],sample=j.get("sample",0),max_tokens=j.get("max_tokens",2500),cap=cap)
    except (openai.BadRequestError,anthropic.BadRequestError) as e:
        b.write_text(json.dumps(dict(model=j["model"],meta=j["meta"],error=str(e)[:300]))); return {**j["meta"],"model":j["model"],"sample":j.get("sample",0),"missing":True}
    m=re.search(r"\{.*\}",r["text"],re.S)
    try: a=json.loads(m.group(0))
    except Exception: a=None
    return {**j["meta"],"model":j["model"],"sample":j.get("sample",0),"ans":a,"text":r["text"],"cost":r["cost"],"refusal":r["refusal"],"stop":r["stop"]}
def run(jobs,cap,workers=24):
    with ThreadPoolExecutor(workers) as ex: return list(ex.map(lambda j:one(j,cap),jobs))
def report(R):
    from collections import Counter
    c=Counter()
    for r in R: c[r["model"]]+=r.get("cost",0)
    print("calls",len(R),"cost",round(sum(c.values()),3),{k:round(v,3) for k,v in c.items()},"new spend",round(llm.spent,3),"| missing",sum("missing" in r for r in R),"unparsed",sum(r.get("ans",1) is None for r in R),"refused",sum(bool(r.get("refusal")) for r in R))
