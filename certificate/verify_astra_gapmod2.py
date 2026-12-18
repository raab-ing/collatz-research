"""Verify gap-modulus consequences with correct 0-indexed positions."""
from math import gcd

def orbit_parity(n, k):
    ws=[]; x=n
    for t in range(k):
        b=x&1; ws.append(b); x=(3*x+1)//2 if b else x//2
    return ws,x

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1:
            l+=1; total += 2**t * 3**(q-l)
    return total, q

print('--- eq(23): P = Delta n + 2^k d ---')
for (n,k) in [(27,10),(7,5),(100,12)]:
    w,xk=orbit_parity(n,k); P,q=P_word(w); Delta=2**k-3**q; d=xk-n
    print(f'  n={n} k={k}: P={P} Delta*n+2^k*d={Delta*n+2**k*d} eq23={P==Delta*n+2**k*d}')

print('--- eq(24): d = [2^-k P]_Delta as least residue (when d < Delta) ---')
for (n,k) in [(27,10),(7,5),(100,12),(27,20)]:
    w,xk=orbit_parity(n,k); P,q=P_word(w); Delta=2**k-3**q; d=xk-n
    if Delta<=0: print(f'  n={n} k={k}: coeff >=1 (Delta<0), skip'); continue
    inv=pow(2,-k,Delta) if gcd(2,Delta)==1 else None
    d0=(inv*P)%Delta
    print(f'  n={n} k={k}: d={d}, d0 residue={d0}, congruent mod Delta: {(d-d0)%Delta==0}, equal when small: {d==d0}')

print('--- eq(27): cyclic shift D(rho w) = 3^b/2 D(w) mod Delta ---')
def rot(w): return w[1:]+w[:1]
for (n,k) in [(27,10),(31,9)]:
    w,xk=orbit_parity(n,k); P,q=P_word(w); Delta=2**k-3**q
    if Delta<=0 or gcd(2,Delta)!=1: print(f'  n={n}: skip'); continue
    inv2k=pow(2,-k,Delta)
    D=(inv2k*P)%Delta
    wr=rot(w); b=w[0]
    Pr,qr=P_word(wr)
    Dr=(inv2k*Pr)%Delta
    # prediction: D(rho w) = 3^b * 2^-1 * D(w) mod Delta
    inv2=(Delta+1)//2  # since Delta odd
    pred=(pow(3,b,Delta)*inv2*D)%Delta
    print(f'  n={n} k={k}: D={D}, D(rot)={Dr}, pred={pred}, eq27={Dr==pred}')

print('--- displacement bound: cone condition => d < q/3 ? (test on cone survivors) ---')
# test: seeds surviving k steps non-crossing, measure d = xk - n vs q/3
import math
gamma=math.log(2)/math.log(3)
viol=0; tested=0; maxratio=0.0
for n in range(3,3000,2):
    w,xk=orbit_parity(n,30); q=sum(w)
    # cone check: never crossing in 30 steps
    W=0; cone=True
    for t in range(30):
        W+=w[t]
        if W < (t+1)*gamma: cone=False; break
    if cone:
        tested+=1; d=xk-n
        if q>0: maxratio=max(maxratio, d/(q/3))
        if d >= q/3: viol+=1
print(f'  cone survivors tested={tested}, violations of d<q/3: {viol}, max d/(q/3) = {maxratio:.3f}')
