"""Document the cycle-lemma counterexample and verify Raney sum=1 case."""
from itertools import permutations
from math import comb

def pos_shifts(seq):
    """count cyclic shifts of seq with all partial sums >0"""
    n=len(seq); cnt=0
    for i in range(n):
        s=0; ok=True
        for j in range(n):
            s+=seq[(i+j)%n]
            if s<=0: ok=False;break
        if ok: cnt+=1
    return cnt

def pos_arrangements(multiset):
    """count distinct arrangements with all partial sums >0"""
    seen=set(); cnt=0
    for p in set(permutations(multiset)):
        s=0;ok=True
        for x in p:
            s+=x
            if s<=0: ok=False;break
        if ok: cnt+=1
    return cnt

# counterexample: multiset {+2,+2,-1,-1}, n=4, S=2, N=6
ms=[2,2,-1,-1]
print("multiset {+2,+2,-1,-1}: S=2, N=",comb(4,2))
print(" positive arrangements:", pos_arrangements(ms), " (S/n)*N =", 2/4*6)
# per-arrangement positive cyclic shifts
for p in sorted(set(permutations(ms))):
    print("   ",p," pos_shifts:",pos_shifts(list(p)))

# Raney sum=1 sanity: multiset {+3,-1,-1}: S=1,N=3 -> predict (1/3)*3=1
ms2=[3,-1,-1]
print("multiset {+3,-1,-1}: S=1, positive arrangements:",pos_arrangements(ms2))
# {+2,+1,-1,-1}: S=1,N=12 -> predict 1/4*12=3
ms3=[2,1,-1,-1]
print("multiset {+2,+1,-1,-1}: S=1, positive arrangements:",pos_arrangements(ms3),"predict",12//4)
# our T-step multiset small analog: {-17,+10} scaled? use {-3,+2}: p=3,q=2
# multiset {+2 x u, -3 x v} sum=2u-3v>0
for (u,v) in [(2,1),(3,1),(3,2),(4,2),(5,3)]:
    ms4=[2]*u+[-3]*v
    S=sum(ms4); n=len(ms4)
    pa=pos_arrangements(ms4)
    pred=Fraction(S,n)*comb(n,u) if S%n==0 else Fraction(S,n)*comb(n,u)
    print(f"steps {{+2x{u},-3x{v}}}: S={S} n={n} N={comb(n,u)} pos_arr={pa} (S/n)N={float(pred):.3f} {'MATCH' if pa==pred else 'NO'}")
