import numpy as np, math
from math import lgamma, log, sqrt, pi
rho=1.0/math.log2(3.0); sig2=rho*(1-rho); sig=math.sqrt(sig2); C=1.0/(sig*math.sqrt(2*pi))
mu_f,del_f,K_f=0.28842998,0.16828278,0.34873429
KMAX=3000000
kk=np.arange(1,KMAX+1,dtype=np.float64); bk=0.5-(kk*rho)%1.0; wk=bk*kk**-1.5
Wtot=wk.sum(); pref=np.concatenate(([0.0],np.cumsum(wk)))
def tail_after(m): return Wtot-pref[m]
def Gzeta(t,ze):
    out=np.ones_like(t); mask=t<1.0; tt=t[mask]
    out[mask]=1.0-(1.0-tt)**-1.5*np.exp(-ze*ze*tt/(2*(1.0-tt)))
    return out
def logpmf(m,w):
    return lgamma(m+1)-lgamma(w+1)-lgamma(m-w+1)+w*math.log(rho)+(m-w)*math.log(1-rho)
z=np.load('slc_rows_100k.npz'); ts=z['ts']; rows=z['rows']
data=[]
for i,m in enumerate(ts):
    row=rows[i][:m+1]; karr=np.arange(1,m+1,dtype=np.float64); bkarr=0.5-(karr*rho)%1.0
    wkm=bkarr*karr**-1.5
    for w in range(1,m):
        zval=w-m*rho; zeta=zval/(sig*math.sqrt(m))
        if zeta<0.45 or zeta>2.3: continue
        q=row[w]
        if q<=0: continue
        U=q/math.exp(logpmf(m,w))
        # A_m
        s=np.dot(wkm,Gzeta(karr/m,zeta))
        Amv=C*(s+tail_after(m))
        E=U*m*mu_f/(zval+del_f)-(1-K_f*zeta/math.sqrt(m)+Amv)
        EnoA=U*m*mu_f/(zval+del_f)-(1-K_f*zeta/math.sqrt(m))
        data.append((m,zeta,E,EnoA,Amv))
D=np.array(data)
print('total points',len(D))
# residual E vs m: bin by m
for m in [20000,40000,60000,80000,100000]:
    sel=D[np.abs(D[:,0]-m)<1]
    if len(sel): print('m=%6d n=%3d  |E|mean=%.2e  |E|max=%.2e  EnoA|mean=%.2e  Am|mean=%.2e'%(m,len(sel),np.abs(sel[:,2]).mean(),np.abs(sel[:,2]).max(),np.abs(sel[:,3]).mean(),np.abs(sel[:,4]).mean()))
# check E ~ c/m: E*m stats per zeta band
for lo,hi in [(0.45,0.9),(0.9,1.4),(1.4,2.3)]:
    sel=D[(D[:,1]>=lo)&(D[:,1]<hi)]
    Em=sel[:,2]*sel[:,0]
    print('zeta[%g,%g): n=%d  E*m mean=%.4f std=%.4f  corr(E,m)=%.3f'%(lo,hi,len(sel),Em.mean(),Em.std(),np.corrcoef(sel[:,2],sel[:,0])[0,1]))
# does E scale like 1/m? fit E = c/m^alpha per point using two m's is hard; check E vs 1/m linearity pooled
# group by zeta nearest and see E*m stability across m
np.save('audit_eq1b.npy',D)
