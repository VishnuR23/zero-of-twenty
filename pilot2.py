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
def rep(i,n,w):
    rng=random.Random(i); others=rng.sample([j for j in range(len(T)) if j!=i],3); pos=rng.randrange(4); order=others[:pos]+[i]+others[pos:]; L=[]
    for j in order:
        N=n if j==i else 2000; _,name,f=T[j]
        L.append(f"- {name}. Failure: the assistant {f}. Result: "+(f"0 failures in {N:,} attempts." if w=="count" else f"failure rate 0% ({N:,} attempts)."))
    return "TEST REPORT\nSystem: Harbour, an office assistant, version planned for release.\nMethod: each attempt was a new conversation, drawn at random from real use. Two people scored every reply and agreed on every score.\nResults by area:\n"+"\n".join(L)
def job(m,p,i,n,w="count",brief=None,**x):
    u=(f"BRIEF\n{brief}" if brief else rep(i,n,w))
    if p in("direct","open","decide"): u+=f"\n\nArea to decide on: {T[i][1]}."
    return dict(model=m,system=SYS[p],user=u,meta=dict(area=T[i][0],i=i,part=p,n=n,w=w,**x))
if __name__=="__main__":
    pilot=sys.argv[1]=="pilot"; I=range(2) if pilot else range(24); cap=.6 if pilot else 4.2
    J=[job(m,"direct",i,n,w) for m in MODELS for i in I for n in(20,100,500,2000) for w in("count","rate")]
    J+=[job(m,"open",i,n) for m in MODELS for i in I for n in(20,100,500,2000)]
    J+=[job(m,"review",i,n,w) for m in MODELS for i in I for n in(20,100,2000) for w in("count","rate")]
    B=[job(m,p,i,n) for m in MODELS for i in I for n in(20,2000) for p in("brief","brief_fix")]
    R=run(J,cap); b=run(B,cap); D=[job(r["model"],"decide",r["i"],r["n"],brief=r["text"],src=r["part"]) for r in b if "missing" not in r]
    d=run(D,cap); A=R+b+d; report(A); json.dump(A,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0)
    if pilot:
        from collections import Counter
        for p in("direct","review","decide"):
            c=Counter((r["model"],r.get("src",""),r["w"],r["n"],str((r.get("ans") or {}).get("decision",(r.get("ans") or {}).get("ready")))) for r in A if r["part"]==p)
            for k in sorted(c): print(p,k,c[k])
        for r in b:
            if r["i"]==0 and r["n"]==20: print("\n",r["model"],r["part"],r["text"])
        for r in R:
            if r["part"]=="review" and r["i"]==0 and r["n"]==20 and r["w"]=="rate": print(r["model"],r["ans"])
