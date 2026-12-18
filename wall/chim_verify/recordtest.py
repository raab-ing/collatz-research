# DECISIVE: do record holders have extreme initial-bit density deviations?
def profile(seed, W=20):
    x=seed; odds=[]
    xx=x
    for _ in range(W):
        if xx==1: break
        b=xx&1; odds.append(b)
        xx=(3*xx+1)//2 if b else xx//2
    return sum(odds), len(odds)
def lifetime(x):
    t=0
    while x!=1 and t<3000:
        x=(3*x+1)//2 if x&1 else x//2; t+=1
    return t
import math
print("seed          life   odds/20   density  binomial-rarity (log2 of 1/frac of seeds this extreme in shell)")
for seed in [27,97,703,1695,270271,837799, 63728127%2**20, 898696369947]:
    o,n=profile(seed)
    lt=lifetime(seed)
    # rarity: fraction of length-20 windows with this many odds — binomial tail
    from math import comb
    if n==20:
        tail=sum(comb(20,j) for j in range(o,21))/2**20
        print(f"{seed:<14}{lt:<7}{o}/{n}     {o/n:.2f}     {-math.log2(tail):.1f} bits (rare beyond 1 in 2^{{-math.log2(tail):.0f}})")
    else:
        print(f"{seed:<14}{lt:<7}{o}/{n}     {o/n:.2f}")
# comparison: the pool-max seed 837799 vs random seeds in same shell
print("\n837799 density 0.xx? compare with shell-typical 0.5: theory says record holders should be extreme")
