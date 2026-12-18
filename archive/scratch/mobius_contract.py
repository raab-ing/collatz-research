import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m)
mu=1.9318131; logLam=ALPHA*math.log(mu)

def run_pair(x):
    omx=1-x
    a=1.0+0j; b=0.37+0j
    d=np.empty(m); d[0]=abs(a-b)
    for v in range(1,m):
        gv_=g[v-1]; rv=r[v-1]
        al=-(x**gv_)/(omx*rv); be=1.0/(omx*rv)
        a=al*a+be; b=al*b+be
        d[v]=abs(a-b)
    return d

print('x    chi(x)   log10|d_v| @10k 50k 100k 200k 399k   slope(100k->399k)')
for x in [0.2,0.4,0.5,0.6,0.65,0.7,0.75,0.8,0.9]:
    d=run_pair(x)
    chi=ALPHA*math.log(abs(x))-math.log(abs(1-x))-logLam if x!=1 else float('nan')
    idx=[9999,49999,99999,199999,399998]
    lv=[math.log10(max(d[i],1e-300)) for i in idx]
    slope=(lv[4]-lv[2])/(399998-99999)*math.log(10)  # d(log d)/dv
    print(f'{x:4.2f} {chi:7.3f}  '+'  '.join(f'{v:8.1f}' for v in lv)+f'   slope={slope:.3f}')
