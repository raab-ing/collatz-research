"""Twist layer test: walk {+2,-1}, position-local phase twist a(v)=exp(i*c*3^{-v})
at small heights v above boundary. Compute ratio R_n = K^a_n(x,y)/K_n(x,y):
  - does R_n converge?
  - at rate 1/n (integer powers, no half powers)?
  - is the limit the expected boundary-layer functional?
DP in complex arithmetic."""
import numpy as np, math

def dp_twisted(nmax, x0, twist_c, xmax_inner=60):
    """state: complex array of weighted mass at positions 0..POSMAX; plus untwisted count."""
    POSMAX = xmax_inner + 2*nmax + 2
    zt = np.zeros(POSMAX, dtype=complex); zt[x0]=1.0
    ct = np.zeros(POSMAX); ct[x0]=1.0
    out = {}
    for n in range(1, nmax+1):
        nzt = np.zeros(POSMAX, dtype=complex)
        nct = np.zeros(POSMAX)
        for v in range(POSMAX):
            if ct[v]==0.0 and zt[v]==0.0: continue
            # twist applies at departure position v (weight at this step)
            a = np.exp(1j*twist_c*3.0**(-v))
            # +2 wp 1/3, -1 wp 2/3; killing below 0
            if v+2 < POSMAX:
                nzt[v+2] += zt[v]*a/3.0
                nct[v+2] += ct[v]/3.0
            if v-1 >= 0:
                nzt[v-1] += zt[v]*a*2.0/3.0
                nct[v-1] += ct[v]*2.0/3.0
        zt,ct = nzt,nct
        for y in [1,2,3]:
            out[(n,y)] = (zt[y], ct[y])
    return out

NMAX=400
x0=1
for twist_c in [0.5]:
    R = dp_twisted(NMAX, x0, twist_c)
    print(f'twist amplitude c={twist_c}, x0={x0}: ratio R_n = Z/C at y=2')
    y=2
    rows=[]
    for n in [100,200,300,400]:
        z,c = R[(n,y)]
        rows.append((n, z/c if c else 0))
    for n,r in rows:
        print(f'  n={n}: R={r.real:.6f}{r.imag:+.6f}i  |R-1|={abs(r-1):.5f}')
    # convergence rate: fit R_n = e0 + e1/n over top half on accessible n
    ns=[]; ys=[]
    for n in range(200,401):
        if (n+(y-x0))%3!=0: continue
        z,c = R[(n,y)]
        if c: ns.append(n); ys.append(z/c)
    ns=np.array(ns,float); ys=np.array(ys)
    A=np.vstack([np.ones_like(ns),1.0/ns]).T
    # fit real and imag separately
    for part,lab in [(ys.real,'re'),(ys.imag,'im')]:
        c1,_,_,_=np.linalg.lstsq(A,part,rcond=None)
        rms=math.sqrt(np.mean((part-A@c1)**2))
        # half-power comparison
        A2=np.vstack([np.ones_like(ns),1.0/np.sqrt(ns)]).T
        c2,_,_,_=np.linalg.lstsq(A2,part,rcond=None)
        rms2=math.sqrt(np.mean((part-A2@c2)**2))
        print(f'  {lab}: e0={c1[0]:.6f} e1={c1[1]:.4f} int-rms={rms:.2e} half-rms={rms2:.2e} ratio={rms2/max(rms,1e-300):.1f}x')
