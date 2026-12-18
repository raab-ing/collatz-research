"""det_probe1.py — independent verification of the deadline determinant and
structural probes (lower-Hessenberg form, sigma-DP equivalence).

C(L,w0) = #{u_1<...<u_m in [L] : u_j <= E_j},  m=w0=d-2,
E_j = min(max(1,ceil(k(j-1)/d)), L),  L=k-1-s.
Claim: C = det[ binom(E_j - j + 1, i - j + 1) ]_{i,j=1..m}   (1-based)
"""
import math, random, itertools
from math import comb

def deadlines(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d   # ceil(k(v-1)/d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def rat_ballot_dp(L,k,d,w0):
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > t*d:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

def det_bareiss(M):
    n=len(M); A=[row[:] for row in M]; sign=1; prev=1
    for i in range(n-1):
        if A[i][i]==0:
            for r in range(i+1,n):
                if A[r][i]!=0: A[i],A[r]=A[r],A[i]; sign=-sign; break
            else: return 0
        for r in range(i+1,n):
            for c in range(i+1,n):
                A[r][c]=(A[r][c]*A[i][i]-A[r][i]*A[i][c])//prev
        prev=A[i][i]
        for r in range(i+1,n): A[r][i]=0
    return sign*A[n-1][n-1]

def Cdet(E,m,L):
    """1-based formula det[binom(E_j-j+1,i-j+1)] as 0-based M[i-1][j-1]."""
    E=list(E)+[L]*(m-len(E))
    M=[]
    for i in range(1,m+1):
        row=[]
        for j in range(1,m+1):
            a=E[j-1]-j+1; b=i-j+1
            row.append(comb(a,b) if (a>=b>=0) else 0)
        M.append(row)
    return det_bareiss(M)

def subset_brute(L,E,m):
    E=list(E)+[L]*(m-len(E))
    cnt=0
    for us in itertools.combinations(range(1,L+1),m):
        if all(us[j-1]<=E[j-1] for j in range(1,m+1)): cnt+=1
    return cnt

def sigma_dp(glist):
    """cfe_homogenize sigma DP -- returns total count."""
    f={0:1}
    for gv in glist:
        if not f: return 0
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]: nf[sp]=suff[lo]
        f=nf
    return sum(f.values())

def sigma_count(k,d,L,m):
    E=deadlines(k,d,L,m)
    g=[E[v]-E[v-1] for v in range(1,m)]   # E[2]-E[1],...,E[m]-E[m-1]  (0-based E[v]=E_{v+1})
    # careful: deadlines() returns E_1..E_m as list indices 0..m-1
    # gap between consecutive: E[j+1]-E[j] for j=0..m-2 -> m-1 gaps
    return sigma_dp(g), E

print("=== 1. determinant vs ballot DP on records (small) ===")
RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147)]
allok=True
for k,d in RECS:
    for s in [3,4,5,8]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        E=deadlines(k,d,L,m)
        dv=Cdet(E,m,L)
        ok=(dv==C)
        if not ok: allok=False
        # also test sigma DP equals C
        sc,_=sigma_count(k,d,L,m)
        sok=(sc==C)
        if not sok: allok=False
        print(f"(k,d)=({k},{d}) s={s:2d} L={L:3d} m={m:3d} C={C} det={dv} {'OK' if ok else 'FAIL'} sigma={sc} {'OK' if sok else 'FAIL'}")
print("ALL OK" if allok else "FAILURES PRESENT")

print("\n=== 2. random deadline sequences: det formula ===")
random.seed(0)
fails=0; tests=0
for _ in range(400):
    m=random.randint(1,5); L=random.randint(m,m+8)
    E=[]
    for j in range(1,m+1):
        lo=j
        base=E[-1] if E else j-1+random.randint(1,3)
        hi=min(L, base+random.randint(0,3))
        hi=max(hi,lo)
        E.append(random.randint(lo,hi))
    for j in range(1,m): E[j]=max(E[j],E[j-1])
    b=subset_brute(L,E,m); d=Cdet(E,m,L); tests+=1
    if b!=d:
        fails+=1
        print("FAIL",L,E,m,"brute",b,"det",d)
print(f"{tests} random tests, {fails} failures")

print("\n=== 3. matrix structure: is M lower-Hessenberg? ===")
# check zeros above first superdiagonal for a record case
k,d,s=233,147,5
L=k-1-s; m=d-2
E=deadlines(k,d,L,m)
M=[]
for i in range(1,m+1):
    row=[]
    for j in range(1,m+1):
        a=E[j-1]-j+1; b=i-j+1
        row.append(comb(a,b) if (a>=b>=0) else 0)
    M.append(row)
# check M[i][j]==0 for i<j-1  (0-based i,j -> 1-based i+1,j+1; nonzero needs i+1>=j+1-1 => i>=j-1)
bad=0
for i in range(m):
    for j in range(m):
        if i < j-1 and M[i][j]!=0:
            bad+=1
print(f"entries above superdiagonal nonzero: {bad} (expect 0)")
# bandwidth: for each column j, highest row i with nonzero
print("col j: E_j, a_j=E_j-j+1, rows i with M!=0 (1-based range)")
for j in [1,2,3,m//4,m//2,3*m//4,m-1,m]:
    Ej=E[j-1]; aj=Ej-j+1
    rows=[i for i in range(1,m+1) if M[i-1][j-1]!=0]
    print(f"  j={j:4d} E_j={Ej:4d} a_j={aj:4d} nonzero rows {rows[0]}..{rows[-1]} count={len(rows)}")
