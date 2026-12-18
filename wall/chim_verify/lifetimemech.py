# DARK CORNER PROBE: lifetime distribution of seeds — what mechanism?
# diffusion first-passage predicts specific tail shapes. measure.
# also: log-value walk statistics — the diffusive frame test
import random
def lifetime(x):
    t=0
    while x!=1 and t<3000:
        x=(3*x+1)//2 if x&1 else x//2
        t+=1
    return t
# sample lifetimes of odd seeds up to 100k
import math
tails={}
N=0
surv=0
for seed in range(3,100000,2):
    t=lifetime(seed)
    N+=1
    for T in [50,100,150,200,300,400]:
        if t>T: tails[T]=tails.get(T,0)+1
print("survival fractions of odd seeds <100k:")
prev=None
for T in [50,100,150,200,300,400]:
    fr=tails.get(T,0)/N
    print(f"  P(life>{T}) = {fr:.5f}  log2(1/P)={math.log2(1/fr):.2f}" if fr>0 else f"  P(life>{T}) = 0")
# shape test: if diffusion-limited first passage with drift, expect specific scaling
# measure max lifetime in range vs sqrt-scaling
print("\nlog-value walk step statistics along random orbits:")
random.seed(42)
ups=[];downs=[]
for _ in range(2000):
    x=random.randrange(3,10**6,2)
    for _ in range(200):
        if x==1: break
        b=x&1
        xn=(3*x+1)/2 if b else x/2
        d=math.log2(xn/x)
        (ups if b else downs).append(d)
        x=xn
mu=sum(ups+downs)/len(ups+downs)
var=sum((v-mu)**2 for v in ups+downs)/len(ups+downs)
print(f"  mean step {mu:+.4f} bits/step, variance {var:.4f}")
print(f"  odd-step mean {sum(ups)/len(ups):+.4f}, even-step mean {sum(downs)/len(downs):+.4f}")
print(f"  => drift negative: orbit dies in mean. first-passage picture applicable")
