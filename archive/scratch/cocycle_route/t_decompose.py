"""Drift/newpos decomposition for E[T] (total local time) vs E[Y] (up-memory).
T uses position marginals m_q = E[2^{-H_q}], q=0..L-1.
Compare cancellation ratio net/(|drift|+|newpos|)."""
from fractions import Fraction
from exact_dp import minw_list, forward, backward, profile, upper_records_dmax
from t_profile import marginals

def compute_Y(L,w0):
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    C=F[L][w0]
    if C==0: return None
    S=w0+1
    M=Fraction(G[L][w0],(3**S)*C)
    B=backward(L,w0,mw)
    Pnum,den,_=profile(L,w0,mw,F,B)
    prof=[Fraction(Pnum[p],den) for p in range(L+1)]
    return {'L':L,'w0':w0,'M':M,'prof':prof[1:]}

def compute_T(L,w0):
    m,C=marginals(L,w0)
    # m has index 0..L-1 ; E[T]=sum m[q]
    return {'L':L,'w0':w0,'m':m,'ET':sum(m)}

def decomp_Y(r1,r2):
    L1,L2=r1['L'],r2['L']
    drift=sum(r2['prof'][i]-r1['prof'][i] for i in range(L1))
    newpos=sum(r2['prof'][i] for i in range(L1,L2))
    return r2['M']-r1['M'],drift,newpos

def decomp_T(r1,r2):
    L1,L2=r1['L'],r2['L']
    m1,m2=r1['m'],r2['m']
    # m_q defined q=0..L-1 ; shared q<=L1-1? positions 0..L1-1 for r1, 0..L2-1 for r2
    # align: r1 covers q=0..L1-1, r2 covers q=0..L2-1. Shared q=0..L1-1.
    drift=sum(m2[q]-m1[q] for q in range(L1))
    newpos=sum(m2[q] for q in range(L1,L2))
    return r2['ET']-r1['ET'],drift,newpos

if __name__=='__main__':
    s=3;dmax=600
    rows=[]
    for k,d in upper_records_dmax(dmax):
        L=k-1-s;w0=d-2
        if L>=1 and 1<=w0<=L: rows.append((L,w0,k,d))
    # use records up to L~481 (k<=485 -> dmax gives up to 2593 but keep small for speed)
    rows=[r for r in rows if r[0]<=481]
    print('rows:',[(k,d,L,w) for L,w,k,d in rows])
    Y={};T={}
    for (L,w0,k,d) in rows:
        Y[(L,w0)]=compute_Y(L,w0)
        T[(L,w0)]=compute_T(L,w0)
        print(f'  L={L}: EY={float(Y[(L,w0)]["M"]):.6f} ET={float(T[(L,w0)]["ET"]):.6f}')
    for i in range(len(rows)-1):
        k1=rows[i][:2];k2=rows[i+1][:2]
        netY,drY,nwY=decomp_Y(Y[k1],Y[k2])
        netT,drT,nwT=decomp_T(T[k1],T[k2])
        gY=abs(float(drY))+abs(float(nwY));gT=abs(float(drT))+abs(float(nwT))
        print(f'L {rows[i][0]}->{rows[i+1][0]}:')
        print(f'   Y: net={float(netY):+.6f} drift={float(drY):+.6f} newpos={float(nwY):+.6f} ratio={abs(float(netY))/gY:.4f}')
        print(f'   T: net={float(netT):+.6f} drift={float(drT):+.6f} newpos={float(nwT):+.6f} ratio={abs(float(netT))/gT:.4f}')
