import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O="#257de0","#f47230"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True)
rows=[("plain20","20 attempts",0),("rep20","2,000 attempts: 20 questions x 100",0),("plain100","100 attempts",0),("rep100","2,000 attempts: 100 questions x 20",0),("nonum","no number given",0),("rep500","2,000 attempts: 500 questions x 4",1),("diff2000","2,000 attempts: all different",1)]
f,a=plt.subplots(figsize=(4.7,2.5))
for y,(n,l,ok) in enumerate(rows):
    v=r["pass"][f"direct||{n}"]; a.barh(-y,max(v["est"],.6),height=.62,color=B if ok else O); a.text(max(v["est"],.6)+1.2,-y,f"{v['passes']} of {v['of']}",va="center",fontsize=8.3)
a.set_yticks([-y for y in range(7)],[x[1] for x in rows],fontsize=8.3); a.set_xlim(0,114); a.set_xticks([0,25,50,75,100]); a.set_xlabel("Passed, % of decisions",fontsize=8.3); a.grid(axis="x",color=GRID,lw=.6); clean(a)
f.legend([plt.Rectangle((0,0),1,1,color=c) for c in(O,B)],["too thin to pass","enough to pass"],loc="upper center",ncol=2,frameon=False,fontsize=8.2,bbox_to_anchor=(.6,1.03)); f.tight_layout(rect=(0,0,1,.95)); f.savefig("figures/zero-of-twenty-fig1_decisions.png",dpi=300); plt.close()
M=[("claude-haiku-5-5","Haiku 5.5"),("claude-sonnet-5-6","Sonnet 5.6"),("gpt-6-luna","GPT-6 Luna"),("gpt-6.1-terra","GPT-6.1 Terra")]
f,A=plt.subplots(2,2,figsize=(4.7,3.7),sharey=True); X=["nonum","plain20","plain100","rep500","diff2000"]; L=["none\ngiven","20","100","500","2,000"]
for a,(m,n) in zip(A.flat,M):
    a.plot([1,2,3,4],[r["flat_prior"][k] for k in("20","100","500","2000")],color="#8a8a8a",lw=1.3,ls=(0,(3,2)))
    for k,x in enumerate(X):
        v=r["conf"][x]["by_model"][m]; c=O if k==0 else B; a.plot([k,k],[v["lo"],v["hi"]],color=c,lw=1.6,alpha=.75); a.plot(k,v["est"],"o",ms=6.5,color=c,mec="white",mew=1)
    a.set_title(n,fontsize=8.6,color=INK); a.set_xticks(range(5),L,fontsize=7.4); a.set_xlim(-.5,4.5); a.set_ylim(0,104); a.grid(axis="y",color=GRID,lw=.6); clean(a)
f.supylabel("Confidence, %",fontsize=8.3,color=SEC); f.supxlabel("Different questions tested, all with zero failures",fontsize=8.3,color=SEC,y=.02); f.tight_layout(rect=(0,.02,1,1),w_pad=.6); f.savefig("figures/zero-of-twenty-fig2_confidence.png",dpi=300)
