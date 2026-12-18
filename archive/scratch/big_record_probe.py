"""Certificate-sequence values at the LARGEST records: extend the uniformity
evidence to the actual operating regime (k up to 301994). One DP per record."""
import numpy as np, math, time, sys
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
LN3 = math.log(3.0); LN2 = math.log(2.0)
V_CUT = 30.0
MU = 2.0**(-RHO*math.log2(RHO) - (1-RHO)*math.log2(1-RHO))

@njit(cache=True)
def dp_point(k, d, s):
    L = k-1-s; w0 = d-2
    W = w0+2
    c = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    nc = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    c[0]=1.0; mr[0]=1.0
    logscale = 0.0
    for p in range(1, L+1):
        mm = int(math.floor(p*d*1.0/k))+1
        pm1rho = (p-1)*RHO
        p1 = p-1
        wm = min(p, w0+1)
        for w in range(wm+1):
            nc[w]=0.0; nmr[w]=0.0; nmi[w]=0.0
        lim = min(p-1, w0)
        for w in range(lim+1):
            cw = c[w]
            if cw==0.0: continue
            V = w - pm1rho
            if V >= V_CUT:
                fr=1.0; fi=0.0
            else:
                ang = -TW*math.exp(p1*LN2 - w*LN3)
                fr=math.cos(ang); fi=math.sin(ang)
            re_w=mr[w]; im_w=mi[w]
            if w>=mm:
                nc[w]+=cw; nmr[w]+=re_w*fr-im_w*fi; nmi[w]+=re_w*fi+im_w*fr
            if w+1<=w0+1 and w+1>=mm:
                nc[w+1]+=cw; nmr[w+1]+=re_w*fr-im_w*fi; nmi[w+1]+=re_w*fi+im_w*fr
        tot=0.0
        for w in range(wm+1): tot+=nc[w]
        if tot<=0.0: break
        inv=1.0/tot; logscale+=math.log(tot)
        for w in range(wm+1):
            c[w]=nc[w]*inv; mr[w]=nmr[w]*inv; mi[w]=nmi[w]*inv
    logC = math.log(c[w0])+logscale
    zre = mr[w0]/c[w0]; zim = mi[w0]/c[w0]
    return logC, zre, zim, L, w0

# convergent-length records of log2(3) family used by certificate; large ones
recs = [(485,306),(1054,665),(2593,1636),(4117,2597),(15391,9710),(24727,15601),(301994,190537)]
s = 3
print('k        L       q15          z15re       ETre        ETim        frac(Lrho)   time')
for (k,d) in recs:
    t0=time.time()
    try:
        logC,zre,zim,L,w0 = dp_point(k,d,s)
        q15 = math.exp(logC + 1.5*math.log(L) - L*math.log(MU))
        # z15 uses magnitude of Z relative — zre/zim are already RATIO Z/C so:
        fl = (L*RHO)%1.0
        print(f'{k}  {L}  {q15:.5f}  {zre:+.5f}  {zim:+.5f}   {fl:.8f}  ({time.time()-t0:.0f}s)', flush=True)
    except Exception as e:
        print(f'{k}: err {e}', flush=True)
