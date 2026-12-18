"""Isolate the marked-identity failure: test the Spitzer measure identity
    n U_n(h) = sum_{j+m=n} sum_{h1+h2=h} U_j(h1) B_m(h2)
for both ladder renewal measures, with various sign conventions for B."""
from fractions import Fraction as Fr
from itertools import product

P_UP=Fr(1,3); P_DN=Fr(2,3)
NMAX=10

def paths(n):
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits: s+=x; pos.append(s)
        yield bits,pos
def prob(bits):
    return P_UP**sum(1 for x in bits if x==2)*P_DN**sum(1 for x in bits if x==-1)

def ladder_firsts(nmax):
    fd={}; fa={}
    for m in range(1,nmax+1):
        for bits,pos in paths(m):
            p=prob(bits)
            if pos[m]<min(pos[:m]) and all(not(pos[j]<min(pos[:j])) for j in range(1,m)):
                fd[(m,-pos[m])]=fd.get((m,-pos[m]),Fr(0))+p
            if pos[m]>=max(pos[:m]) and all(not(pos[j]>=max(pos[:j])) for j in range(1,m)):
                fa[(m,pos[m])]=fa.get((m,pos[m]),Fr(0))+p
    return fd,fa

def renewal(u,nmax):
    U={(0,0):Fr(1)}; cur={(0,0):Fr(1)}
    for r in range(1,nmax+1):
        nxt={}
        for (n1,h1),p1 in cur.items():
            for (n2,h2),p2 in u.items():
                if n1+n2<=nmax:
                    key=(n1+n2,h1+h2); nxt[key]=nxt.get(key,Fr(0))+p1*p2
        if not nxt: break
        cur=nxt
        for key,p in cur.items(): U[key]=U.get(key,Fr(0))+p
    return U

fd,fa=ladder_firsts(NMAX)
Um=renewal(fd,NMAX); Up=renewal(fa,NMAX)

# free kernel sign-restricted parts keyed (m,h): strict-negative depth, weak-positive height, strict-positive
Bn_strict={}; Bp_weak={}; Bp_strict={}
for m in range(1,NMAX+1):
    for bits,pos in paths(m):
        p=prob(bits); z=pos[m]
        if z<0: Bn_strict[(m,-z)]=Bn_strict.get((m,-z),Fr(0))+p
        if z>=0: Bp_weak[(m,z)]=Bp_weak.get((m,z),Fr(0))+p
        if z>0: Bp_strict[(m,z)]=Bp_strict.get((m,z),Fr(0))+p

def test_measure(U, B, label, nmax=8):
    good=0; tot=0
    for n in range(1,nmax+1):
        hs = set(h for (nn,h) in U if nn==n)
        for h in hs:
            lhs = Fr(n)*U.get((n,h),Fr(0))
            rhs = Fr(0)
            for j in range(0,n):
                m=n-j
                for h1 in range(0,h+1):
                    uj = U.get((j,h1),Fr(0))
                    if uj==0: continue
                    rhs += uj*B.get((m,h-h1),Fr(0))
            tot+=1
            if lhs==rhs: good+=1
            elif n<=3:
                print(f'  {label} n={n} h={h}: nU={float(lhs):.5f} rhs={float(rhs):.5f} X')
    print(f'{label}: {good}/{tot} pass')

print('Spitzer measure identity tests:')
test_measure(Um, Bn_strict, 'descending / strict-negative B')
test_measure(Up, Bp_weak, 'ascending / weak-positive B')
test_measure(Up, Bp_strict, 'ascending / strict-positive B')
