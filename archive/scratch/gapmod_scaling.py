"""Extremal scaling of min D(w) across lengths + CRT identity check.
danger iff exists first-crossing word with D(w) in [1, c k] (d=D exactly when d<Delta).
normalized min prediction (uniform): Delta/M, M = #words.
"""
import math, sys
sys.setrecursionlimit(100000)
gamma = math.log(2)/math.log(3)

def enum_fc(k):
    q_target = int(math.floor(k*gamma))
    out=[]
    w=[0]*k
    def rec(t,W):
        if t==k:
            if W==q_target and 3**q_target < 2**k: out.append(tuple(w))
            return
        for b in (0,1):
            w[t]=b; W2=W+b; t2=t+1
            if t2<k:
                if pow(3,W2)>=pow(2,t2) and W2+(k-t2)>=q_target and W2<=q_target:
                    rec(t2,W2)
            else:
                rec(t2,W2)
        w[t]=0
    rec(0,0)
    return out,q_target

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * 3**(q-l)
    return total,q

def S_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * pow(3,-l) if False else 0
    return 0  # placeholder; use integer form below

print('len  M(words)   Delta      Delta/2^k   minD     unifMin(Delta/M)  minD/unifMin  minD/k   record?')
lows = {5,8,27,46,65,149}
for k in list(range(5,21)) + [27]:
    words,q = enum_fc(k)
    if not words: continue
    Delta = 2**k - 3**q
    if Delta<=0: continue
    inv2k = pow(2,-k,Delta)
    M = len(words)
    minD = None; cnt_win = 0
    # CRT identity check on first word: D ≡ S mod Delta, S = sum 2^{t_l} 3^{-l} as INTEGER modular sum
    for w in words:
        P,_=P_word(w)
        D=(inv2k*P)%Delta
        if minD is None or D<minD: minD=D
        if 0 < D <= k: cnt_win+=1
    # CRT check on one word
    w0=words[0]
    qq=sum(w0)
    S=0;l=0
    for t in range(k):
        if w0[t]==1:
            l+=1
            S=(S + pow(2,t,Delta)*pow(pow(3,l,Delta),Delta-2,Delta))%Delta  # 3^{-l} mod Delta
    P0,_=P_word(w0)
    D0=(inv2k*P0)%Delta
    crt_ok = (S - D0)%Delta==0 if qq>0 else None
    unif = Delta/M
    tag = 'LOWREC' if k in lows else ''
    print(f'{k:3d} {M:9d} {Delta:11d} {Delta/2**k:9.5f}  {minD:8d} {unif:12.1f}  {minD/unif:9.3f}  {minD/k:8.2f}  {tag}  win={cnt_win} crt={crt_ok}')
