"""Validate gap-modulus detector against ACTUAL paradoxical seeds.
Find seeds whose first coefficient crossing at length k has non-negative displacement,
then check D(w) in [0, O(k)] and conversely."""
import math
gamma = math.log(2)/math.log(3)

def scan_paradoxical(nmax, kmax=200):
    """seeds n where at the FIRST crossing step k: T^k(n) >= n (non-descent at crossing)"""
    out=[]
    for n in range(3, nmax, 2):
        x=n; W=0
        for t in range(1, kmax+1):
            b=x&1; W+=b
            x=(3*x+1)//2 if b else x//2
            if 3**W < 2**t:  # crossing at step t
                if x >= n:
                    out.append((n,t,W,x-n))
                break
    return out

px = scan_paradoxical(30000)
print(f'paradoxical seeds below 30000: {len(px)}')
for (n,t,W,d) in px[:12]:
    print(f'  n={n}: first crossing k={t}, q={W}, displacement d=+{d}')

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * 3**(q-l)
    return total,q

print()
print('--- detector check: D(w) for these paradoxical words ---')
for (n,k,q,d) in px[:8]:
    # recompute word
    x=n; w=[]
    for t in range(k):
        b=x&1; w.append(b); x=(3*x+1)//2 if b else x//2
    Delta=2**k-3**q
    P,_=P_word(w)
    inv2k=pow(2,-k,Delta)
    D=(inv2k*P)%Delta
    # verify eq23 too
    eq23 = (P == Delta*n + 2**k*d)
    print(f'  n={n} k={k}: Delta={Delta}, D(w)={D}, actual d={d}, D==d? {D==d}, in-window[0,3k)? {D<3*k}, eq23={eq23}, Delta>>k? {Delta>10*k}')
