"""Exact integer DP for positive paths: counts C(L,w), memory sums, profiles.

Objects (1-indexed positions p=1..L, weights w_p in {0..w0}):
  path: w_0=0 -> w_L=w0, increments in {0,+1}, positivity w_p >= minw[p]
        where minw[p] = smallest w with 3^w >= 2^p  (= floor(p*rho)+1).
  memory increment at position p (up-step, pre-weight w): inc = 2^{p-1}/3^w
        = 2^{-H_{p-1}},  H_{p-1} = alpha*w - (p-1).
  Y(path) = sum_p inc_p * 1{up at p};   M(L,w0) = E[Y] = sum_p prof[p].

All arithmetic exact: counts are Python ints; memory sums scaled by 3^S.
"""
import math, json, sys, time
from fractions import Fraction

RHO = math.log(2.0)/math.log(3.0)  # = 1/alpha

def minw_list(L):
    """minw[p] for p=0..L : smallest w with 3^w >= 2^p (strict positivity)."""
    mw=[0]*(L+1)
    w=0
    # 3^w >= 2^p  <=>  w*ln3 >= p*ln2 ; use integer compare to be exact
    for p in range(1,L+1):
        while (3**w) < (1<<p):
            w+=1
        mw[p]=w
    return mw

def upper_records_dmax(dmax):
    """(k,d) upper records of alpha=log2(3): k=ceil(d*alpha), eps=k-d*alpha new min."""
    alpha=math.log2(3.0)
    best=None;recs=[]
    for d in range(1,dmax+1):
        k=math.ceil(d*alpha)
        if k<=d*alpha: k+=1
        eps=k-d*alpha
        if best is None or eps<best-1e-15:
            best=eps;recs.append((k,d))
    return recs

def forward(L, w0, mw):
    """F[p][w] counts and G[p][w] = FY[p][w]*3^S (S=w0+1) for p=0..L, w=0..w0."""
    S=w0+1
    W=w0+1
    F=[[0]*W for _ in range(L+1)]
    G=[[0]*W for _ in range(L+1)]
    F[0][0]=1
    p3=S  # scale exponent
    for p in range(1,L+1):
        m=mw[p]
        Fp=F[p];Gp=G[p];Fm=F[p-1];Gm=G[p-1]
        p1=p-1
        # stay: (p-1,w)->(p,w) for w>=m ; up: (p-1,w-1)->(p,w) for w>=m
        for w in range(m,W):
            c=Fm[w]
            if c:
                Fp[w]+=c
                Gp[w]+=Gm[w]
            c1=Fm[w-1] if w>=1 else 0
            if c1:
                Fp[w]+=c1
                # inc scaled: 2^{p-1}/3^{w-1} * 3^S = 2^{p-1} * 3^{S-w+1}
                Gp[w]+=Gm[w-1] + (c1<<p1)*(3**(S-w+1))
    return F,G

def backward(L, w0, mw):
    """B[p][w] = # completions from (p,w) to (L,w0), positions p+1..L."""
    W=w0+1
    B=[[0]*W for _ in range(L+1)]
    B[L][w0]=1
    for p in range(L-1,-1,-1):
        m=mw[p+1]
        Bp=B[p];Bn=B[p+1]
        for w in range(W):
            tot=0
            if w>=m: tot+=Bn[w]      # stay to (p+1,w)
            if w+1<W and w+1>=m: tot+=Bn[w+1]  # up to (p+1,w+1)
            Bp[w]=tot
    return B

def profile(L,w0,mw,F,B):
    """prof[p] numerator Pnum[p] and denominator D = 3^S * C(L,w0).
    prof[p] = sum_w F[p-1][w]*B[p][w+1]*2^{p-1}/3^w / C(L,w0)."""
    S=w0+1
    C=F[L][w0]
    den=(3**S)*C
    Pnum=[0]*(L+1)
    for p in range(1,L+1):
        Fp=F[p-1];Bp=B[p]
        acc=0
        # up-step at position p: (p-1,w)->(p,w+1), inc=2^{p-1}/3^w
        for w in range(0,w0):
            c=Fp[w]
            if c and Bp[w+1]:
                acc+=c*Bp[w+1]*((1<<(p-1))*(3**(S-w)))
        Pnum[p]=acc
    return Pnum,den,C

def analyze(L,w0,keep=False):
    t0=time.time()
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    C=F[L][w0]
    if C==0:
        return {'L':L,'w0':w0,'C':'0','M':None,'empty':True}
    S=w0+1
    Mnum=G[L][w0]; Mden=(3**S)*C
    M=Fraction(Mnum,Mden)
    res={'L':L,'w0':w0,'C':str(C),'M':str(M),'Mfloat':float(M),
         'build_s':round(time.time()-t0,1)}
    if keep:
        B=backward(L,w0,mw)
        Pnum,den,_=profile(L,w0,mw,F,B)
        prof=[Fraction(Pnum[p],den) for p in range(L+1)]
        res['prof']=[str(x) for x in prof[1:]]
        res['sumprof']=str(sum(prof[1:]))
        res['profile_s']=round(time.time()-t0,1)
    return res

if __name__=='__main__':
    # records (k,d); for gap s: L=k-1-s, w0=d-2
    recs=upper_records_dmax(2000)
    print('records:',recs)
    # quick test on smallest nontrivial
    for (k,d) in [(8,5),(27,17),(46,29),(65,41)]:
        for s in [3,4,5]:
            L=k-1-s; w0=d-2
            if L<1 or w0<1 or w0>L: continue
            r=analyze(L,w0)
            if r.get('empty'): continue
            print(f'k={k} d={d} s={s}: L={L} w0={w0} C={r["C"][:40]}... M={r["Mfloat"]:.6f} ({r["build_s"]}s)')
