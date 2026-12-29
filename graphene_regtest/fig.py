import re,sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":["Liberation Sans","DejaVu Sans"],"font.size":10})
E={"old":[],"new":[]};P={"old":[],"new":[]};t={"old":[],"new":[]}
for f in sys.argv[1:3]:
    for l in open(f):
        m=re.match(r"(\d+) (\S+) 2x2 \d E=(\S+) P=(\S+) .* t=(\S+)",l)
        if not m: continue
        k={("120","1.0E-05"):"old",("200","1.0E-06"):"new"}.get((m[1],m[2]))
        if k: E[k].append(float(m[3]));P[k].append(float(m[4]));t[k].append(float(m[5]))
ref={"old":(-10.855877282731804,-165193.988224),"new":(-10.855962626800853,-165189.195733)}
E["old"].append(-10.855877271356784);P["old"].append(-165194.7847)   # Spack ssmp A40 tester
print({k:len(v) for k,v in E.items()}, {k:(max(v),min(v)) for k,v in t.items()})
fig,ax=plt.subplots(1,2,figsize=(7.4,3.1),gridspec_kw={"width_ratios":[1.45,1]})
st={"old":("C3","Current CP2K master"),"new":("C0","This pull request")}
for k in st:
    x=range(1,len(E[k])+1); c,n=st[k]
    e=[abs(v/ref[k][0]-1)/1e-9*100 for v in E[k]]; p=[abs(v/ref[k][1]-1)/1e-5*100 for v in P[k]]
    print(k,[round(v,2) for v in e],[round(v,2) for v in p])
    ax[0].plot(x,e,"o",color=c,ms=4,label=n+", energy",zorder=4)
    ax[0].plot(x,p,"s",mfc="white",color=c,ms=8,label=n+", stress",zorder=3)
    ax[1].plot(range(1,11),t[k],"o-",color=c,ms=5,label=n)
ax[0].axhline(100,color="black",lw=1.2); ax[0].text(0.7,103,"above this line the test fails",va="bottom")
ax[0].set(ylim=(-10,200),xlim=(0.3,11.7),xlabel="Run",ylabel="Deviation from the reference\nvalue (% of the tolerance)")
ax[0].set_xticks(range(1,12),[str(i) for i in range(1,11)]+["A40\ntester"]); ax[0].yaxis.set_major_locator(MultipleLocator(50))
ax[1].set(ylim=(0,6),xlim=(0.5,10.5),xlabel="Run",ylabel="Run time (s)")
ax[1].set_xticks(range(1,11)); ax[1].yaxis.set_major_locator(MultipleLocator(1))
for a,l in zip(ax,"ab"):
    a.grid(True,color="0.85",linewidth=0.5); a.set_axisbelow(True)
    a.set_title(f"({l})",loc="left",fontsize=10)
    a.legend(frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,fontsize=8,loc="upper right")
fig.tight_layout(); fig.savefig("graphene_regtest.png",dpi=200)
