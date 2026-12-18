"""cfe_det_general.py — verify det[binom(E_j-j+1,i-j+1)] = #{u_j<=E_j}
on RANDOM deadline sequences (not just record deadlines).
"""
import random, itertools
from math import comb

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
    E=list(E)+[L]*(m-len(E))  # pad
    M=[]
    for i in range(1,m+1):
        row=[]
        for j in range(1,m+1):
            a=E[j-1]-j+1; b=i-j+1
            row.append(comb(a,b) if (a>=b>=0) else 0)
        M.append(row)
    return det_bareiss(M)

def brute(L,E,m):
    E=list(E)+[L]*(m-len(E))
    cnt=0
    for us in itertools.combinations(range(1,L+1),m):
        if all(us[j-1]<=E[j-1] for j in range(1,m+1)): cnt+=1
    return cnt

random.seed(0)
fails=0; tests=0
for _ in range(300):
    m=random.randint(1,5); L=random.randint(m,m+8)
    # random nondecreasing E with E_j>=j (feasible) and <=L+something
    E=[]
    prev=j0=1
    for j in range(1,m+1):
        lo=j; 
        base=E[-1] if E else j-1+random.randint(1,3)
        hi=min(L, base+random.randint(0,3))
        hi=max(hi,lo)
        E.append(random.randint(lo,hi))
    # ensure nondecreasing
    for j in range(1,m): E[j]=max(E[j],E[j-1])
    b=brute(L,E,m); d=Cdet(E,m,L); tests+=1
    if b!=d:
        fails+=1
        print("FAIL",L,E,m,"brute",b,"det",d)
print(f"{tests} random tests, {fails} failures")
