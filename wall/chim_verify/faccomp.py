import math
def T(v): return (3*v+1)//2 if v&1 else v//2
gam=math.log(2)/math.log(3)
def parity_word(m, steps):
    w=[]; v=m
    for t in range(steps):
        w.append(v&1); v=T(v)
    return w
def fac_complexity(w, nmax):
    # number of distinct length-n factors for n=1..nmax
    res={}
    L=len(w)
    for n in range(1, min(nmax, L)+1):
        s=set()
        for i in range(L-n+1):
            s.add(tuple(w[i:i+n]))
        res[n]=len(s)
    return res
def sturm_word(N):
    return [int(math.floor((t+1)*gam+1e-9))-int(math.floor(t*gam+1e-9)) for t in range(N)]
import random
random.seed(42)

seeds = {27:'record tau=58', 703:'record tau=80', 270271:'record tau=163',
         898696369947:'minr(547) record'}
# compute tau-capped words: use tau steps
def tau(m, cap=2000):
    v=m; W=0
    for t in range(1,cap+1):
        W+=v&1; v=T(v)
        if W < int(gam*t+1e-9)+1: return t-1
    return cap

for m,label in seeds.items():
    tt=tau(m)
    w=parity_word(m, tt)
    fc=fac_complexity(w, 18)
    print(f"seed {m} ({label}): tau={tt} len={len(w)}")
    print("  n: P(n)  vs 2^n ratio, vs n+1")
    for n in [1,2,3,4,5,6,8,10,12,14,16,18]:
        if n in fc:
            print(f"  n={n:2d}: P={fc[n]:5d}  P/2^n={fc[n]/2**n:.4f}  P/(n+1)={fc[n]/(n+1):8.1f}")
# baselines
sw=sturm_word(600)
fc=fac_complexity(sw, 18)
print("STURMIAN slope gamma len 600:")
for n in [1,2,3,4,5,6,8,10,12,14,16,18]:
    print(f"  n={n:2d}: P={fc[n]:5d}  (n+1={n+1})")
rw=[random.randint(0,1) for _ in range(600)]
fc=fac_complexity(rw, 18)
print("RANDOM BITS len 600:")
for n in [2,4,6,8,10]:
    print(f"  n={n:2d}: P={fc[n]:5d}  P/2^n={fc[n]/2**n:.4f}")
