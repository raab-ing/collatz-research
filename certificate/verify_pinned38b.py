"""Corrected: respect lattice accessibility n + (y-x) == 0 mod 3."""
import numpy as np, math

def dp_killed(nmax, xmax=8):
    POSMAX = xmax + 2*nmax + 2
    out = {}
    for x0 in range(0, xmax+1):
        st = np.zeros(POSMAX); st[x0]=1.0
        out[(0,x0,x0)]=1.0
        for n in range(1, nmax+1):
            ns = np.zeros(POSMAX)
            ns[2:] += st[:-2]/3.0
            ns[:-1] += st[1:]*2/3.0
            st = ns
            for y in range(0, xmax+1):
                out[(n,x0,y)] = st[y]
    return out

NMAX=402
K = dp_killed(NMAX, xmax=6)

def acc_n(x,y,n): return (n+(y-x))%3==0

print('--- (a) scaling on accessible sublattice: r_n = K n^1.5 ---')
for (x,y) in [(0,0),(0,3),(2,1),(3,3),(1,2)]:
    row=[]
    ns=[]
    for n0 in [300,399]:
        # nearest accessible n near n0
        for n in range(n0, n0+3):
            if acc_n(x,y,n) and (n,x,y) in K and K[(n,x,y)]>0:
                ns.append(n); row.append(K[(n,x,y)]*n**1.5); break
    if len(row)>=2:
        print(f'x={x} y={y}: n={ns} r={["%.5f"%v for v in row]} ratio={row[1]/row[0]:.5f}')

print('--- (b) factorization at accessible n ---')
for (x,y,x2,y2) in [(0,1,2,3),(0,0,3,4),(1,2,3,5)]:
    # need common n accessible for all four pairs: n+(y-x), n+(y2-x2), n+(y2-x), n+(y-x2) all ==0 mod 3
    for n in range(398,402):
        if all(acc_n(*p,n) for p in [(x,y),(x2,y2),(x,y2),(x2,y)]):
            a=K[(n,x,y)]; b=K[(n,x2,y2)]; c=K[(n,x,y2)]; d=K[(n,x2,y)]
            if min(a,b,c,d)>0:
                print(f'({x},{y},{x2},{y2}) n={n}: ratio={a*b/(c*d):.6f}')
            break

print('--- (c) half-power test on accessible sublattice n in [200,402] ---')
for (x,y) in [(0,0),(0,3),(2,1),(1,2)]:
    data=[(n,K[(n,x,y)]) for n in range(200,403) if acc_n(x,y,n)]
    ns=np.array([d[0] for d in data],float)
    ys=np.array([d[1]*d[0]**1.5 for d in data])
    A1=np.vstack([np.ones_like(ns),1.0/ns]).T
    c1,_,_,_=np.linalg.lstsq(A1,ys,rcond=None); rms1=math.sqrt(np.mean((ys-A1@c1)**2))
    A2=np.vstack([np.ones_like(ns),1.0/np.sqrt(ns)]).T
    c2,_,_,_=np.linalg.lstsq(A2,ys,rcond=None); rms2=math.sqrt(np.mean((ys-A2@c2)**2))
    A3=np.vstack([np.ones_like(ns),1.0/ns,1.0/ns**2]).T
    c3,_,_,_=np.linalg.lstsq(A3,ys,rcond=None); rms3=math.sqrt(np.mean((ys-A3@c3)**2))
    print(f'x={x} y={y}: int(1/n) rms={rms1:.2e} half(1/sqrt) rms={rms2:.2e} int2 rms={rms3:.2e} a0={c1[0]:.4f} a1={c1[1]:.2f}')
