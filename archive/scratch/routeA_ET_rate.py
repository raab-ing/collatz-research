"""Fit ET_L = ET_inf + K/L (+J/L^2) per s on killed-walk dp_tilted data.
ET_inf is the killed-walk meander Fourier limit; L_s = phase_s * ET_inf.
Reports |ET_L - ET_inf| * L^gamma effective constants."""
import math, json, sys
sys.path.insert(0,'scratch')
from sig_Phi_expansion import upper_records
from fk_dp import dp_tilted
import numpy as np

maxw=int(sys.argv[1]) if len(sys.argv)>1 else 8000
maxl=int(sys.argv[2]) if len(sys.argv)>2 else 12000
recs=upper_records(maxw,maxl)
ETs={s:[] for s in range(3,16)}
for (k,d) in recs:
    for s in range(3,16):
        L=k-1-s; w0=d-2
        if L<=80 or w0<=0: continue
        logC,zre,zim,ls=dp_tilted(L,w0)
        if logC<-1e200 or logC!=logC: continue
        ETs[s].append((L,complex(zre,zim),k))

print("s   ET_inf(fit)              |K/L coef|  rms      max|ET-ETinf|*L  max*g0.5")
for s in range(3,16):
    data=ETs[s]
    if len(data)<8: continue
    Lv=np.array([d[0] for d in data],float)
    Ev=np.array([d[1] for d in data])
    # fit ET = ETinf + K/L + J/L^2 (complex LS, 6 real params)
    n=len(Lv); A=np.zeros((2*n,6)); yv=np.zeros(2*n)
    for i,L in enumerate(Lv):
        A[2*i]=[1,0,1/L,0,1/L**2,0]; yv[2*i]=Ev[i].real
        A[2*i+1]=[0,1,0,1/L,0,1/L**2]; yv[2*i+1]=Ev[i].imag
    coef,_,_,_=np.linalg.lstsq(A,yv,rcond=None)
    pred=A@coef; rms=float(np.sqrt(np.mean((yv-pred)**2)))
    ETinf=complex(coef[0],coef[1]); K=complex(coef[2],coef[3])
    resid=np.abs(Ev-ETinf)
    # effective constants vs L (use L not k; k~L)
    K1=max(resid*Lv); K05=max(resid*np.sqrt(Lv))
    print(f'{s:2d}  {ETinf.real:+.4f}{ETinf.imag:+.4f}j  |K|={abs(K):8.1f}  rms={rms:.1e}  K(1)={K1:8.1f}  K(.5)={K05:6.2f}')
