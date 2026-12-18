import math
# The induction proves min_r(N) > 2^{g(N)} where g satisfies:
#   g(N) = max{ B : g(N-B) > B + theta*hmax(B) }   (separation at level N)
# with hmax(B)~1.3*sqrt(B), theta=log2(3).
# Base: g(s)=BIG for s<s0 (assume verified). Compute g(N) growth.
th=math.log2(3.0)
def hmax(B): return 1.3*math.sqrt(B)
NMAX=2000000
# g array; for N<=s0 set g=+inf (base verified). For N>s0 compute.
s0=800
g=[0.0]*(NMAX+1)
for s in range(s0+1): g[s]=1e18  # base: assume min_r>2^{huge} verified below s0
# for N>s0: find max B in [1,N-s0] with g[N-B] > B+theta*hmax(B)
# B can't exceed N-s0 (need N-B>=s0 in base/inductive range)
for N in range(s0+1,NMAX+1):
    best=0
    # B range: separation needs N-B>=s0 -> B<=N-s0; also B+theta*hmax < g[N-B]
    # scan B from large to small; g decreasing in N so g[N-B] max at small B... 
    # actually g[N-B] for B small -> N-B~N -> g~g(N) unknown yet (computing forward)
    # PROBLEM: g[N] depends on g[N-B] for B>=1 -> N-B<N -> already computed. Good.
    # To maximize B, want g[N-B] large -> N-B small -> but B<=N-s0.
    # scan B
    lo,hi=1,N-s0
    # binary search won't work (not monotone in B necessarily) -> scan coarse then refine
    for B in range(1,N-s0+1):
        if g[N-B] > B + th*hmax(B):
            best=B
    g[N]=best
# print g(N)/sqrt(N), g(N) at milestones
for N in [s0+1,1000,2000,5000,10000,20000,50000,100000,200000,500000,1000000,2000000]:
    print(f"N={N:8d} g={g[N]:8.1f} g/sqrtN={g[N]/math.sqrt(N):.4f} g/N^0.4={g[N]/N**0.4:.3f} log2bound={g[N]:.0f}")
