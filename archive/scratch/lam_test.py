import numpy as np, math
from g_zeta_dp import dp, RHO, SIG, SIG2

# q~/q at O(1) endpoint y=S_n=j_n-n*rho ; fit ratio = c0 + c1/sqrt(n)+c2/n
def ratio_at(n,y):
    P,Pr,Pi=dp(n)
    jn=int(round(n*RHO+y))
    qn=P[n,jn]
    if qn<=0: return None
    return complex(Pr[n,jn],Pi[n,jn])/qn

Ns=[200,400,800,1600,3200]
for y in [1.0,2.0,3.0]:
    print("=== endpoint y=%.1f ==="%y)
    rs=[]
    for n in Ns:
        r=ratio_at(n,y)
        rs.append(r)
        print("  n=%4d  q~/q=% .6f%+.6fi"%(n,r.real,r.imag))
    # fit ratio = c0 + c1 n^-1/2 + c2 n^-1 + c3 n^-3/2
    A=[]; 
    for n in Ns: A.append([1.0,n**-0.5,n**-1.0,n**-1.5])
    A=np.array(A)
    for comp in [0,1]:
        yv=np.array([r.real if comp==0 else r.imag for r in rs])
        coef,_,_,_=np.linalg.lstsq(A,yv,rcond=None)
        pred=A@coef; rms=np.sqrt(np.mean((pred-yv)**2))
        print("   %s: c0=%.6f c1(n^-1/2)=%.5f c2(n^-1)=%.5f c3=%.5f rms=%.1e"%(
            're' if comp==0 else 'im',coef[0],coef[1],coef[2],coef[3],rms))
    print()
