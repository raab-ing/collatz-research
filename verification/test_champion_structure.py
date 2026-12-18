# DECISIVE TEST: are small-realizer (champion) parity words STRUCTURED (low-complexity /
# near-periodic / near-Sturmian) or random? If structured -> crack mechanism via obstruction.
# If random -> crack is pure equidistribution.
import math, random
gamma = math.log(2)/math.log(3)  # log_3 2

def parity_word(n, steps):
    w=[]; x=n
    for _ in range(steps):
        w.append(x%2)
        x = (3*x+1)//2 if x%2 else x//2
    return w

def lincomp(s):  # Berlekamp-Massey over GF(2)
    n=len(s);C=[0]*n;B=[0]*n;C[0]=1;B[0]=1;L=0;m=1;b=1;N=0
    while N<n:
        d=s[N]
        for i in range(1,L+1): d^=(C[i]&s[N-i])
        if d==1:
            T=C[:]
            for i in range(n-m): C[i+m]^=B[i]
            if 2*L<=N: L=N+1-L;B=T;m=1
            else: m+=1
        else: m+=1
        N+=1
    return L

def odd_density(w): return sum(w)/len(w)

def maxbalance(w):
    # Sturmian balance defect: max over windows of |count1 fluctuation|. Low = balanced/structured.
    best=0
    for L in range(2,min(len(w),60)):
        cnts=[sum(w[i:i+L]) for i in range(len(w)-L+1)]
        if cnts: best=max(best,max(cnts)-min(cnts))
    return best

# champion seeds (record survivors) from STAR_MINR
champions = [898696369947, 122354060455, 270271, 1126015, 27, 703, 10087]
print("seed            steps  density  L/n    balance  verdict")
for seed in champions:
    steps=200
    w=parity_word(seed,steps)
    r=lincomp(w)/steps
    d=odd_density(w)
    bal=maxbalance(w)
    print(f"{seed:<15} {steps}   {d:.3f}   {r:.3f}  {bal}      ", "STRUCTURED" if r<0.35 else "random-like")
print()
# control: true random and true Sturmian (mechanical slope gamma)
random.seed(1)
rw=[random.randint(0,1) for _ in range(200)]
print(f"random control           density -  L/n={lincomp(rw)/200:.3f}  balance={maxbalance(rw)}")
sturm=[1 if math.floor((k+1)/ (1/gamma))!=math.floor(k/(1/gamma)) else 0 for k in range(200)]  # approx mechanical
# better: lower mechanical word slope gamma
def mech(n):
    return [ (math.floor((t+1)*gamma)-math.floor(t*gamma)) for t in range(n)]
mw=mech(200)
print(f"mechanical slope-gamma   density={odd_density(mw):.3f} L/n={lincomp(mw)/200:.3f}  balance={maxbalance(mw)}")
print()
print("INTERPRETATION:")
print(" champion density ~gamma(critical). If champion L/n ~0.5(random) => NO structure synthesis,")
print(" crack=pure equidistribution. If champion L/n LOW or balance LOW(Sturmian-like) => synthesis alive.")
