"""Test kappa_z variants against exact z recurrence on small L."""
import math, numpy as np
from math import comb
import importlib.util
spec=importlib.util.spec_from_file_location('kz','scratch/routeA_kappaz.py'); kz=importlib.util.module_from_spec(spec); spec.loader.exec_module(kz)
RHO=kz.RHO; MU=kz.MU; afun=kz.afun
Z=kz.build_z(30)

def fseg_variant(k,yprime,mode):
    f=[[0j]*(k+1) for _ in range(k+1)]
    f[0][0]=1.0+0.0j
    for t in range(1,k+1):
        for u in range(0,t+1):
            val=0j
            if u<=t-1 and f[t-1][u]!=0:
                if mode=='src':   a=afun(yprime+u-(t-1)*RHO)
                elif mode=='tgt': a=afun(yprime+u-t*RHO)
                elif mode=='none': a=1.0+0j
                val+=f[t-1][u]*a
            if u-1>=0 and f[t-1][u-1]!=0:
                if mode=='src':   a=afun(yprime+(u-1)-(t-1)*RHO)
                elif mode=='tgt': a=afun(yprime+u-t*RHO)
                elif mode=='none': a=1.0+0j
                val+=f[t-1][u-1]*a
            f[t][u]=val
    return f[k]

def check(mode,Lmax=30):
    maxerr=0.0
    for L in range(2,Lmax+1):
        for w,zlw in Z[L].items():
            lhs=L*zlw; rhs=0j
            for k in range(1,L+1):
                bk0=math.ceil(k*RHO-1e-12)
                for b in range(bk0,k+1):
                    wp=w-b
                    if wp<0: continue
                    if L-k==0:
                        if wp!=0: continue
                        zprev=1.0+0.0j
                    else:
                        zprev=Z[L-k].get(wp,0j)
                        if zprev==0: continue
                    yprime=wp-(L-k)*RHO
                    fk=fseg_variant(k,yprime,mode)
                    if b<len(fk): rhs+=fk[b]*(MU**-k)*zprev
            err=abs(lhs-rhs)
            if err>maxerr: maxerr=err
    return maxerr

for mode in ['src','tgt','none']:
    print(mode,'maxerr=',check(mode))
