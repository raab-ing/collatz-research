# High-precision extraction of period-4 minimal polynomial P(z,y), box (4,3),
# using 200-bit cseq data. Then PSLQ each coefficient against {1,rho,rho^2}
# to test membership in Q(rho) and recover exact values.
import numpy as np
import mpmath as mp
mp.mp.dps = 70

data = np.loadtxt('p4_cseq_mpfr.txt', dtype=str)  # keep full precision strings
# columns j=0..4 ; rows p=0..10000
f=lambda x: x**3+3*x**2+mp.mpf(39)/4*x+1
fp=lambda x: 3*x**2+6*x+mp.mpf(39)/4
rho=mp.mpf('-0.1058925430250177153307918784')
for _ in range(40):
    rho=rho-f(rho)/fp(rho)
print('rho=',mp.nstr(rho,45),' resid=',mp.nstr(f(rho),3))
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
NP=data.shape[0]-1
b=[mp.mpf(0)]*(NP+1)
# collapse: b_p = (W^p)_{1,1} + Y01 * sum_j V_j (W^{p-1})_{j,1}   [p>=1]
for p in range(1,NP+1):
    rowp=[mp.mpf(data[p,j]) for j in range(5)]
    rowm=[mp.mpf(data[p-1,j]) for j in range(5)]
    corr=sum(v5[j]*rowm[j] for j in range(5))
    b[p]=rowp[1]+Y01*corr
print('assembled, b_1=',mp.nstr(b[1],15),' b_100=',mp.nstr(b[100],10))

# sample complex z
zs=[]
for r in (mp.mpf('0.6'),mp.mpf('0.75'),mp.mpf('0.88')):
    for k in range(16):
        th=2*mp.pi*k/16
        zs.append(r*mp.e**(1j*th))
dz,dy=4,3
ncols=(dz+1)*(dy+1)
rows=[]
for z in zs:
    Bz=mp.mpf(0)
    for p in range(len(b)-1,0,-1):
        Bz=Bz*z+b[p]
    Bz=Bz*z+b[0]
    zp=[z**i for i in range(dz+1)]
    Bp=[Bz**j for j in range(dy+1)]
    row=[zp[i]*Bp[j] for j in range(dy+1) for i in range(dz+1)]
    rows.append([mp.re(x) for x in row])
    rows.append([mp.im(x) for x in row])
A=mp.matrix(rows)
AtA=A.T*A
E,V=mp.eigh(AtA)
vec=[V[i,0] for i in range(ncols)]
mx=max(range(ncols),key=lambda i:abs(vec[i]))
vec=[x/vec[mx] for x in vec]
print('=== coefficients (normalized largest=1) ===')
coeffs=[]
for j in range(dy+1):
    for i in range(dz+1):
        c=vec[j*(dz+1)+i]
        coeffs.append((j,i,c))
        if abs(c)>mp.mpf('1e-8'):
            print(f'  y^{j} z^{i}: {mp.nstr(c,30)}')

# PSLQ recognize each coefficient as a+b*rho+c2*rho^2  (relation among {c,1,rho,rho^2})
print('=== PSLQ recognition vs {1,rho,rho^2} ===')
for j,i,c in coeffs:
    if abs(c)<mp.mpf('1e-9'): continue
    # find integers m0..m3: m0*c + m1*1 + m2*rho + m3*rho^2 = 0
    try:
        rel=mp.pslq([c, mp.mpf(1), rho, rho**2], tol=mp.mpf('1e-40'), maxcoeff=10**6, maxsteps=10000)
    except Exception as e:
        rel=None
    if rel:
        m0,m1,m2,m3=rel
        # c = -(m1 + m2 rho + m3 rho^2)/m0
        val=-(mp.mpf(m1)+mp.mpf(m2)*rho+mp.mpf(m3)*rho**2)/mp.mpf(m0)
        err=abs(val-c)/max(abs(c),mp.mpf('1e-30'))
        print(f'  y^{j}z^{i}: rel={rel} -> c≈{mp.nstr(val,20)} relerr={mp.nstr(err,3)}')
    else:
        print(f'  y^{j}z^{i}: NO small relation (coeff {mp.nstr(c,12)})')
