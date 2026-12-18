"""Extract [T2,T2,T1,T1] orbit coefficients numerically, then PSLQ-identify in Q(rho).

rho satisfies 4 rho^3 + 12 rho^2 + 39 rho + 4 = 0, rho ~ -0.10589254.
Ansatz per phase: y_i[k] = A_i (1 + B_i k) (1/2)^k + C_i rho^k.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 60
rho_mp = mp.findroot(lambda x: 4*x**3 + 12*x**2 + 39*x + 4, -0.1059)
rho = float(rho_mp)
print('rho =', mp.nstr(rho_mp, 30))

# load orbit
d = np.load('period4_orbit.npz')
Y = [d['Y0'], d['Y1'], d['Y2'], d['Y3']]
n = len(Y[0])
k = np.arange(n)

# scaled profile v_i[k] = y_i[k] * 2^k = A_i(1+B_i k) + C_i (2 rho)^k
# fit A_i, B_i, C_i per phase by least squares over a clean window
def fit_phase(y):
    v = y * 2.0**k
    # window: k in [8, 120] — past boundary layer, before underflow tail
    lo, hi = 8, 120
    kk = k[lo:hi]
    X = np.column_stack([
        np.ones_like(kk),          # A_i
        kk,                        # A_i B_i  (coefficient of k)
        (2*rho)**kk,               # C_i
    ])
    # model: v = A + (A B) k + C s^k  -> params [A, AB, C]
    coef, res, rank, sv = np.linalg.lstsq(X, v[lo:hi], rcond=None)
    A = coef[0]
    AB = coef[1]
    B = AB / A if abs(A) > 1e-12 else float('nan')
    C = coef[2]
    pred = X @ coef
    err = np.max(np.abs(v[lo:hi] - pred))
    return A, B, C, err

for i, y in enumerate(Y):
    A, B, C, err = fit_phase(y)
    print(f'phase {i}: A={A:.10f} B={B:.10f} C={C:.10f} maxres={err:.2e}')

# PSLQ identification in basis {1, rho, rho^2}
def pslq_coeffs(val, tol=1e-25, maxcoeff=10**6):
    # find small integer relation a0 + a1 rho + a2 rho^2 ~ val  -> val in Q(rho)
    # actually val itself should be c0 + c1 rho + c2 rho^2 with rational c's
    # use mp.pslq on [val, 1, rho, rho^2] scaled
    return None

# simpler: express val = c0 + c1 rho + c2 rho^2 by solving with high-precision rho
# need val to ~50 digits: refit in mpmath
print()
print('--- high-precision refit ---')
mp.mp.dps = 80
rho_hp = mp.findroot(lambda x: 4*x**3+12*x**2+39*x+4, mp.mpf('-0.10589254'), tol=mp.mpf('1e-70'))
# rebuild orbit profiles in mp from saved float (limited to ~16 digits — note)
# for PSLQ we need ~50+ digit coefficients; float orbit gives only 1e-16.
# Instead: verify candidate rationals once identified approximately.
print('rho_hp =', mp.nstr(rho_hp, 40))
