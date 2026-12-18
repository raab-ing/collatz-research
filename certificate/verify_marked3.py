"""Marked identity, corrected two-term form:
nK_n = T1 + T2 where
T1 = sum_{l+m+j=n,m>=1} sum_{a1,a2} Um(l,a1) pd(m,a2) Up(j, y-x+a1+a2)   [mark in descent]
T2 = sum_{l+m+j=n,m>=1} sum_{a,b1,b2} Um(l,a) pa(m,b2) Up(j,b1) with b1+b2=y-x+a  [mark in ascent]
pd = negative part of free kernel (S_m<0), pa = positive part (S_m>=0 or >0)."""
from fractions import Fraction as Fr
from itertools import product

P_UP = Fr(1,3); P_DN = Fr(2,3)
NMAX = 10

def paths(n):
    for bits in product([2,-1], repeat=n):
        pos=[0]; s=0
        for x in bits:
            s+=x; pos.append(s)
        yield bits,pos

def prob(bits):
    return P_UP**sum(1 for x in bits if x==2) * P_DN**sum(1 for x in bits if x==-1)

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

# free kernel parts: keyed (m,z) with sign restrictions
pd_neg={}; pa_pos={}; pa_posw={}
for m in range(1,NMAX+1):
    for bits,pos in paths(m):
        p=prob(bits); z=pos[m]
        if z<0: pd_neg[(m,-z)]=pd_neg.get((m,-z),Fr(0))+p   # depth positive
        if z>0: pa_pos[(m,z)]=pa_pos.get((m,z),Fr(0))+p
        if z>=0: pa_posw[(m,z)]=pa_posw.get((m,z),Fr(0))+p

def killed(n,x,y):
    tot=Fr(0)
    for bits,pos in paths(n):
        if all(pos[j]+x>=0 for j in range(n+1)) and pos[n]+x==y:
            tot+=prob(bits)
    return tot

def test(pa, label):
    print(f'--- two-term marked identity, ascent kernel strict-positive? ({label}) ---')
    good=0; tot=0
    for n in range(1,7):
        for x in range(0,3):
            for y in range(0,3):
                kv=killed(n,x,y)
                if kv==0: continue
                tot+=1
                T1=Fr(0)
                for l in range(0,n):
                    for m in range(1,n-l+1):
                        j=n-l-m
                        if j<0: continue
                        for a1 in range(0,x+3):
                            pa1=Um.get((l,a1),Fr(0))
                            if pa1==0: continue
                            for (mm,a2),pa2 in pd_neg.items():
                                if mm!=m: continue
                                b=y-x+a1+a2
                                if b<0: continue
                                T1+=pa1*pa2*Up.get((j,b),Fr(0))
                T2=Fr(0)
                for l in range(0,n):
                    for m in range(1,n-l+1):
                        j=n-l-m
                        if j<0: continue
                        for a in range(0,x+3):
                            qa=Um.get((l,a),Fr(0))
                            if qa==0: continue
                            bt=y-x+a
                            for (mm,b2),pb2 in pa.items():
                                if mm!=m: continue
                                b1=bt-b2
                                if b1<0: continue
                                T2+=qa*pb2*Up.get((j,b1),Fr(0))
                lhs=Fr(n)*kv
                ok=(T1+T2==lhs)
                if ok: good+=1
                if n<=3 or not ok:
                    print(f'n={n} x={x} y={y}: nK={float(lhs):.5f} T1+T2={float(T1+T2):.5f} (T1={float(T1):.5f} T2={float(T2):.5f}) {"OK" if ok else "X"}')
    print(f'{good}/{tot} pass')

test(pa_pos, 'strict S>0')
test(pa_posw, 'weak S>=0')
