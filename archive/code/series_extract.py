# -*- coding: utf-8 -*-
"""series extraction of dressing coefficients a_k (1st order) b_k (3rd order) per depth,
across block types and orbit positions. parallel-friendly."""
import numpy as np, sys, itertools, pickle
from twist_scaling import micro_step_eps, event_step_eps, gap_of, orbit_events
ALPHA=np.log2(3.0);RHO=2-ALPHA
K=30;n=K+1
def extract_ph_eps(gseq,eps):
    Bc=np.zeros((n,12),dtype=complex);Bm=np.zeros((n,12),dtype=complex)
    for j in range(12):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex);Cc[j]=1.0
        for g,thstep in gseq: Cc,Mcc=event_step_eps(Cc,Mcc,thstep,g,K,eps)
        Bc[:,j]=Cc
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex);Mcc[j]=1.0+0j
        for g,thstep in gseq: Cc,Mcc=event_step_eps(Cc,Mcc,thstep,g,K,eps)
        Bm[:,j]=Mcc
    return np.array([np.angle(Bm[k,k]/Bc[k,k]) if abs(Bc[k,k])>1e-14 else np.nan for k in range(9)])
def series_coeffs(gseq):
    ladder=[0.4,0.3,0.2,0.1]
    ee=np.array(ladder)
    aa=[];bb=[]
    data=[extract_ph_eps(gseq,e) for e in ladder]
    for k in range(6):
        yy=np.array([d[k]/e for d,e in zip(data,ladder)])
        c=np.polyfit(ee**2,yy,2)
        aa.append(c[2]);bb.append(c[1])
    return np.array(aa),np.array(bb)
if __name__=='__main__':
    th0=(1/ALPHA)*0.37
    seq=orbit_events(th0,600)
    gaps=[s[0] for s in seq]
    out={}
    for L in [2,3]:
        for pat in itertools.product([1,2],repeat=L):
            nm=''.join(map(str,pat))
            rows=[]
            cnt=0
            for i in range(len(seq)-L-1):
                if gaps[i:i+L]==list(pat):
                    aa,bb=series_coeffs(seq[i:i+L])
                    rows.append((i,aa,bb))
                    cnt+=1
                    if cnt>=8: break
            if rows:
                out[nm]=rows
                print(f'type {nm}: {len(rows)} positions extracted',flush=True)
    pickle.dump(out,open('data/series-coeffs.pkl','wb'))
    print('saved data/series-coeffs.pkl',flush=True)
