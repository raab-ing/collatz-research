"""Resolvent edge analysis: D(s) = sum_n q_n (1 - e^{-n s}) = R(1)-R(e^{-s}).

If q_n = n^{-3/2}(a0 + a1/n + a2/n^2 + a3/n^3 + ...), then
  D(s) = sum_j a_j [Li_{3/2+j}(1) - Li_{3/2+j}(e^{-s})]
       = sum_j a_j [ -Gamma(-1/2-j) s^{1/2+j}  +  (integer power series in s) ].

Half-integer coefficients are CLEAN (integer-power analytic parts don't mix):
  coeff of s^{1/2} = 2 sqrt(pi) a0
  coeff of s^{3/2} = (4 sqrt(pi)/3) a1
  coeff of s^{5/2} = (8 sqrt(pi)/15) a2
  coeff of s^{7/2} = (16 sqrt(pi)/105) a3
We fit D(s) = C0 + c_{1/2} s^{1/2} + c_1 s + c_{3/2} s^{3/2} + c_2 s^2 + c_{5/2} s^{5/2}
over s in a range where nmax*s >> 1 (truncation tail ~ const -> absorbed by C0).
"""
import numpy as np, math, sys

d = np.load('scratch/wh_pinned_track.npz')
ns, Js, qs, ys = d['ns'], d['Js'], d['qs'], d['ys']
nmax = int(d['nmax']); ystar=float(d['ystar'])
# qs[t] indexed by t (1..nmax); build arrays for n=1..nmax
n = np.arange(1, nmax+1)
q = qs[1:nmax+1]
print('loaded nmax',nmax,'ystar',ystar,'sum q =',q.sum())

# D(s) = sum_n q_n (1 - exp(-n s)); compute for a grid of s
ss = np.array([3e-4,5e-4,7e-4,1e-3,1.5e-3,2e-3,3e-3,5e-3,7e-3,1e-2,1.5e-2,2e-2,3e-2,5e-2])
D = np.zeros(len(ss))
for i,s in enumerate(ss):
    # sum q_n (1 - e^{-ns}); for numerical care use -expm1
    D[i] = np.sum(q * (-np.expm1(-n*s)))

# fit in a window: choose s range [s_lo, s_hi] where signal clean.
# Try several windows and report stability of c_{1/2}, c_{3/2}, c_{5/2}.
def fit(s_lo, s_hi, nterms=6):
    m = (ss>=s_lo)&(ss<=s_hi)
    x = ss[m]; y = D[m]
    # basis: 1, s^0.5, s^1, s^1.5, s^2, s^2.5, s^3
    powers = [0,0.5,1,1.5,2,2.5,3][:nterms]
    A = np.vstack([x**p for p in powers]).T
    coef,res,_,_ = np.linalg.lstsq(A,y,rcond=None)
    pred = A@coef
    rms = np.sqrt(np.mean((y-pred)**2))
    return coef,powers,rms,m.sum()

print('\nwindow fits (coef order: const, s^.5, s^1, s^1.5, s^2, s^2.5, s^3):')
for lo,hi in [(1e-3,2e-2),(2e-3,3e-2),(5e-4,1e-2),(1e-3,5e-2),(2e-3,5e-2),(3e-3,5e-2),(1e-3,3e-2)]:
    coef,powers,rms,nn = fit(lo,hi,7)
    # map to a_j
    c_half = coef[powers.index(0.5)]; c_32=coef[powers.index(1.5)]; c_52=coef[powers.index(2.5)]
    a0 = c_half/(2*math.sqrt(math.pi)); a1=3*c_32/(4*math.sqrt(math.pi)); a2=15*c_52/(8*math.sqrt(math.pi))
    print(' s in [%.0e,%.0e] n=%d rms=%.2e | a0=%.4f a1=%.4f a2=%.4f'%(lo,hi,nn,rms,a0,a1,a2))
    print('    coefs:',np.array2string(coef,precision=4,suppress_small=True))

# Also: direct fit of q_n*n^1.5 vs 1/n on the TRACKED sequence is confounded by qp.
# But the GF/D(s) extraction averages qp -> compare a0,a1 to fk_s3_data (a0~2.05,a1~-2.70).
print('\nReference fk_s3_data s=3: q15 = 2.05299 - 2.70485/L + 3.71503/L^2')
