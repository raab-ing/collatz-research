import math
# Size-separation induction: SB(N,B)=0 if max_p T^B(p) < min DefS_{N-B}
# max T^B(p) <= 2^{B + theta*hmax(B)}, hmax(B) ~ 1.8*sqrt(B), theta=log2(3)=1.585
# min DefS_s ~ 2^{c*sqrt(s)}, c~1.44 (defective min_r, same law by beta_D=beta)
# Separation: B + theta*1.8*sqrt(B) < c*sqrt(N-B)  =>  min_r(N) > 2^B
th=math.log2(3); c=1.44; ch=1.8
def hmax(B): return ch*math.sqrt(B)
def lhs(B): return B + th*hmax(B)          # log2 max T^B(p)
def sep_holds(N,B): return lhs(B) < c*math.sqrt(N-B)
# For each N find max B with separation -> predicted lower bound exponent B(N)
for N in [400,500,550,600,700,800,1000,1500,2000,5000,10000]:
    best=0
    for B in range(5,int(0.45*N)):
        if sep_holds(N,B): best=B
    print(f"N={N:6d}  B(N)={best:4d}  bound=2^{best}  log2(min_r)~{c*math.sqrt(N):.1f}  poly14={14*math.log2(N):.0f}")
