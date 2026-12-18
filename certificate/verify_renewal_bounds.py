"""Verify renewal bounds (34)-(36): V(t) <= (t+1)/eps^2 and U_n([0,t]) tail ~ n^{-3/2}."""
from fractions import Fraction as Fr
from itertools import product
import math

P_UP=Fr(1,3); P_DN=Fr(2,3)
# compute renewal functions exactly by enumerating ladder epochs to time NMAX
# V^-(x): expected number of strict descending ladder epochs with depth in [0,x]
#   (skip-free downward => depths hit every integer; renewal function exact)
NMAX=16
def paths(n):
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits: s+=x; pos.append(s)
        yield bits,pos
def prob(bits):
    return P_UP**sum(1 for x in bits if x==2)*P_DN**sum(1 for x in bits if x==-1)

# direct simulation-free computation: count strict descending epochs per path
Vm = {}  # depth -> expected count of epochs at exactly that depth
Vp = {}
for n in range(1,NMAX+1):
    for bits,pos in paths(n):
        p=prob(bits)
        # strict descending epochs: times j with pos[j] < min(pos[:j])
        runmin=0
        for j in range(1,n+1):
            if pos[j]<runmin:
                runmin=pos[j]
                Vm[-pos[j]]=Vm.get(-pos[j],Fr(0))+p
        # weak ascending epochs
        runmax=0
        for j in range(1,n+1):
            if pos[j]>=runmax:
                runmax=pos[j]
                Vp[pos[j]]=Vp.get(pos[j],Fr(0))+p

print('V-(x) cumulative exact (truncated at t=16) vs x+1 linear claim vs (x+1)/eps^2 with eps=1/3:')
cum=Fr(0)
for x in range(0,7):
    cum+=Vm.get(x,Fr(0))
    print(f'  x={x}: V-(x)~={float(cum):.4f}  x+1={x+1}  bound(x+1)*9={9*(x+1)}')
print('V+(y) cumulative vs bound:')
cum=Fr(0)
for y in range(0,7):
    cum+=Vp.get(y,Fr(0))
    print(f'  y={y}: V+(y)~={float(cum):.4f}  bound(y+1)*9={9*(y+1)}')
