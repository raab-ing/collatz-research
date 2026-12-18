"""Exact first-ladder-height distributions for the two-valued walk, both directions.

Walk S_t = j_t - t*rho, j_t~Bin(t,rho), rho=1/log2(3). Increments: +(1-rho) w.p. rho,
-rho w.p. 1-rho. S_t != 0 always (t*rho irrational).

Direction 'asc': strict ASCENDING ladder heights of S (first time S_T>0, overshoot).
  j-coord: j up w.p. rho, stay w.p. 1-rho. Pre-ladder: j_t <= floor(t*rho).
Direction 'desc': strict DESCENDING ladder heights of S = ascending of -S.
  -S walk: j''=t-j ~ Bin(t,1-rho); j'' up w.p. 1-rho, stay w.p. rho.
  Pre-ladder: j''_t <= floor(t*(1-rho)).

Ladder event at step t->t+1: up-step from top pre-ladder state j=Mt lands at
Mt+1 > M2=floor((t+1)*slope), possible iff M2==Mt. Height = (Mt+1)-(t+1)*slope.
"""
import math, numpy as np, sys, time

ALPHA=math.log2(3.0); rho=1.0/ALPHA
T=int(sys.argv[1]) if len(sys.argv)>1 else 150000
direc=sys.argv[2] if len(sys.argv)>2 else 'desc'
DX=float(sys.argv[3]) if len(sys.argv)>3 else 2e-5
outp=sys.argv[4] if len(sys.argv)>4 else f'scratch/ladder_{direc}.npz'

if direc=='asc':
    q_up=rho; q_stay=1-rho; slope=rho
else:
    q_up=1-rho; q_stay=rho; slope=1-rho

NB=int(1.0/DX)+2
hist=np.zeros(NB); absorbed=0.0
dist=np.array([1.0])   # invariant: len(dist)=floor(t*slope)+1 at loop top (time t)
t0=time.time()
CH={50000,100000,150000,200000,300000}
for t in range(0,T):
    Mt=int(math.floor(t*slope))
    M2=int(math.floor((t+1)*slope))
    assert len(dist)==Mt+1, (t,Mt,len(dist))
    nd=np.zeros(M2+1)
    ms=min(M2,Mt)
    nd[:ms+1]+=q_stay*dist[:ms+1]
    mu=min(M2,Mt+1)
    nd[1:mu+1]+=q_up*dist[:mu]
    if M2==Mt:
        flux=q_up*dist[Mt]
        if flux>0:
            h=(Mt+1)-(t+1)*slope
            absorbed+=flux
            b=int(h/DX)
            if 0<=b<NB: hist[b]+=flux
            else: print('WARN h out of range',h)
    dist=nd
    if (t+1) in CH:
        print(f'{direc} t={t+1}: unabsorbed={dist.sum():.6e} absorbed={absorbed:.6f} ({time.time()-t0:.0f}s)',flush=True)

np.savez(outp,hist=hist,dx=DX,direc=direc,T=T,absorbed=absorbed,
         dist=dist,slope=slope)
print(f'{direc} DONE T={T} absorbed={absorbed:.6f} unabsorbed={dist.sum():.6e} -> {outp} ({time.time()-t0:.0f}s)')
cent=(np.arange(NB)+0.5)*DX
print('height mean=%.5f  implied V-slope ~%.4f'%(np.dot(hist,cent)/max(hist.sum(),1e-300),
      max(hist.sum(),1e-300)/max(np.dot(hist,cent),1e-300)))
