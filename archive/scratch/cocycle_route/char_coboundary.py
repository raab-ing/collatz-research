"""Verify Phi = E[e^{-iθY}] = phase * E[e^{-i(π/18) T}] numerically (float DP).

Y = (3T + c')/4, c' = 3 - 3*2^{-H_L}, H_L = alpha*w0 - L.
=> e^{-iθY} = e^{-iθ c'/4} * e^{-i (3θ/4) T},  3θ/4 = π/18.
So Phi_{k,s} = e^{-iθc'/4} * E[e^{-iπT/18}].

DPs (normalized float, same positivity mask):
  UP-twist:   on up-step (p-1,w)->(p,w+1): factor exp(-i θ 2^{p-1}/3^w)
  T-twist:    at every position q=p-1 with weight w (source): factor exp(-i (π/18) 2^{p-1}/3^w)
             applied to BOTH stay and up transitions (position-local).
"""
import math, cmath

def dps(L,w0):
    # minw
    mw=[0]*(L+1);w=0
    for p in range(1,L+1):
        while (3**w)<(1<<p): w+=1
        mw[p]=w
    # UP-twist DP: carry count c[w], twisted mass m[w]
    c=[0.0]*(w0+2); m=[0j]*(w0+2); c[0]=1.0;m[0]=1+0j
    th=2*math.pi/27
    for p in range(1,L+1):
        mm=mw[p];nc=[0.0]*(w0+2);nm=[0j]*(w0+2)
        for w in range(w0+1):
            if c[w]==0: continue
            # stay -> w (if w>=mm)
            if w>=mm:
                nc[w]+=c[w]; nm[w]+=m[w]
            # up -> w+1 (if w+1>=mm)
            if w+1<=w0+1 and w+1>=mm:
                ang=-th*(2.0**(p-1))/(3.0**w)
                f=cmath.exp(1j*ang)
                nc[w+1]+=c[w]; nm[w+1]+=m[w]*f
        tot=sum(nc)
        c=[x/tot for x in nc]; m=[x/tot for x in nm]
    Phi=(m[w0]/c[w0]) if c[w0] else 0j
    # T-twist DP: factor at position q=p-1 uses SOURCE weight w: exp(-i(π/18) 2^{p-1}/3^w)
    c=[0.0]*(w0+2); m=[0j]*(w0+2); c[0]=1.0;m[0]=1+0j
    for p in range(1,L+1):
        mm=mw[p];nc=[0.0]*(w0+2);nm=[0j]*(w0+2)
        for w in range(w0+1):
            if c[w]==0: continue
            # position-local factor for source state (p-1,w): exp(-i(π/18)*2^{p-1}/3^w)
            ang=-(math.pi/18)*(2.0**(p-1))/(3.0**w)
            f=cmath.exp(1j*ang)
            # stay
            if w>=mm:
                nc[w]+=c[w]; nm[w]+=m[w]*f
            # up
            if w+1<=w0+1 and w+1>=mm:
                nc[w+1]+=c[w]; nm[w+1]+=m[w]*f
        tot=sum(nc)
        c=[x/tot for x in nc]; m=[x/tot for x in nm]
    ET=(m[w0]/c[w0]) if c[w0] else 0j
    return Phi,ET

if __name__=='__main__':
    alpha=math.log2(3)
    for (L,w0) in [(4,3),(23,15),(42,27),(61,39),(10,7)]:
        Phi,ET=dps(L,w0)
        HL=alpha*w0-L
        cp=3-3*(2.0**(-HL))
        th=2*math.pi/27
        pred=cmath.exp(-1j*th*cp/4)*ET
        print(f'L={L} w0={w0}: Phi={Phi:.6f}  E[e^-ipT/18]={ET:.6f}  pred={pred:.6f}  |diff|={abs(Phi-pred):.2e}')
