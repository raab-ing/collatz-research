import math, random
def factorize(n):
    f={}
    d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def radical(n):
    r=1
    for p in factorize(n): r*=p
    return r
def smoothness(n):
    f=factorize(n)
    return max(f) if f else 1
records=[(27,58),(703,80),(270271,163),(898696369947,549),(35655,134),(45127,128),(60975,126),(288615,152),(837799,0),(63728127,0)]
print("record seeds: factorization, radical, log-radical ratio, largest prime factor")
for m,tau in records:
    f=factorize(m); r=radical(m); sm=smoothness(m)
    print(f"  {m:13d} tau~{tau:3d}: rad={r:13d} log2rad/log2m={math.log2(r)/math.log2(m):.3f} lpf={sm} factors={f}")
# baseline: random odd numbers same size
random.seed(1)
print("\nrandom odd baseline:")
for bits in [5,10,18,30,40]:
    vals=[]
    for _ in range(200):
        n=random.randint(2**(bits-1),2**bits)|1
        vals.append(math.log2(radical(n))/math.log2(n))
    print(f"  {bits}-bit odds: mean log2rad/log2n={sum(vals)/len(vals):.3f} min={min(vals):.3f}")
# are records often divisible by 3?
div3=sum(1 for m,_ in records if m%3==0)
print(f"\nrecords divisible by 3: {div3}/{len(records)}")
# survey: longest survivors up to 1e6 — divisibility by 3 frequency vs baseline
import subprocess
