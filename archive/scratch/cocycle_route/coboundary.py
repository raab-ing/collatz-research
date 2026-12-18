"""Verify the coboundary identity Y - 3Z = 3(1 - 2^{-H_L}) and Y=(3T+c')/4.

T = sum_{q=0}^{L-1} 2^q/3^{w_q}   (total 3^{-V} local time over all positions)
Z = sum_{stay steps} 2^{p-1}/3^{w_{p-1}}   (stay-step memory)
Y = sum_{up steps} 2^{p-1}/3^{w_{p-1}}     (up-step memory = certificate memory)

Claim (pathwise, pinned ensemble): 4Y - 3T = 3 - 3*2^{-H_L},  H_L = alpha*w0 - L.
"""
from fractions import Fraction
from exact_dp import minw_list, upper_records_dmax
import math

RHO=math.log(2)/math.log(3); ALPHA=1/RHO

def forward_all(L,w0):
    """F,G(=FY*3^S),FT(=FT*3^S) tables."""
    mw=minw_list(L)
    S=w0+1; W=w0+1
    F=[[0]*W for _ in range(L+1)]
    G=[[0]*W for _ in range(L+1)]   # Y memory (up-steps)
    T=[[0]*W for _ in range(L+1)]   # T = total local time sum_{q=0}^{p-1}2^q/3^{w_q}
    F[0][0]=1
    for p in range(1,L+1):
        m=mw[p];Fp=F[p];Gp=G[p];Tp=T[p];Fm=F[p-1];Gm=G[p-1];Tm=T[p-1];p1=p-1
        for w in range(m,W):
            # stay from (p-1,w): no up-inc for Y; T-term uses source weight w: 2^{p-1}/3^w
            c=Fm[w]
            if c:
                Fp[w]+=c
                Gp[w]+=Gm[w]
                Tp[w]+=Tm[w]+(c<<p1)*(3**(S-w))
            # up from (p-1,w-1): Y-inc 2^{p-1}/3^{w-1}; T-term uses source w-1: 2^{p-1}/3^{w-1}
            if w>=1:
                c1=Fm[w-1]
                if c1:
                    Fp[w]+=c1
                    Gp[w]+=Gm[w-1]+(c1<<p1)*(3**(S-w+1))
                    Tp[w]+=Tm[w-1]+(c1<<p1)*(3**(S-w+1))
    C=F[L][w0]
    if C==0: return None
    EY=Fraction(G[L][w0],(3**S)*C)
    ET=Fraction(T[L][w0],(3**S)*C)
    return EY,ET,C

def H_of(L,w0): return ALPHA*w0-L

if __name__=='__main__':
    # verify on small cases first
    for (L,w0) in [(4,3),(23,15),(42,27),(10,7)]:
        r=forward_all(L,w0)
        if r is None: continue
        EY,ET,C=r
        HL=H_of(L,w0)
        # 2^{-H_L} = 2^{L - alpha*w0} = 2^L/3^{w0}
        t2=Fraction(2**L,3**w0)
        lhs=4*EY-3*ET
        rhs=3-3*t2
        print(f'L={L} w0={w0}: E[Y]={float(EY):.6f} E[T]={float(ET):.6f} 4Y-3T={float(lhs):.6f} vs 3-3*2^-HL={float(rhs):.6f} diff={float(lhs-rhs):.2e}')
    # records s=3
    print('\nrecords s=3:')
    for k,d in [(149,94),(233,147),(317,200),(401,253),(485,306)]:
        L=k-4;w0=d-2
        r=forward_all(L,w0)
        EY,ET,C=r
        HL=H_of(L,w0);t2=Fraction(2**L,3**w0)
        lhs=4*EY-3*ET;rhs=3-3*t2
        print(f'k={k}: E[Y]={float(EY):.6f} E[T]={float(ET):.6f} check={float(lhs-rhs):.2e} 2^-HL={float(t2):.6f}')
