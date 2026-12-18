"""erg_Mshape.py — describe M(phi) = phase-conditional mean of mu_v."""
import math
import numpy as np

ALPHA=math.log(3)/math.log(2)
m=400000
mu=np.load(f"mu_sturm_{m}_3.npy")
vv=np.arange(1,m+1); muv=mu[1:m+1]
ph=(ALPHA*(vv-1))%1.0
NB=200
edges=np.linspace(0,1,NB+1); ind=np.digitize(ph,edges)-1
M=np.full(NB,np.nan)
for b in range(NB):
    mask=ind==b
    if mask.sum()>10: M[b]=muv[mask].mean()
# print M vs phase compactly
print("phi_center : M(phi)   [200 bins]")
for b in range(NB):
    c=(edges[b]+edges[b+1])/2
    if b%2==0:
        print(f"{c:.3f} {M[b]:.4f}", end="   ")
    if b%10==9: print()
print()
# find jump locations: large |M[b+1]-M[b]|
dM=np.abs(np.diff(M))
jumps=np.argsort(dM)[-15:]
print("largest jumps at phi ~", sorted([(round((edges[j]+edges[j+1])/2,3), round(M[j+1]-M[j],3)) for j in jumps]))
# compare jump phases to alpha-related constants
print(f"alpha-1={ALPHA-1:.4f} 2-alpha={2-ALPHA:.4f} frac(alpha)={ALPHA%1:.4f} frac(-2alpha)={(-2*ALPHA)%1:.4f}")
# M range
print(f"M range [{np.nanmin(M):.4f},{np.nanmax(M):.4f}] mean={np.nanmean(M):.4f}")
