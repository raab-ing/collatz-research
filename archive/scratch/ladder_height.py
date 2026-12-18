"""Ascending ladder height H+ = V_{T+} for the free V-walk.
V_t=j_t-t*rho, j steps {0,+1} w.p. {1-rho,rho}.  T+=first n>=1 with V_n>0
 i.e. j_n >= floor(n rho)+1 = minw[n].  Before T+: j_n <= floor(n rho).
H+ = j_{T+} - T+*rho  (>0, small overshoot).
Track joint (T+, j_{T+}) -> H+ distribution, plus E[H+], Var[H+], renewal fn.
"""
import numpy as np, math, sys
RHO=1.0/math.log2(3.0)

def minw(t): return int(math.floor(t*RHO))+1   # smallest j with V_t>0

nmax=int(sys.argv[1]) if len(sys.argv)>1 else 200000
# dist[j] = P(j_t=j, T+>t)  alive = j<=floor(t rho)
# j ranges 0..t
W=nmax+2
d=np.zeros(W); d[0]=1.0     # j_0=0 (V_0=0, T+ not yet)
nd=np.zeros(W)
# collect H+ : for each t, mass crossing -> overshoot h=j'-t rho
Hhist={}   # rounded h -> mass  (h in (0, ~2))
Tplus=np.zeros(nmax+1)
for t in range(1,nmax+1):
    mm=minw(t)         # crossing threshold at time t
    pm=int(math.floor((t-1)*RHO))  # alive at t-1: j<=floor((t-1)rho)
    # clear nd
    nd[:t+2]=0.0
    hi=min(pm,t-1)
    for j in range(0,hi+1):
        c=d[j]
        if c==0.0: continue
        # stay -> j ;  up -> j+1
        # landing j' alive iff j'<=floor(t rho)=mm-1 ; crossing iff j'>=mm
        # stay
        if j>=mm:   # j'=j crosses
            h=j-t*RHO; Tplus[t]+=c*(1-RHO); Hhist[round(h,9)]=Hhist.get(round(h,9),0)+c*(1-RHO)
        else:
            nd[j]+=c*(1-RHO)
        # up
        jp=j+1
        if jp>=mm:
            h=jp-t*RHO; Tplus[t]+=c*RHO; Hhist[round(h,9)]=Hhist.get(round(h,9),0)+c*RHO
        else:
            nd[jp]+=c*RHO
    d,nd=nd,d

# H+ distribution
hs=np.array(sorted(Hhist.keys())); pm=np.array([Hhist[h] for h in hs])
print('sum T+ =',Tplus.sum(),' (should ->1)')
print('sum Hhist=',pm.sum())
EH=(hs*pm).sum(); EH2=(hs*hs*pm).sum(); VH=EH2-EH*EH
print('E[H+]=%.6f  Var[H+]=%.6f  sd=%.6f'%(EH,VH,math.sqrt(VH)))
print('distinct H+ values:',len(hs),'range [%.4f,%.4f]'%(hs.min(),hs.max()))
# print top H+ atoms
idx=np.argsort(-pm)[:12]
print('top H+ atoms (h, P):')
for i in idx: print('   h=%.6f  P=%.6f'%(hs[i],pm[i]))
# renewal function U(x)=sum_n P(H_n^+ <=x) ~ x/EH + c ; estimate c via U(EH)-1 approx
# U(x) for ladder heights: U(x)=sum_{n>=0} P(S_n^{ladder}<=x); use U(x)~x/EH+c_+
# crude: c_+ ~ U(0+) - ... ; instead print mean residual / equilibrium
# Save for downstream
np.savez('ladder_height.npz',hs=hs,pm=pm,Tplus=Tplus,EH=EH,VH=VH)
