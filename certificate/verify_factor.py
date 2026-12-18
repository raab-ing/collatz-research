"""Rank-1 factorization test: extract a0(x,y) on each parity class, check separability."""
import numpy as np, math

def dp_killed(nmax, xmax=8):
    POSMAX = xmax + 2*nmax + 2
    out = {}
    for x0 in range(0, xmax+1):
        st = np.zeros(POSMAX); st[x0]=1.0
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

# extract a0(x,y) per residue class of n: n + (y-x) == 0 mod 3
A0 = {}
for x in range(0,7):
    for y in range(0,7):
        data=[(n,K[(n,x,y)]) for n in range(250,403) if (n+(y-x))%3==0 and (n,x,y) in K and K[(n,x,y)]>0]
        if len(data)<5: continue
        ns=np.array([d[0] for d in data],float)
        ys=np.array([d[1]*d[0]**1.5 for d in data])
        A=np.vstack([np.ones_like(ns),1.0/ns,1.0/ns**2]).T
        c,_,_,_=np.linalg.lstsq(A,ys,rcond=None)
        A0[(x,y)]=c[0]

print('a0 matrix (rows x, cols y), blanks=inaccessible parity fits:')
hdr='     '+' '.join(f'{y:7d}' for y in range(7))
print(hdr)
for x in range(7):
    row=' '.join(f'{A0[(x,y)]:7.3f}' if (x,y) in A0 else '      .' for y in range(7))
    print(f'x={x} {row}')

print()
print('rank-1 test: a0(x,y)a0(x2,y2) / [a0(x,y2)a0(x2,y)] should be 1:')
cnt=0
for (x,y,x2,y2) in [(0,1,2,3),(0,0,2,4),(1,1,3,5),(0,2,4,6),(1,3,5,2),(2,2,4,4),(0,3,6,0)]:
    keys=[(x,y),(x2,y2),(x,y2),(x2,y)]
    if all(k in A0 for k in keys):
        a,b,c,d=[A0[k] for k in keys]
        print(f'({x},{y})({x2},{y2})/({x},{y2})({x2},{y}): {a*b/(c*d):.5f}   [vals {a:.3f} {b:.3f} {c:.3f} {d:.3f}]')
        cnt+=1
    else:
        print(f'({x},{y},{x2},{y2}): parity-inaccessible combination')
print()
print('ratio check: a0(0,y)/a0(0,0) gives V+(y) profile; a0(x,0)/a0(0,0) gives V-(x):')
if (0,0) in A0:
    print('V+ profile:', [round(A0[(0,y)]/A0[(0,0)],4) if (0,y) in A0 else None for y in range(7)])
    print('V- profile:', [round(A0[(x,0)]/A0[(0,0)],4) if (x,0) in A0 else None for x in range(7)])
