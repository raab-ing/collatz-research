# Exact z-series kernel solver for period-4 [T2,T2,T1,T1] resolvent.
# What = integer banded operator (bulk C(6,d+2) offsets -2..4, defect row0=14).
# Bivariate GF F(x,w) = sum_{i,p} (What^p)_{i,1} x^i w^p = N/K
#   K = x^4 - w(1+x)^6 ,  Kinv[m] = x^{-4-4m}(1+x)^{6m}
#   N = x^5 + w(-x-6x^2-15x^3) + w*sum_{j=0}^{3} Q_j(x) Phi_j(w)
#   Q_0=-(1+6x+15x^2+20x^3+x^4), Q_1=-(x+6x^2+15x^3),
#   Q_2=-(x^2+6x^3), Q_3=-(x^3)
#   Phi_j(w)=sum_p v_p[j] w^p, v_p[j]=(What^p)_{j,1}
# [w^p]F polynomial in x (deg<=~4p+c) => negative powers x^{-4}..x^{-1}=0
# give 4 linear eqs for unknowns v_{p-1}[0..3].  v_p[i]=[x^i]F_p all i.
from fractions import Fraction as Fr
from math import comb
import sys

P=int(sys.argv[1]) if len(sys.argv)>1 else 40
# ---- Kinv[m] = x^{-4-4m}(1+x)^{6m}: dict power->coeff ----
def build_Kinv(P):
    K=[dict() for _ in range(P+1)]
    for m in range(P+1):
        for j in range(6*m+1):
            K[m][-4-4*m+j]=comb(6*m,j)
    return K
Kinv=build_Kinv(P)
# ---- Q_j(x): dict power->coeff (j=0..3) ----
Q=[
 {0:-1,1:-6,2:-15,3:-20,4:-1},     # Q0=-(1+6x+15x^2+20x^3+x^4)
 {1:-1,2:-6,3:-15},               # Q1=-(x+6x^2+15x^3)
 {2:-1,3:-6},                     # Q2=-(x^2+6x^3)
 {3:-1},                          # Q3=-(x^3)
]
# N_a(x): for a=0 ->{5:1}; a=1->{1:-1,2:-6,3:-15}; a>=2 -> sum_j Q_j * v_{a-1}[j]
# We keep N_a symbolic: represent as dict power -> (const_part, [coeffs of u_j])
# where u_j = v_{a-1}[j].  Only a=p term has unknowns (u_j=v_{p-1}[j]); a<p known.

def N_const(a, phi):
    """N_a(x) as dict power->Fraction, using known phi[j][a-1] for j=0..3."""
    if a==0: return {5:Fr(1)}
    if a==1: return {1:Fr(-1),2:Fr(-6),3:Fr(-15)}
    # a>=2: sum_j Q_j(x)*phi[j][a-1]
    out={}
    for j in range(4):
        c=phi[j][a-1]
        if c==0: continue
        for pw,cf in Q[j].items():
            out[pw]=out.get(pw,Fr(0))+cf*c
    return {k:v for k,v in out.items() if v!=0}

def N_unknown_part(p):
    """Coefficient of u_j=v_{p-1}[j] in N_p(x)*Kinv[0]=N_p*x^{-4}.
    Returns dict: for each unknown j, dict power->coeff  (the x^{-4}Q_j part)."""
    # N_p(x)=sum_j Q_j(x) u_j ; times x^{-4}
    res=[]
    for j in range(4):
        d={}
        for pw,cf in Q[j].items():
            d[pw-4]=cf
        res.append(d)
    return res

def Fp_with_u(phi,p,u):
    """[w^p]F = sum_{b=0}^p N_{p-b} Kinv[b]; N_p carries unknowns u_0..3.
    Returns dict power->coeff (affine in u already substituted)."""
    F={}
    for b in range(0,p+1):
        a=p-b
        if a==0:
            Na={5:Fr(1)}
        elif a==1:
            Na={1:Fr(-1),2:Fr(-6),3:Fr(-15)}
        else:
            Na=N_const(a,phi)
        # multiply Na (x-poly) by Kinv[b]
        for pw1,c1 in Na.items():
            for pw2,c2 in Kinv[b].items():
                F[pw1+pw2]=F.get(pw1+pw2,Fr(0))+c1*c2
    # add unknown part: N_p(x)*x^{-4} with u_j
    for j in range(4):
        for pw,cf in N_unknown_part(p)[j].items():
            F[pw]=F.get(pw,Fr(0))+cf*u[j]
    return {k:v for k,v in F.items() if v!=0}

PWS=[-4,-3,-2,-1]
def neg_coeffs(phi,p):
    """Return (base_neg[4], M[4][4]) for powers -4,-3,-2,-1.
    base_neg[i]=coeff with u=0 ; M[i][j]=d coeff(power PWS[i]) / d u_j."""
    F0=Fp_with_u(phi,p,[Fr(0)]*4)
    base=[F0.get(pw,Fr(0)) for pw in PWS]
    cols=[]
    for j in range(4):
        e=[Fr(1) if k==j else Fr(0) for k in range(4)]
        Fj=Fp_with_u(phi,p,e)
        cols.append([Fj.get(pw,Fr(0))-F0.get(pw,Fr(0)) for pw in PWS])
    # cols[j][i]; want M[i][j]
    M=[[cols[j][i] for j in range(4)] for i in range(4)]
    return base,M

def solve4(M,b):
    A=[row[:]+[bb] for row,bb in zip(M,b)]
    for c in range(4):
        piv=next(r for r in range(c,4) if A[r][c]!=0)
        A[c],A[piv]=A[piv],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(4):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [A[i][4] for i in range(4)]

def main():
    phi=[[Fr(0)]*(P+2) for _ in range(4)]
    # v_0[j]=delta_{j1}: but we solve j=0..3 -> v_0 = [0,1,0,0]
    phi[0][0]=Fr(0);phi[1][0]=Fr(1);phi[2][0]=Fr(0);phi[3][0]=Fr(0)
    # also need v_p[4] later from F positive powers; store all v_p[i]
    Vall=[[Fr(0)]*(P+2) for _ in range(8)]  # Vall[i][p]
    Vall[0][0]=Fr(0);Vall[1][0]=Fr(1)  # v_0[0..1]; v_0[4]=0 etc
    for p in range(2,P+1):
        base,M=neg_coeffs(phi,p)
        u=solve4(M,[-x for x in base])
        for j in range(4): phi[j][p-1]=u[j]
        # build full F_p to extract v_p[i] for i=0..JSTORE
        Fp=Fp_with_u(phi,p,u)
        JSTORE=7
        # v_p[0] = F_p[0] + v_{p-1}[0]  (constant term carries a (1-w) factor);
        # v_{p-1}[0] = u[0] just solved this order
        for i in range(JSTORE+1):
            Vall[i][p]=Fp.get(i,Fr(0))
        Vall[0][p]=Fp.get(0,Fr(0))+u[0]   # correct constant term
        # consistency: deeper negative powers should vanish
        deepneg={pw:cf for pw,cf in Fp.items() if pw<-4}
        print(f'p={p}: u(v_{p-1}[0..3])={[str(x) for x in u]} deepneg={ {k:str(v) for k,v in list(deepneg.items())[:3]} } nneg={len(deepneg)}')
    # save Vall
    with open('p4_kernel_phi.txt','w') as f:
        for i in range(8):
            f.write(' '.join(str(Vall[i][p]) for p in range(P+1))+'\n')
    print('saved p4_kernel_phi.txt')
if __name__=='__main__': main()
