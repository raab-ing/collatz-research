"""Grid exploration: M(L,w0), C(L,w0) for all feasible (L,w0) at small L.
Look for recursions, closed forms, reversal-type identities."""
from fractions import Fraction
from exact_dp import minw_list, forward, upper_records_dmax

def grid(Lmax):
    mw=minw_list(Lmax)
    # forward DP carrying F and G for ALL w simultaneously up to Lmax
    # but G needs scale 3^S which depends on target w0... instead carry FY as Fraction? 
    # Alternative: carry G_w scaled per-target is impossible; carry FY numerator over 3^{Lmax+1}
    # Use scale S = Lmax+2 (covers all w<=Lmax): inc_scaled = 2^{p-1}*3^{S-w+1}
    S=Lmax+2
    W=Lmax+1
    F=[[0]*W for _ in range(Lmax+1)]
    G=[[0]*W for _ in range(Lmax+1)]
    F[0][0]=1
    for p in range(1,Lmax+1):
        m=mw[p];Fp=F[p];Gp=G[p];Fm=F[p-1];Gm=G[p-1];p1=p-1
        for w in range(m,W):
            c=Fm[w]
            if c:
                Fp[w]+=c;Gp[w]+=Gm[w]
            c1=Fm[w-1] if w>=1 else 0
            if c1:
                Fp[w]+=c1
                Gp[w]+=Gm[w-1]+(c1<<p1)*(3**(S-w+1))
    # M(L,w) = G[L][w]/(3^S F[L][w])
    return F,G,S

if __name__=='__main__':
    Lmax=40
    F,G,S=grid(Lmax)
    print('L w0 | C(L,w0) | M(L,w0) | x=w0-L*rho')
    rho=0.630929753571457
    for L in [10,15,20,25,30,35,40]:
        for w0 in range(1,L+1):
            C=F[L][w0]
            if C==0: continue
            M=Fraction(G[L][w0],(3**S)*C)
            print(f'{L:3d} {w0:3d} | {C} | {float(M):.6f} | {w0-L*rho:+.4f}')
        print()
