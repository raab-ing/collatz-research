"""E_c[Lambda_L | end w] where Lambda_L=sum_{p=0}^{L-1} 3^{-S_p}, S_p=w_p-p*rho.
B_{L,w}=sum_paths (sum_p 3^{-S_p}) * mu^{-L}   (unnormalized, /c_{L,w} later)
Recursion: B_{L,w}=mu^-1 sum_{w' in {w,w-1}} [B_{L-1,w'} + c_{L-1,w'}*3^{-(w'-(L-1)rho)}]
Also C_{L,w}=c count. Check E[Lambda]=B/C converges in L."""
import math, numpy as np
RHO=math.log(2)/math.log(3); H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
invmu=1.0/MU; LN3=math.log(3.0)
Lmax=3000
def run(y):
    # track only w near L*rho+y: store dicts
    C=[{0:1.0}]; B=[{0:0.0}]
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1; wmax=L
        # window around target y
        wc=int(round(L*RHO+y))
        if wc<wmin: wc=wmin
        lo=max(wmin,wc-3); hi=min(wmax,wc+3)
        cnew={}; bnew={}
        for w in range(lo,hi+1):
            cv=0.0; bv=0.0
            for wp in (w,w-1):   # stay wp=w? no: w_L=w from w'=w(stay) or w-1(up)
                # predecessors: w'=w (stay, delta0) gives w_L=w; w'=w-1 (up) gives w_L=w
                pass
            # do explicitly:
            for wp,delta in ((w,0),(w-1,1)):
                if wp<0: continue
                cp=C[L-1].get(wp,0.0)
                if cp==0.0: continue
                bp=B[L-1].get(wp,0.0)
                Ssrc=wp-(L-1)*RHO
                w3=math.exp(-Ssrc*LN3)   # 3^{-S}
                cv+=cp*invmu
                bv+=(bp+cp*w3)*invmu
            cnew[w]=cv; bnew[w]=bv
        C.append(cnew); B.append(bnew)
    out=[]
    for L in [100,300,1000,2000,3000]:
        w=int(round(L*RHO+y))
        if w in C[L] and C[L][w]>0:
            out.append((L,B[L][w]/C[L][w]))
    return out
for y in [1.0,3.0,5.0]:
    print('y=',y, run(y))
