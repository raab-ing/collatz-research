"""Rotation-orbit structure test: within necklaces, where does the canonical
(first-crossing) rotation's D sit among its orbit's D values?
Also: does multiplying structure force any additive bias? k=27 exhaustive."""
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

k=27
words,q = enum_fc(k)
Delta=2**k-3**q
inv2k=pow(2,-k,Delta)

import random
random.seed(0)
sample = random.sample(words, 2000)

print('--- within-necklace orbit structure (2000 necklaces) ---')
# for each canonical word: compute D of all k rotations, find rank of canonical D among them
# if canonical is typical: rank uniform in [0,k)
rank_sum=0; rank_sq=0; cnt=0
orbit_min_wins = 0
canon_is_min = 0
spread_stats=[]
for w in sample:
    rots=[w[i:]+w[:i] for i in range(k)]
    ds=[]
    for rw in rots:
        P,_=P_word(rw)
        ds.append((inv2k*P)%Delta)
    # canonical is rotation 0
    dc = ds[0]
    # normalize by Delta
    fnorm = [x/Delta for x in ds]
    rank = sorted(fnorm).index(dc/Delta)
    rank_sum += rank; cnt += 1
    if rank == 0: canon_is_min += 1
    # orbit spread: min and max gap — is orbit covering ring?
    spread_stats.append((min(fnorm), max(fnorm)))
print(f'  mean rank of canonical D among k={k} orbit values: {rank_sum/cnt:.2f} (uniform mean {(k-1)/2})')
print(f'  canonical is orbit MINIMUM in {canon_is_min}/{cnt} (uniform prediction {cnt/k:.1f})')
print(f'  orbit min/max fractional positions, avg: ({sum(s[0] for s in spread_stats)/cnt:.4f}, {sum(s[1] for s in spread_stats)/cnt:.4f})')
print('  => if orbit values spread the ring, min over rotations ~ 1/k typically, so SOME rotation is usually small;')
print('     but danger needs the CANONICAL one small.')

# KEY test: distribution of orbit-minimum vs canonical minimum across necklaces
# if canonical D is uniform independent of orbit, no leverage. measure correlation:
# pearson between dc/Delta and orbit mean
import statistics
xs=[]; ys=[]
for w in sample[:500]:
    rots=[w[i:]+w[:i] for i in range(k)]
    ds=[]
    for rw in rots:
        P,_=P_word(rw)
        ds.append((inv2k*P)%Delta)
    fnorm=[x/Delta for x in ds]
    xs.append(fnorm[0]); ys.append(sum(fnorm)/len(fnorm))
mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
cov=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/len(xs)
sx=math.sqrt(sum((x-mx)**2 for x in xs)/len(xs)); sy=math.sqrt(sum((y-my)**2 for y in ys)/len(ys))
print(f'  correlation canonical-D vs orbit-mean-D: {cov/(sx*sy) if sx*sy else 0:.4f} (0 = independent)')
