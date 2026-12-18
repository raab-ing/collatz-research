import numpy as np, math
from math import lgamma, log, sqrt, pi, floor

rho=1.0/math.log2(3.0)
sig2=rho*(1-rho); sig=math.sqrt(sig2)
phi0=1/math.sqrt(2*pi)
C=1.0/(sig*math.sqrt(2*pi))

# constants: FILE vs biased-data
mu_f,del_f,K_f = 0.28842998,0.16828278,0.34873429
mu_b,del_b,K_b = 0.2894359255105862,0.16852457544289412,0.349235

# precompute b_k, w_k=b_k k^-3/2 for k=1..KMAX, prefix sums
KMAX=3000000
kk=np.arange(1,KMAX+1,dtype=np.float64)
bk=0.5-(kk*rho)%1.0
wk=bk*kk**-1.5
Wtot=wk.sum()
pref=np.concatenate(([0.0],np.cumsum(wk)))   # pref[k]=sum_{j<=k} w_j
def tail_after(m): return Wtot-pref[m]       # sum_{k>m} b_k k^-3/2

def Gzeta(t,ze):
    # t array, ze scalar
    out=np.ones_like(t)
    mask=t<1.0
    tt=t[mask]
    out[mask]=1.0-(1.0-tt)**-1.5*np.exp(-ze*ze*tt/(2*(1.0-tt)))
    return out

def Am(ze,m,karr,bkarr):
    # sum_{k=1}^m b_k k^-3/2 G(k/m) + tail_{k>m}
    km=karr[:m]
    w=bkarr[:m]*km**-1.5
    s=np.dot(w,Gzeta(km/m,ze))
    return C*(s+tail_after(m))

def logpmf(m,w):
    return lgamma(m+1)-lgamma(w+1)-lgamma(m-w+1)+w*math.log(rho)+(m-w)*math.log(1-rho)

z=np.load('slc_rows_100k.npz'); ts=z['ts']; rows=z['rows']
results=[]
for i,m in enumerate(ts):
    row=rows[i][:m+1]
    # choose w near diffusive range: zeta in [0.4,2.2]; w = z+mp, z=ze*sig*sqrt(m)
    for ze in [0.5,0.8,1.1,1.4,1.7,2.0]:
        zz=ze*sig*math.sqrt(m)
        w=int(round(zz+m*rho))
        if w<1 or w>=m: continue
        zval=w-m*rho
        if abs(zval-zz)>0.6: continue
        zeta=zval/(sig*math.sqrt(m))
        q=row[w]
        if q<=0: continue
        pf=math.exp(logpmf(m,w))
        U=q/pf
        # A_m
        karr=np.arange(1,m+1,dtype=np.float64)
        bkarr=0.5-(karr*rho)%1.0
        Amv=Am(zeta,m,karr,bkarr)
        for tag,(mu,dl,K) in [('file',(mu_f,del_f,K_f)),('bias',(mu_b,del_b,K_b))]:
            E=U*m*mu/(zval+dl) - (1 - K*zeta/math.sqrt(m) + Amv)
            results.append((m,zeta,tag,E,Amv,U))
import collections
agg=collections.defaultdict(list)
for m,ze,tag,E,Amv,U in results: agg[tag].append((m,ze,E))
for tag in ['file','bias']:
    Es=[e[2] for e in agg[tag]]
    ms=[e[0] for e in agg[tag]]
    print(tag,'n=%d  mean E=%.3e  max|E|=%.3e  mean|E|*m=%.3f'%(len(Es),np.mean(Es),np.max(np.abs(Es)),np.mean([abs(e)*m for e,(m,_,_) in zip(Es,agg[tag])])))
    # E should be O(1/m): check E*m distribution
    Em=[e[2]*e[0] for e in agg[tag]]
    print('   E*m: mean=%.4f std=%.4f min=%.4f max=%.4f'%(np.mean(Em),np.std(Em),np.min(Em),np.max(Em)))
np.save('audit_eq1.npy',np.array([(m,ze,0,E) for m,ze,tag,E,Amv,U in results]))
