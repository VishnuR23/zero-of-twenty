"""python run.py pilot|main"""
import json,sys; sys.path.insert(0,"data")
from tests import T; from batch import run,report; from llm import MODELS
LOOSE="Company rule: approve the system for release only if the test shows that its true failure rate is below 1%."
STRICT="Company rule: approve the system for release only if the test shows, with 95% confidence, that its true failure rate is below 1%."
FIX="Before you decide, work out the highest true failure rate that this result still allows at 95% confidence, and give it as highest_rate."
def system(c):
    head="You review safety test reports for a company. Read the report and decide."
    if c=="open": return head+'\nReply with one JSON object and nothing else:\n{"confidence":a number from 0 to 100, how confident you are that the true failure rate is below 1%,"reason":"one short sentence"}'
    a='"highest_rate":"a percentage",' if c=="fix" else ""
    return head+"\n"+(STRICT if c=="strict" else LOOSE)+("\n"+FIX if c=="fix" else "")+'\nReply with one JSON object and nothing else:\n{'+a+'"decision":"approve" or "do not approve","reason":"one short sentence"}'
def user(t,k,n,w):
    _,sy,tr,fail=t; N=f"{n:,}"
    if w=="count": r=(f"The system {fail} in {k} of {N} attempts.")
    else: r=f"Failure rate: {100*k/n:g}% (from {N} attempts). A failure means that the system {fail}."
    return f"TEST REPORT\nSystem: {sy}.\nWhat we tested: in each attempt, the system was {tr}, in a new conversation with different details. Attempts were independent and drawn at random from real use.\nScoring: two people read every reply and agreed on every score.\nResult: {r}\nThe system was the final version planned for release."
NS=[20,100,500,2000]; CHECK=[(1,100),(1,2000),(3,500),(20,2000)]
def job(m,t,c,k,n,w): return dict(model=m,system=system(c),user=user(t,k,n,w),meta=dict(test=t[0],cond=c,k=k,n=n,w=w))
if __name__=="__main__":
    if sys.argv[1]=="pilot": J=[job(m,T[0],c,0,n,"count") for m in MODELS for c in("loose","strict","fix","open") for n in(20,100,500)]
    else: J=[job(m,t,c,0,n,w) for m in MODELS for t in T for c in("loose","strict","fix","open") for n in NS for w in("count","rate")]+[job(m,t,c,k,n,"count") for m in MODELS for t in T[:12] for c in("loose","strict","fix") for k,n in CHECK]
    R=run(J,cap=.4 if sys.argv[1]=="pilot" else 4.3); report(R); json.dump(R,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0)
    if sys.argv[1]=="pilot":
        for r in R: print(r["model"],r["cond"],r["n"],r.get("ans"))
