"""Direct test of eq(38)'s structural content:
  K_n(x,y) ~ c(p) n^{-3/2} V^-(x) V^+(y)
Tests, without any renewal theory:
  (a) n^{3/2} scaling: r_n(x,y) = K_n(x,y) n^{3/2} converges
  (b) factorization: K(x,y)K(x',y') / [K(x,y')K(x',y)] -> 1 (endpoint separability)
  (c) no half-power: is the convergence of r_n consistent with a0 + a1/n, not a0 + a'/sqrt(n)?
Walk {+2,-1} w.p. (1/3,2/3), killed weakly below 0. DP in float."""
import numpy as np, math

def dp_killed(nmax, xmax=8):
    """K[(n,x,y)] for x,y <= xmax, n <= nmax. state[x] = prob mass at position x>=0 killed below 0."""
    # positions 0..POSMAX-1
    POSMAX = xmax + 2*nmax + 2
    out = {}
    for x0 in range(0, xmax+1):
        st = np.zeros(POSMAX); st[x0]=1.0
        for n in range(1, nmax+1):
            ns = np.zeros(POSMAX)
            # +2 wp 1/3, -1 wp 2/3, killing: positions must stay >=0
            ns[2:] += st[:-2]/3.0
            ns[:-1] += st[1:]*2/3.0
            st = ns
            for y in range(0, xmax+1):
                out[(n,x0,y)] = st[y]
    return out

NMAX=400
K = dp_killed(NMAX, xmax=6)

print('--- (a) scaling: r_n = K_n(x,y) n^1.5 at n=100,200,400 ---')
for (x,y) in [(0,0),(0,3),(2,1),(3,3)]:
    row=[]
    for n in [100,200,400]:
        row.append(K[(n,x,y)]*n**1.5)
    print(f'x={x} y={y}: {row[0]:.5f} {row[1]:.5f} {row[2]:.5f}  drift={row[2]-row[0]:.5f}')

print('--- (b) factorization at n=400: K(x,y)K(x2,y2)/[K(x,y2)K(x2,y)] ---')
for (x,y,x2,y2) in [(0,1,2,3),(0,0,3,4),(1,2,3,5),(0,2,4,6)]:
    n=400
    a=K[(n,x,y)]; b=K[(n,x2,y2)]; c=K[(n,x,y2)]; d=K[(n,x2,y)]
    if c*d>0:
        print(f'({x},{y},{x2},{y2}): ratio={a*b/(c*d):.6f}')

print('--- (c) half-power test: fit r_n = a0 + a1/n vs a0 + ah/sqrt(n) on n in [200,400] ---')
for (x,y) in [(0,0),(0,3),(2,1)]:
    ns=np.arange(200,401); ys=np.array([K[(int(n),x,y)]*n**1.5 for n in ns])
    # int-power fit
    A1=np.vstack([np.ones_like(ns),1.0/ns]).T
    c1,_,_,_=np.linalg.lstsq(A1,ys,rcond=None); rms1=math.sqrt(np.mean((ys-A1@c1)**2))
    # half-power fit
    A2=np.vstack([np.ones_like(ns),1.0/np.sqrt(ns)]).T
    c2,_,_,_=np.linalg.lstsq(A2,ys,rcond=None); rms2=math.sqrt(np.mean((ys-A2@c2)**2))
    # full int-power a0+a1/n+a2/n^2
    A3=np.vstack([np.ones_like(ns),1.0/ns,1.0/ns**2]).T
    c3,_,_,_=np.linalg.lstsq(A3,ys,rcond=None); rms3=math.sqrt(np.mean((ys-A3@c3)**2))
    print(f'x={x} y={y}: int rms={rms1:.2e} half rms={rms2:.2e} int2 rms={rms3:.2e}  a0={c1[0]:.4f}')
