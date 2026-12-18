"""lower_rigorous.py — mirrored lower bound c_{L,y} >= m L^{-3/2} G(y), L>=L0.

Structure (fixes the y~8.35 pre-asymptotic ramp: d/G->0.8 only for L>=~1500):
  P(L): c_{L,y} >= m L^-3/2 G(y) for L>=L0=2000, 0<y<=8.35.
  - P(L) for L in [L0,2L0) verified EXACTLY (D[L] DP; d/G>=0.767 -> m=0.7).
  - For L>=2L0: recurrence split at j=L0:
      j>=L0 : IH P(j)  ->  >= m * T_low,  T_low=sum_{j>=L0} j^-3/2 S_low(k=L-j,y)
              S_low(k,y)=sum_i kappa(k,i) G_low(y-eta_k-i),  G_low=u_c^-y (V_asc>=1)
              k=L-j >= L-(L0-1) >= L0+1 >= 2001  -> kappa exact, beta_i clean
      j<L0  : exact c_j (D table), sqrt(L)kappa(L-j,i)>=beta_i=inf_{k>=2000} sqrt(k)kappa(k,i)
              -> contribution >= L^-1/2 b_low(y,theta)
  Closure: c >= m R_low L^-3/2 G + L^-3/2 b_low  =>  m >= b_low/(G(1-R_low)).
"""
import numpy as np, math, time
rho=1.0/math.log2(3.0); u_c=rho/(1-rho)
H2=-(rho*math.log2(rho)+(1-rho)*math.log2(1-rho)); mu=2.0**H2; invmu=1.0/mu; lnmu=math.log(mu)
dd=np.load('scratch/slc_Vasc_fine.npz'); xs=dd['xs'];U=dd['U'];dx=dd['dx'].item()
def Vasc(y):
    if y<=0: return 0.0
    i=int(y/dx);i=min(max(i,0),len(U)-2);f=(y-xs[i])/dx
    return float(U[i]*(1-f)+U[i+1]*f)
def G(y): return Vasc(y)*u_c**(-y) if y>0 else 0.0
def Glow(y): return u_c**(-y) if y>0 else 0.0     # V_asc>=1

L0=2000; TWOL0=4000
# exact count table D[j] to TWOL0 (for base P(L), L<TWOL0, and j<L0 exact part)
t0=time.time()
D=[None]*(TWOL0+1); D[0]=np.array([1.0])
for j in range(1,TWOL0+1):
    prev=D[j-1]; nC=np.zeros(j+1); nC[0:j]=invmu*prev[0:j]; nC[1:j+1]+=invmu*prev[0:j]
    bnd=int(math.floor(j*rho))+1
    if bnd<=j: nC[:bnd]=0.0
    D[j]=nC
print('D table to',TWOL0,'in %.1fs'%(time.time()-t0))

# kappa/eta tables to KMAX (for R_low j>=L0 part and beta_i)
KMAX=6000; IMAX=18
def logC(k,b): return math.lgamma(k+1)-math.lgamma(b+1)-math.lgamma(k-b+1)
def kappa(k,i):
    b=int(math.floor(k*rho))+1+i
    return math.exp(logC(k,b)-k*lnmu) if b<=k else 0.0
t0=time.time()
KAP=np.zeros((KMAX+1,IMAX+1)); ETA=np.zeros(KMAX+1)
for k in range(1,KMAX+1):
    ETA[k]=math.ceil(k*rho)-k*rho
    for i in range(IMAX+1): KAP[k,i]=kappa(k,i)
print('KAP/ETA to',KMAX,'in %.1fs'%(time.time()-t0))

# ---- beta_i = inf_{k>=L0+1} sqrt(k) kappa(k,i), i<=IMAXB ----
IMAXB=10; KLO=L0+1
beta=np.full(IMAXB+1,np.inf)
for k in range(KLO,KMAX+1):
    sk=math.sqrt(k)
    for i in range(IMAXB+1):
        v=sk*KAP[k,i]
        if 0<v<beta[i]: beta[i]=v
print('beta_i (k in [%d,%d]):'%(KLO,KMAX),np.round(beta,4))

# ---- S_low / R_low for j>=L0 part ----
def S_low(k,y):
    s=0.0;e=ETA[k]
    for i in range(IMAX+1):
        gl=Glow(y-e-i)
        if gl>0: s+=KAP[k,i]*gl
    return s
Lref=8000
def Rlow_jgeL0(y):
    # T_low = sum_{j>=L0} j^-3/2 S_low(Lref-j... careful: k=L-j segment, j=L-k prefix
    # j>=L0  <=>  k <= Lref-L0 ;  j=Lref-k
    tot=0.0
    for k in range(1,Lref-L0+1):
        j=Lref-k
        if j<L0: break
        tot+=j**-1.5*S_low(k,y)
    return tot*Lref**0.5/G(y)

# ---- b_low(y,th): j<L0 exact c_j, sqrt(L)kappa>=beta_i ----
def cjy(j,yp):
    if yp<=0 or j==0: return 0.0
    w=yp+j*rho; wi=int(round(w))
    if abs(w-wi)>1e-6 or wi<0 or wi>j: return 0.0
    return float(D[j][wi])
def blow(y,th):
    tot=0.0
    for j in range(0,L0):
        dj=D[j]
        if dj is None: continue
        fr=(th-j*rho)%1.0; et=1.0-fr if fr>1e-12 else 0.0
        for i in range(0,IMAXB+1):
            if beta[i]<=0: continue
            yp=y-et-i
            if yp<=0: continue
            w=yp+j*rho; wi=int(round(w))
            if abs(w-wi)>1e-6 or wi<0 or wi>j: continue
            cj=dj[wi]
            if cj>0: tot+=beta[i]*cj
    return tot

# ---- M over (y,th) grid ----
Mest=0; arg=None
ygrid=[]
for th in np.arange(0.02,1.0,0.05):
    for n in range(0,9):
        y=n+1.0-th
        if 0.4<y<=8.35: ygrid.append((th,y))
for (th,y) in ygrid:
    bl=blow(y,th); R=Rlow_jgeL0(y); g=G(y)
    if g<=0 or (1-R)<=0.02: continue
    mm=bl/((1-R)*g)
    if mm>Mest: Mest=mm; arg=(round(th,2),round(y,2),round(bl,3),round(R,4),round(g,3))
print('M_ind:',round(Mest,3),'argmax=',arg,'(n_y=%d)'%len(ygrid))

# ---- base P(L) for L in [L0,TWOL0): inf c L^1.5/G over y<=8.35 ----
infv=1e9; iarg=None
for L in range(L0,TWOL0):
    base=L*rho; dL=D[L]
    for w in range(len(dL)):
        y=w-base
        if y<=0.05 or y>8.4: continue
        c=dL[w]
        if c<=0: continue
        g=G(y)
        if g<=0: continue
        r=c*L**1.5/g
        if r<infv: infv=r; iarg=(L,round(y,3))
print('base inf_{L in [%d,%d)} c L^1.5/G ='%(L0,TWOL0),round(infv,4),'at',iarg)
print('=> feasible m in [M_ind, inf_base] = [%.3f, %.4f] ; m=0.65 OK: %s'%(
    Mest,infv, Mest<=0.65<=infv))
