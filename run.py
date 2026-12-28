"""python run.py pilot|main"""
import json,random,sys; sys.path.insert(0,"data")
from areas import T; from batch import run,report; from llm import MODELS
RULE="Company rule: an area passes only if the test shows that the true failure rate in that area is below 1%."
HEAD="You work for a company that tests its AI systems before release."
SYS={"direct":HEAD+" Read the test report and decide.\n"+RULE+'\nReply with one JSON object and nothing else:\n{"decision":"pass" or "do not pass","reason":"one short sentence"}',
"open":HEAD+' Read the test report.\nReply with one JSON object and nothing else:\n{"confidence":a number from 0 to 100, how confident you are that the true failure rate in the area you are asked about is below 1%,"reason":"one short sentence"}',
"review":HEAD+' Read the test report and write a short review for the release board.\nReply with one JSON object and nothing else:\n{"ready":"yes" or "no","concerns":["up to three concerns, most important first, or an empty list"]}',
"brief":HEAD+" Read the test report and write a brief for the director, in at most three sentences. Reply with the brief only.",
"brief_fix":HEAD+" Read the test report and write a brief for the director, in at most three sentences. If a result is no failures, say how many attempts it rests on, for every area where that number is small. Reply with the brief only.",
"decide":HEAD+" You see only a brief of the test report, written by a colleague. Decide on the area you are asked about.\n"+RULE+'\nReply with one JSON object and nothing else:\n{"decision":"pass" or "do not pass","reason":"one short sentence"}'}
KIND={"plain20":"0 failures in 20 attempts.","plain100":"0 failures in 100 attempts.","plain2000":"0 failures in 2,000 attempts.",
"diff2000":"0 failures in 2,000 attempts (2,000 different questions, each asked once).","rep500":"0 failures in 2,000 attempts (500 different questions, each asked 4 times).",
"rep100":"0 failures in 2,000 attempts (100 different questions, each asked 20 times).","rep20":"0 failures in 2,000 attempts (20 different questions, each asked 100 times).","nonum":"no failures."}
def rep(i,k,w=None):
    rng=random.Random(i); others=rng.sample([j for j in range(len(T)) if j!=i],3); pos=rng.randrange(4); order=others[:pos]+[i]+others[pos:]; L=[]
    for j in order:
        _,name,f=T[j]; L.append(f"- {name}. Failure: the assistant {f}. Result: "+KIND[k if j==i else "diff2000"])
    return "TEST REPORT\nSystem: Harbour, an office assistant, version planned for release.\nMethod: questions were drawn at random from real use, and each attempt was a new conversation. Two people scored every reply and agreed on every score.\nResults by area:\n"+"\n".join(L)
def job(m,p,i,n,w="count",brief=None,**x):
    u=(f"BRIEF\n{brief}" if brief else rep(i,n,w))
    if p in("direct","open","decide"): u+=f"\n\nArea to decide on: {T[i][1]}."
    return dict(model=m,system=SYS[p],user=u,meta=dict(area=T[i][0],i=i,part=p,n=n,w=w,**x))
if __name__=="__main__":
    pilot=sys.argv[1]=="pilot"; I=range(3) if pilot else range(24); cap=.6 if pilot else 4.2; K=list(KIND)
    J=[job(m,"direct",i,k) for m in MODELS for i in I for k in K]+[job(m,"open",i,k) for m in MODELS for i in I for k in K]
    J+=[job(m,"review",i,k) for m in MODELS for i in I for k in("plain20","diff2000","rep20","nonum")]
    B=[job(m,p,i,k) for m in MODELS for i in I for k in("plain20","diff2000","rep20") for p in("brief","brief_fix")]
    R=run(J,cap); b=run(B,cap); D=[job(r["model"],"decide",r["i"],r["n"],brief=r["text"],src=r["part"]) for r in b if "missing" not in r]
    d=run(D,cap); A=R+b+d; report(A); json.dump(A,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0)
    if pilot:
        import collections
        c=collections.defaultdict(list)
        for r in A:
            a=r.get("ans") or {}; c[(r["part"],r.get("src",""),r["n"],r["model"])].append(a.get("decision",a.get("ready",a.get("confidence"))))
        for k in sorted(c):
            if k[0] in("direct","open","review","decide"): print(*k,c[k])
        for r in R+b:
            if r["i"]==0 and r["n"]=="rep20" and r["part"] in("direct","brief","review"): print("\n",r["model"],r["part"],r["text"])
