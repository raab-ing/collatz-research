import math
# CORRECTED induction: hypothesis min_r^def(s) > 2^{c*sqrt(s)} (TRUE rate c~1.44)
# proves min_r(N) > 2^{alpha*sqrt(N)} for any alpha < c, via separation
# B + theta*hmax(B) < c*sqrt(N-B),  B = alpha*sqrt(N)
# hmax(B) ~ 1.3*sqrt(B) (DP-confirmed); theta=log2(3)
th=math.log2(3.0); c=1.44
def hmax(B): return 1.3*math.sqrt(B)
def sep_margin(N,B): return c*math.sqrt(N-B) - (B + th*hmax(B))
# For given N, max alpha such that separation holds with B=alpha*sqrt(N)
for N in [700,1000,2000,5000,10000,100000,1000000]:
    sqN=math.sqrt(N); best_a=0
    for ai in range(50,160):
        a=ai/100.0
        B=a*sqN
        if B<3 or N-B<3: continue
        if sep_margin(N,B)>0: best_a=a
    print(f"N={N:8d} sqrtN={sqN:7.1f} max alpha={best_a:.2f} -> min_r>2^({best_a:.2f}*sqrtN)={best_a*sqN:.0f} bits")
# also: for the induction STEP we need min DefS_{N-B} > 2^{B+theta*hmax(B)}
# min DefS_{N-B} ~ 2^{c*sqrt(N-B)} (true rate) -- check the ACTUAL margin at B=alpha sqrt N
print("\n--- direct separation check: max T^B=2^{B+theta*hmax} vs floor 2^{c sqrt(N-B)} ---")
for N in [1000,10000,100000,10**6,10**7]:
    sqN=math.sqrt(N)
    for a in [1.0,1.2,1.3,1.4]:
        B=a*sqN; m=sep_margin(N,B)
        print(f"  N={N:.0e} alpha={a}: B={B:.0f} margin={m:.1f} bits {'OK' if m>0 else 'FAIL'}")
