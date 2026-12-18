"""Exact-enumeration test of the marked-kernel identity eq(37):
    n K_n(x,y) = sum_{i+j<n} sum_{a,b} U^-_i(a) U^+_j(b) b_{n-i-j}(y-x+a-b)
Walk: increments {+2,-1} w.p. (1/3, 2/3), mean 0, integer lattice.
Killing: weak positivity (S_j >= 0). Ladder conventions: strict descending /
weak ascending. All arithmetic exact rational via Fraction."""
from fractions import Fraction as Fr
from itertools import product
import sys

P_UP = Fr(1,3)   # increment +2
P_DN = Fr(2,3)   # increment -1
NMAX = 12

def paths(n):
    """yield (increments list, positions list incl S_0=0) for all 2^n paths"""
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits:
            s+=x; pos.append(s)
        yield bits, pos

def prob(bits):
    return P_UP**sum(1 for x in bits if x==2) * P_DN**sum(1 for x in bits if x==-1)

# ---- first ladder epoch distributions, exact ----
# strict descending: first n>=1 with S_n < min(S_0..S_{n-1}); depth d = -S_n (>0, integer)
# weak ascending: first n>=1 with S_n >= max(S_0..S_{n-1}); height h = S_n (>=0)
def ladder_firsts(nmax):
    """returns dicts: fd[(n,depth)]=prob, fa[(n,height)]=prob for FIRST epochs at time<=nmax"""
    fd={}; fa={}
    for m in range(1, nmax+1):
        for bits,pos in paths(m):
            p=prob(bits)
            # descending first epoch exactly at m: strict new min at m, none before
            if all(pos[j]>=0+min(pos[:m]) for j in range(0)): pass
            runmin = min(pos[:m])
            if pos[m] < runmin and all(pos[j] >= min(pos[:j]) for j in range(1,m) if False): pass
            # simpler: first strict descending epoch at m means S_m < min(S_0..S_{m-1})
            #   AND no earlier strict descending epoch: for j<m, S_j >= min(S_0..S_{j-1})
            if pos[m] < min(pos[:m]):
                ok=True
                for j in range(1,m):
                    if pos[j] < min(pos[:j]):
                        ok=False; break
                if ok:
                    fd[(m,-pos[m])] = fd.get((m,-pos[m]),Fr(0))+p
            if pos[m] >= max(pos[:m]):
                ok=True
                for j in range(1,m):
                    if pos[j] >= max(pos[:j]):
                        ok=False; break
                if ok:
                    fa[(m,pos[m])] = fa.get((m,pos[m]),Fr(0))+p
    return fd,fa

fd, fa = ladder_firsts(NMAX)
print('first strict descending epoch: total prob', sum(fd.values()), ' support sizes:', len(fd))
print('  small support:', sorted(fd.items())[:6])
print('first weak ascending epoch: total prob', sum(fa.values()))
print('  small support:', sorted(fa.items())[:6])
