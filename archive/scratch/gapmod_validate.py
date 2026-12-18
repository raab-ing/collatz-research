"""DECISIVE: reconstruct seeds from small-D words via n=(P-2^k d0)/Delta and check
they genuinely are paradoxical (crossing-non-descent) realizers of their words."""
import math, sys
sys.setrecursionlimit(100000)
gamma = math.log(2)/math.log(3)

def enum_fc(k):
    q_target = int(math.floor(k*gamma))
    out=[]; w=[0]*k
    def rec(t,W):
        if t==k:
            if W==q_target and 3**q_target < 2**k: out.append(tuple(w))
            return
        for b in (0,1):
            w[t]=b; W2=W+b; t2=t+1
            if t2<k:
                if pow(3,W2)>=pow(2,t2) and W2+(k-t2)>=q_target and W2<=q_target: rec(t2,W2)
            else: rec(t2,W2)
        w[t]=0
    rec(0,0)
    return out,q_target

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * 3**(q-l)
    return total,q

def realize(n,k):
    ws=[];x=n
    for t in range(k):
        b=x&1;ws.append(b);x=(3*x+1)//2 if b else x//2
    return ws,x

print('--- reconstruct seeds from D<=k words at k=5..20 ---')
for k in range(5,21):
    words,q = enum_fc(k)
    if not words: continue
    Delta=2**k-3**q
    inv2k=pow(2,-k,Delta)
    for w in words:
        P,_=P_word(w)
        d0=(inv2k*P)%Delta
        if 0 < d0 <= k and 2**k*d0 < P:
            num = P - 2**k*d0
            if num % Delta != 0: print(f'  k={k}: NONINTEGER seed?!'); continue
            n = num//Delta
            if n <= 0: print(f'  k={k}: n<=0'); continue
            wn, xk = realize(n,k)
            match = tuple(wn)==w
            d_actual = xk - n
            print(f'  k={k}: reconstructed n={n}, word matches: {match}, T^k(n)-n = {d_actual} (claimed d0={d0}), non-descending at crossing: {d_actual>=0}')
