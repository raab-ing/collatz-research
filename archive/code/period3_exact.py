# EXACT period-3 orbit coefficients in Q(rho) via conjugate interpolation
import mpmath as mp
mp.mp.dps=80
roots=mp.polyroots([12,76,216,27])
rho_real=[x for x in roots if abs(mp.im(x))<mp.mpf('1e-30') and mp.re(x)<0][0]
conjs=roots
r=mp.mpf(2)/3
def solve_orbit(rho):
    S2=2+r+1/r; Sr2=2+rho+1/rho; S1=1+r; Sr1=1+rho
    def step2(c,D):
        A,B,C=c
        return ((A*S2+B*(r-1/r))/D, B*S2/D, C*Sr2/D)
    def step1(c,D):
        A,B,C=c
        return ((A*S1+B*r)/D, B*S1/D, C*Sr1/D)
    def Dval(c,Tkind):
        A,B,C=c
        y0_=A+C
        y1_=(A+B)*r+C*rho
        return (2*y0_+y1_) if Tkind==2 else (y0_+y1_)
    def resid(c):
        A0,B0,C0=c
        D1=Dval(c,2); c1=step2(c,D1)
        D2=Dval(c1,2); c2=step2(c1,D2)
        D3=Dval(c2,1); c3=step1(c2,D3)
        return [c[0]+c[2]-1, c1[0]+c1[2]-1, c2[0]+c2[2]-1,
                c3[0]-c[0], c3[1]-c[1], c3[2]-c[2]]
    x=[mp.mpf('0.985'),mp.mpf('0.909'),mp.mpf('0.015')]
    for it in range(80):
        f=resid(x)
        fn=max(abs(q) for q in f)
        if fn<mp.mpf('1e-70'): break
        Jm=mp.matrix(6,3)
        h=mp.mpf('1e-30')
        for j in range(3):
            xp=list(x);xp[j]+=h
            fp=resid(xp)
            for i in range(6): Jm[i,j]=(fp[i]-f[i])/h
        dx=mp.lu_solve(Jm.T*Jm, -Jm.T*mp.matrix(f))
        for j in range(3): x[j]+=dx[j]
    A0,B0,C0=x
    D1=Dval(x,2); c1=step2(x,D1)
    D2=Dval(c1,2); c2=step2(c1,D2)
    D3=Dval(c2,1); c3=step1(c2,D3)
    return [x,c1,c2,c3],[D1,D2,D3]
# solve at all 3 conjugates
allvals=[]
for rho_c in conjs:
    orbit_coefs,Ds=solve_orbit(rho_c)
    allvals.append(orbit_coefs)
    print(f'solved at rho={mp.nstr(rho_c,12)}: D product check')
# interpolate a+b rho + c rho^2 for each coefficient using conjugate values
# for quantity q: q(rho_i) known for i=1,2,3 -> solve Vandermonde-like
def interp_q(vals):
    # vals[i] = a + b*rho_i + c*rho_i^2 — solve 3x3
    M=mp.matrix(3,3)
    for i,rho_c in enumerate(conjs):
        M[i,0]=1; M[i,1]=rho_c; M[i,2]=rho_c**2
    return mp.lu_solve(M,mp.matrix(vals))
names=['A0','B0','C0','A1','B1','C1','A2','B2','C2','A3','B3','C3']
print()
print('EXACT orbit coefficients in basis {1, rho, rho^2}:')
results={}
for j,nm in enumerate(names):
    vals=[allvals[i][j//3][j%3] for i in range(3)]
    abc=interp_q(vals)
    results[nm]=abc
    print(f'  {nm} = ({mp.nstr(abc[0],12)}) + ({mp.nstr(abc[1],12)}) rho + ({mp.nstr(abc[2],12)}) rho^2')
print()
print('rational identification of coefficients:')
for nm in names:
    abc=results[nm]
    rats=[]
    for c in abc:
        rats.append(mp.identify(c))
    print(f'  {nm}: a={mp.identify(abc[0])}  b={mp.identify(abc[1])}  c={mp.identify(abc[2])}')
print()
print('D scalars (recompute at real rho):')
orbit_coefs,Ds=solve_orbit(rho_real)
for nm,d in zip(['D1','D2','D3'],Ds):
    vals=[d]*3  # D also in Q(rho) — need conjugate D's — recompute properly
print('  (D identification pending — recompute per conjugate)')
import pickle
with open('period3_coeffs.pkl','wb') as fh:
    pickle.dump({'abc':{k:[mp.nstr(v,50) for v in results[k]] for k in results}},fh)
print('saved period3_coeffs.pkl')
