"""Full test of eq(37) with exact rational arithmetic."""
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

fd, fa = ladder_firsts(NMAX)

# renewal measures U = sum_{r>=0} u^{*r}, space-time convolution, times <= NMAX
def renewal(u):
    # U[(n,h)] ; start with delta at (0,0)
    U={(0,0):Fr(1)}
    # iterate: U = delta + u * U  -- build by successive convolution powers
    cur={(0,0):Fr(1)}   # u^{*r}
    for r in range(1, NMAX+1):
        nxt={}
        for (n1,h1),p1 in cur.items():
            for (n2,h2),p2 in u.items():
                if n1+n2<=NMAX:
                    key=(n1+n2,h1+h2)
                    nxt[key]=nxt.get(key,Fr(0))+p1*p2
        if not nxt: break
        cur=nxt
        for key,p in cur.items():
            U[key]=U.get(key,Fr(0))+p
    return U

Um = renewal(fd)   # strict descending, depths positive
Up = renewal(fa)   # weak ascending, heights >=0

# free kernel b_n(z) exact
def freek():
    b={}
    for n in range(1,NMAX+1):
        for bits,pos in paths(n):
            p=prob(bits)
            b[(n,pos[n])]=b.get((n,pos[n]),Fr(0))+p
    return b
bk = freek()

# killed kernel exact: K_n(x,y) = P(start x, stay >=0 for j=0..n, end y)
def killed(n,x,y):
    tot=Fr(0)
    for bits,pos in paths(n):
        if all(pos[j]+x>=0 for j in range(n+1)) and pos[n]+x==y:
            tot+=prob(bits)
    return tot

# test identity: n K_n(x,y) ?= sum_{i+j<n} sum_{a,b} Um[(i,a)] Up[(j,b)] b[(n-i-j, y-x+a-b)]
print('testing eq(37) as written (depths/heights a,b >= 0):')
fails=0; tests=0
for n in range(1,7):
    for x in range(0,3):
        for y in range(0,3):
            kv=killed(n,x,y)
            if kv==0: continue
            tests+=1
            rhs=Fr(0)
            for i in range(0,n):
                for j in range(0,n-i):
                    m=n-i-j
                    if m<1: continue
                    for (ni,a),pa in Um.items():
                        if ni!=i: continue
                        for (nj,b),pb in Up.items():
                            if nj!=j: continue
                            z=y-x+a-b
                            rhs+=pa*pb*bk.get((m,z),Fr(0))
            lhs=Fr(n)*kv
            ok = (rhs==lhs)
            if not ok: fails+=1
            print(f'n={n} x={x} y={y}: nK={float(lhs):.6f} rhs={float(rhs):.6f} {"OK" if ok else "MISMATCH"}')
print(f'{tests-fails}/{tests} pass')
