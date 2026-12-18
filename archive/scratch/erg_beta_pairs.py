"""erg_beta_pairs.py — estimate beta=-3/2 via phase-matched pairs (Q cancels).
logC(n)=R n - beta log n + Q({alpha n}); pairs with same phase give beta directly.
"""
import math
import numpy as np
from erg_mu import compute_g_word

ALPHA=math.log(3)/math.log(2)
m=400000
mu=np.load(f"mu_sturm_{m}_3.npy")
L=int(round(m*ALPHA-0.83))
g=compute_g_word(m,L)
muv=mu[1:m]
h=g[:m-1]+muv
av=np.log(h)
logC=np.cumsum(av)
def lc(n): return logC[n-2] if n>=2 else 0.0
# candidate n in [50000, m]; compute phase and pick pairs with |dphase|<tol, large separation
ns=np.arange(50000,m,1)
# to keep it fast, subsample for pairing but evaluate lc exactly
cand=ns[::7]  # every 7th
ph=(ALPHA*cand)%1.0
lcv=np.array([lc(int(n)) for n in cand])
# sort by phase, find adjacent-in-phase pairs with big index gap
order=np.argsort(ph)
betas=[]
for i in range(len(order)-1):
    i1,i2=order[i],order[i+1]
    n1,n2=int(cand[i1]),int(cand[i2])
    if n2-n1<20000: continue
    if abs(ph[i1]-ph[i2])>0.02: continue
    # beta = [R(n2-n1) - (lc2-lc1)] / log(n2/n1); use R=LOGLAM
    R=1.0436328
    b=(R*(n2-n1)-(lcv[i2]-lcv[i1]))/math.log(n2/n1)
    betas.append((n1,n2,b,abs(ph[i1]-ph[i2])))
betas.sort(key=lambda t:-abs(t[2]-1.5))
print(f"found {len(betas)} phase-matched pairs; worst/best beta estimates:")
for n1,n2,b,dp in betas[:3]+betas[-3:]:
    print(f"  n1={n1} n2={n2} dphase={dp:.4f} beta={b:.4f}")
arr=np.array([b[2] for b in betas])
print(f"beta: mean={arr.mean():.4f} median={np.median(arr):.4f} std={arr.std():.4f} min={arr.min():.4f} max={arr.max():.4f}")
# restrict to closest phase matches
close=[b[2] for b in betas if b[3]<0.005]
if close: print(f"closest-phase (dp<0.005): n={len(close)} mean={np.mean(close):.4f} median={np.median(close):.4f}")
