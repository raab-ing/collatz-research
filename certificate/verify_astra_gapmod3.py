"""Correct test: first-crossing realizers. displacement bound d=O(k), cyclic relation eq(27)."""
import math
from math import gcd
gamma=math.log(2)/math.log(3)

def realize(n, k):
    ws=[]; x=n
    for t in range(k):
        b=x&1; ws.append(b); x=(3*x+1)//2 if b else x//2
    return ws,x

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * 3**(q-l)
    return total,q

def first_crossing(n, k):
    """does seed n first-cross exactly at step k? (W_j >= j gamma for j<k, deficient at k)"""
    w,xk = realize(n,k)
    W=0
    for t in range(k-1):
        W+=w[t]
        if W < (t+1)*gamma: return None  # crossed earlier
    W+=w[k-1]
    q=W
    if 3**q < 2**k:  # deficient at k: crossing
        return w,xk,q
    return None

print('--- displacement bound on first-crossing realizers (k=27 record) ---')
k=27
found=0; maxd=0; maxratio=0.0
for n in range(3, 200000, 2):
    r = first_crossing(n,k)
    if r:
        w,xk,q = r
        d = xk - n
        Delta = 2**k - 3**q
        P,_ = P_word(w)
        # verify eq23 too
        ok = (P == Delta*n + 2**k*d)
        found+=1
        if d>=0:
            maxd=max(maxd,d); maxratio=max(maxratio,d/k)
        if found<=5:
            print(f'  n={n}: q={q} d={d} eq23={ok} d/k={d/k:.2f}')
print(f'  total first-crossing realizers found: {found}, max d (non-descenders) = {maxd}, max d/k = {maxratio:.2f}')
print(f'  (bound prediction: d < ~k = {k})')

print()
print('--- cyclic relation eq(27) on a first-crossing word ---')
def rot(w): return w[1:]+w[:1]
for n0 in [41, 67, 109]:
    r = first_crossing(n0, 27)
    if not r: continue
    w,xk,q = r
    Delta = 2**27 - 3**q
    if gcd(2,Delta)!=1: print(f'  n={n0}: Delta even?! skip'); continue
    inv2k = pow(2,-27,Delta)
    P,_=P_word(w)
    D=(inv2k*P)%Delta
    wr=rot(w); b=w[0]
    Pr,qr=P_word(wr)
    # note: rotation changes q? no - same number of ones. but positions shift; P_word handles
    Dr=(inv2k*Pr)%Delta
    inv2=(Delta+1)//2
    pred=(pow(3,b,Delta)*inv2*D)%Delta
    print(f'  n={n0}: b={b} D={D} D(rot)={Dr} pred={pred} eq27={Dr==pred}')
