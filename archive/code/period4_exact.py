# EXACT period-4 [T2,T2,T1,T1] orbit coefficients in Q(rho)
# rho: 4 rho^3 + 12 rho^2 + 39 rho + 4 = 0  (rho ~ -0.105892543)
# ansatz per phase: y_i[k] = (A_i + B_i k)(1/2)^k + C_i rho^k
# steps: Y0 -T2-> Y1 -T2-> Y2 -T1-> Y3 -T1-> Y0
import mpmath as mp
mp.mp.dps = 80

# rho = the real root in (-1,0) of 4r^3+12r^2+39r+4
roots = mp.polyroots([4, 12, 39, 4])   # descending powers
rho_real = [x for x in roots if abs(mp.im(x)) < mp.mpf('1e-30') and mp.re(x) < 0][0]
conjs = roots
r = mp.mpf(1)/2

def solve_orbit(rho):
    S2  = 2 + r + 1/r          # T2 symbol at critical r
    Sr2 = 2 + rho + 1/rho      # T2 symbol at rho
    S1  = 1 + r                # T1 symbol at critical r
    Sr1 = 1 + rho              # T1 symbol at rho
    def step2(c, D):
        A, B, C = c
        return ((A*S2 + B*(r - 1/r))/D, B*S2/D, C*Sr2/D)
    def step1(c, D):
        A, B, C = c
        return ((A*S1 + B*r)/D, B*S1/D, C*Sr1/D)
    def Dval(c, Tkind):
        A, B, C = c
        y0_ = A + C
        y1_ = (A + B)*r + C*rho
        return (2*y0_ + y1_) if Tkind == 2 else (y0_ + y1_)
    def resid(c):
        A0, B0, C0 = c
        D1 = Dval(c, 2);  c1 = step2(c, D1)
        D2 = Dval(c1, 2); c2 = step2(c1, D2)
        D3 = Dval(c2, 1); c3 = step1(c2, D3)
        D4 = Dval(c3, 1); c4 = step1(c3, D4)
        # pinning A_i + C_i = 1 at each of 4 phases + closure c4 == c0
        return [c[0]+c[2]-1, c1[0]+c1[2]-1, c2[0]+c2[2]-1, c3[0]+c3[2]-1,
                c4[0]-c[0], c4[1]-c[1], c4[2]-c[2]]
    # initial guess from float orbit fit
    x = [mp.mpf('0.98'), mp.mpf('0.89'), mp.mpf('0.02')]
    for it in range(120):
        f = resid(x)
        fn = max(abs(q) for q in f)
        if fn < mp.mpf('1e-65'):
            break
        Jm = mp.matrix(7, 3)
        h = mp.mpf('1e-30')
        for j in range(3):
            xp = list(x); xp[j] += h
            fp = resid(xp)
            for i in range(7):
                Jm[i, j] = (fp[i] - f[i])/h
        dx = mp.lu_solve(Jm.T*Jm, -Jm.T*mp.matrix(f))
        for j in range(3):
            x[j] += dx[j]
    A0, B0, C0 = x
    D1 = Dval(x, 2);  c1 = step2(x, D1)
    D2 = Dval(c1, 2); c2 = step2(c1, D2)
    D3 = Dval(c2, 1); c3 = step1(c2, D3)
    D4 = Dval(c3, 1); c4 = step1(c3, D4)
    return [x, c1, c2, c3, c4], [D1, D2, D3, D4], fn

# solve at all 3 conjugates of rho (cubic -> 3 conjugates)
allvals = []
allD = []
for rho_c in conjs:
    oc, Ds, fn = solve_orbit(rho_c)
    allvals.append(oc)
    allD.append(Ds)
    print(f'solved at rho={mp.nstr(rho_c,12)}  resid={mp.nstr(fn,5)}')

# interpolate each coefficient as a + b rho + c rho^2 via conjugate values
def interp_q(vals):
    M = mp.matrix(3, 3)
    for i, rho_c in enumerate(conjs):
        M[i, 0] = 1; M[i, 1] = rho_c; M[i, 2] = rho_c**2
    return mp.lu_solve(M, mp.matrix(vals))

# phases 0..4 -> coeffs c0..c4 ; c4 should equal c0 (closure)
# label: for phase index p (0..3 real phases; c4=c0), coeff position j%3 in {A,B,C}
names = []
for p in range(4):
    for j, nm in enumerate(['A','B','C']):
        names.append(f'{nm}{p}')
# allvals[i][p] gives phase p coefs at conjugate i ; phases: c0,c1,c2,c3,c4(=c0)
print()
print('EXACT coefficients in basis {1, rho, rho^2}:')
results = {}
for p in range(4):
    for j, nm in enumerate(['A','B','C']):
        key = f'{nm}{p}'
        vals = [allvals[i][p][j] for i in range(3)]
        abc = interp_q(vals)
        results[key] = abc
        rats = [mp.identify(c) for c in abc]
        print(f'  {key}: a={rats[0]}  b={rats[1]}  c={rats[2]}')
print()
print('D scalars:')
for i, nm in enumerate(['D1','D2','D3','D4']):
    vals = [allD[g][i] for g in range(3)]
    abc = interp_q(vals)
    rats = [mp.identify(c) for c in abc]
    print(f'  {nm}: a={rats[0]}  b={rats[1]}  c={rats[2]}')
# product check
oc, Ds, fn = solve_orbit(rho_real)
prod = Ds[0]*Ds[1]*Ds[2]*Ds[3]
print()
print('D product =', mp.nstr(prod, 20), ' vs Lambda=729/16 =', mp.nstr(mp.mpf(729)/16, 20))
import pickle
with open('period4_coeffs.pkl','wb') as fh:
    pickle.dump({'abc':{k:[mp.nstr(v,50) for v in results[k]] for k in results}}, fh)
print('saved period4_coeffs.pkl')
