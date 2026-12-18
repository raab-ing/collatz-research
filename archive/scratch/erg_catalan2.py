"""erg_catalan2.py — inspect mu_v profile vs v for g=2."""
import numpy as np, math
mu = np.load("mu_g2_50000.npy")
m = len(mu)-1
print("v, mu_v, 2-mu_v, (2-mu_v)*v, (2-mu_v)*sqrt(v), (2-mu_v)*v^1.5")
for v in [1,2,3,5,10,20,50,100,200,500,1000,2000,5000,10000,20000,30000,40000,49999,50000]:
    d = 2-mu[v]
    print(f"v={v:6d} mu={mu[v]:.6f} 2-mu={d:.3e} *v={d*v:.4f} *sqrtv={d*math.sqrt(v):.4f} *v^1.5={d*v**1.5:.4f}")
# check if 2-mu_v ~ c/v: look at ratio (2-mu)*v over range
vs = np.arange(10, m+1)
d = 2-mu[10:m+1]
print("\n(2-mu_v)*v stats over v in [10,m]:")
print("  mean", np.mean(d*vs), "std", np.std(d*vs), "min", np.min(d*vs), "max", np.max(d*vs))
print("(2-mu_v)*v^1.5 mean", np.mean(d*vs**1.5))
print("(2-mu_v)*v^0.5 mean", np.mean(d*np.sqrt(vs)))
# log-log fit of d vs v over full range
x=np.log(vs.astype(float)); y=np.log(np.maximum(d,1e-15))
A=np.vstack([x,np.ones_like(x)]).T
sl,ic=np.linalg.lstsq(A,y,rcond=None)[0]
print(f"log-log slope d~v^{sl:.3f}")
