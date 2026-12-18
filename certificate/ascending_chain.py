"""Q1c scoping: exact structure of ascending ladder heights for the {+2,-1} walk.
Questions: increment distribution of strict ascending ladder heights;
is the renewal matrix-geometric (finite-state overshoot chain)?"""
from fractions import Fraction as Fr
from itertools import product

P_UP=Fr(1,3); P_DN=Fr(2,3)
def paths(n):
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits: s+=x; pos.append(s)
        yield bits,pos
def prob(bits):
    return P_UP**sum(1 for x in bits if x==2)*P_DN**sum(1 for x in bits if x==-1)

# first STRICT ascending epoch: first n with S_n > max(S_0..S_{n-1}); height distribution
print('first strict ascending epoch: (time, height) exact dist, small support:')
fa={}
for m in range(1,11):
    for bits,pos in paths(m):
        p=prob(bits)
        if pos[m]>max(pos[:m]) and all(not(pos[j]>max(pos[:j])) for j in range(1,m)):
            fa[(m,pos[m])]=fa.get((m,pos[m]),Fr(0))+p
# marginal over heights
hd={}
for (m,h),p in fa.items():
    hd[h]=hd.get(h,Fr(0))+p
print('height distribution of first strict ascending epoch:')
for h in sorted(hd):
    print(f'  h={h}: {float(hd[h]):.6f}')
print('total (truncated):', float(sum(fa.values())))

# key structural question: are strict ascending ladder increments ALWAYS in {1,2}?
# check by examining paths that reach strict new maxima: increment of consecutive strict maxima
print()
print('strict max increments within single paths (max jump observed):')
incset=set()
for bits,pos in paths(8):
    maxima=[]
    runmax=-1
    for j in range(1,9):
        if pos[j]>runmax:
            if runmax>=0: maxima.append(pos[j]-runmax)
            runmax=pos[j]
    for d in maxima: incset.add(d)
print('observed strict-max increments:', sorted(incset))
