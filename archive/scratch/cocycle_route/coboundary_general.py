"""Verify general coboundary: for g(H)=2^{-jH}, j=1,2:
  sum_p [dg_up(H_{p-1}) 1{up} + dg_stay(H_{p-1}) 1{stay}] = g(H_L)-g(H_0)
where dg_up = g(H+alpha-1)-g(H), dg_stay = g(H-1)-g(H).
For g=2^{-jH}:  dg_up = (rj-1) g(H), dg_stay = (sj-1) g(H)
  rj = 2^{-j(alpha-1)} = (2/3)^j,  sj = 2^{j}.
So (rj-1)*Yj + (sj-1)*Zj = 2^{-j H_L} - 1,  Yj=sum_up 2^{-jH_{p-1}}, Zj=sum_stay.
Check with j=2 on small cases via exact DP tracking Y2,Z2 (T2=Y2+Z2)."""
from fractions import Fraction
from exact_dp import minw_list

def dp_j(L,w0,j):
    """Track F (counts), FYj (up-mem with 2^{-jH}), FTj (total 2^{-jH} local time).
    inc at transition (p-1,v)->(p,*): 2^{-j H_{p-1}} = 2^{j(p-1)}/3^{j v}."""
    mw=minw_list(L)
    S=w0+1; W=w0+1
    # scale: use denominator 3^{j*S}; increments 2^{j(p-1)}*3^{j(S-v)}
    F=[[0]*W for _ in range(L+1)]
    Y=[[0]*W for _ in range(L+1)]   # sum over up-steps of 2^{-jH}
    T=[[0]*W for _ in range(L+1)]   # sum over all positions q=0..p-1 of 2^{-jH_q}
    F[0][0]=1
    for p in range(1,L+1):
        m=mw[p];Fp=F[p];Yp=Y[p];Tp=T[p];Fm=F[p-1];Ym=Y[p-1];Tm=T[p-1];p1=p-1
        jp1=j*p1
        for w in range(m,W):
            # stay (p-1,w)->(p,w): T-term 2^{-jH_{p-1}}=2^{jp1}/3^{jw}; no Y-inc
            c=Fm[w]
            if c:
                Fp[w]+=c; Yp[w]+=Ym[w]
                Tp[w]+=Tm[w]+(c<<jp1)*(3**(j*(S-w)))
            # up (p-1,w-1)->(p,w): Y-inc and T-term both 2^{jp1}/3^{j(w-1)}
            if w>=1:
                c1=Fm[w-1]
                if c1:
                    sc=(c1<<jp1)*(3**(j*(S-w+1)))
                    Fp[w]+=c1
                    Yp[w]+=Ym[w-1]+sc
                    Tp[w]+=Tm[w-1]+sc
    C=F[L][w0]
    if C==0: return None
    den=(3**(j*S))*C
    EY=Fraction(Y[L][w0],den); ET=Fraction(T[L][w0],den)
    EZ=ET-EY
    return EY,EZ,ET,C

if __name__=='__main__':
    alpha=1.0/ ( __import__('math').log(2)/__import__('math').log(3) ) # =log2(3)
    alpha=__import__('math').log2(3)
    for j in [1,2]:
        rj=(2/3)**j; sj=2.0**j
        print(f'--- j={j}: ({rj-1:.4f})Yj + ({sj-1:.4f})Zj = 2^{{-{j}H_L}}-1')
        for (L,w0) in [(4,3),(23,15),(10,7)]:
            r=dp_j(L,w0,j)
            if r is None: continue
            EY,EZ,ET,C=r
            HL=alpha*w0-L
            rhs=Fraction(2**L,3**w0)**j - 1   # 2^{-j H_L} = (2^L/3^{w0})^j
            lhs=(rj-1)*EY+(sj-1)*EZ
            print(f'  L={L} w0={w0}: lhs={float(lhs):.6f} rhs={float(rhs):.6f} diff={float(lhs-rhs):.2e}')
