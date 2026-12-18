"""Test the unmarked Wiener-Hopf decomposition of the killed kernel:
  K_n(x,y) ?= sum_{i+j=n} sum_a Um[(i,a)] Up[(j, y-x+a)]
and convention variants. If overcounting, the renewal measures need
first/last-minimum pinning rather than free renewal concatenation."""
from fractions import Fraction as Fr
from itertools import product

P_UP = Fr(1,3); P_DN = Fr(2,3)
NMAX = 10

def paths(n):
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits:
            s+=x; pos.append(s)
        yield bits, pos

def prob(bits):
    return P_UP**sum(1 for x in bits if x==2) * P_DN**sum(1 for x in bits if x==-1)

# Direct combinatorial decomposition test: for each killed path, look at its
# global minimum structure and see how many (descent,ascent) renewal decompositions it admits.
# Instead of guessing, ENUMERATE the decomposition directly:
# A descent segment of length i ending at depth a: path of length i starting 0, staying > -a hmm...
# Cleaner: verify the classical factorization by direct count.
# descending part: positions relative to start x: r_0=0,...,r_i = -a, with strict descending
#   ladder structure: every prefix minimum strict, final position = new strict minimum -a
#   => equivalent to: r_i=-a and r_j > -a for j<i  (first hitting of level -a at time i)?? no --
#   ladder concatenation means the path can touch intermediate minima multiple times.

# Let's just test: count killed paths from x to y and count weighted decompositions
# split at LAST time of global minimum:
def decomp_count(n,x,y):
    """for each path: split at last time t of global minimum m.
    descent part: j=0..t positions relative +x; ascent part relative to min."""
    tot=Fr(0)
    for bits,pos in paths(n):
        pp=[p+x for p in pos]
        if not all(v>=0 for v in pp): continue
        if pp[n]!=y: continue
        pr=prob(bits)
        m=min(pp)
        t=max(j for j in range(n+1) if pp[j]==m)  # last time at min
        tot+=pr
    return tot

# renewal-measure convolution as written:
def ladder_firsts(nmax):
    fd={}; fa={}
    for m in range(1, nmax+1):
        for bits,pos in paths(m):
            p=prob(bits)
            if pos[m] < min(pos[:m]):
                if all(not (pos[j] < min(pos[:j])) for j in range(1,m)):
                    fd[(m,-pos[m])] = fd.get((m,-pos[m]),Fr(0))+p
            if pos[m] >= max(pos[:m]):
                if all(not (pos[j] >= max(pos[:j])) for j in range(1,m)):
                    fa[(m,pos[m])] = fa.get((m,pos[m]),Fr(0))+p
    return fd,fa

def renewal(u,nmax):
    U={(0,0):Fr(1)}
    cur={(0,0):Fr(1)}
    for r in range(1,nmax+1):
        nxt={}
        for (n1,h1),p1 in cur.items():
            for (n2,h2),p2 in u.items():
                if n1+n2<=nmax:
                    key=(n1+n2,h1+h2)
                    nxt[key]=nxt.get(key,Fr(0))+p1*p2
        if not nxt: break
        cur=nxt
        for key,p in cur.items():
            U[key]=U.get(key,Fr(0))+p
    return U

fd,fa=ladder_firsts(NMAX)
Um=renewal(fd,NMAX); Up=renewal(fa,NMAX)

def killed(n,x,y):
    tot=Fr(0)
    for bits,pos in paths(n):
        if all(pos[j]+x>=0 for j in range(n+1)) and pos[n]+x==y:
            tot+=prob(bits)
    return tot

print('unmarked decomposition test: K vs sum_a Um(i,a) Up(j,y-x+a), i+j=n:')
for n in range(1,6):
    for x in range(0,3):
        for y in range(0,3):
            kv=killed(n,x,y)
            if kv==0: continue
            rhs=Fr(0)
            for i in range(0,n+1):
                j=n-i
                for a in range(0,x+1):
                    b=y-x+a
                    if b<0: continue
                    rhs+=Um.get((i,a),Fr(0))*Up.get((j,b),Fr(0))
            ok=(rhs==kv)
            print(f'n={n} x={x} y={y}: K={float(kv):.6f} rhs={float(rhs):.6f} ratio={float(rhs/kv) if kv else 0:.3f} {"OK" if ok else "X"}')
