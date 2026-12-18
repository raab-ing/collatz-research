"""Resolvent edge D(s) = sum_n q_n (1 - e^{-ns}) Puiseux fit, all clearances.

If q_n = n^{-3/2}(a0 + a1/n + a2/n^2 + a3/n^3 + ...), then
  D(s) = sum_j a_j [Li_{3/2+j}(1) - Li_{3/2+j}(e^{-s})]
       = sum_j a_j [ -Gamma(-1/2-j) s^{1/2+j}  +  (integer power series in s) ].

Half-integer coefficients are CLEAN:
  coeff s^{1/2} = 2 sqrt(pi) a0
  coeff s^{3/2} = (4 sqrt(pi)/3) a1
  coeff s^{5/2} = (8 sqrt(pi)/15) a2
  coeff s^{7/2} = (16 sqrt(pi)/105) a3
Fit D(s) = C0 + c_{1/2} s^{1/2} + c_1 s + c_{3/2} s^{3/2} + c_2 s^2 + c_{5/2} s^{5/2} + ...
"""
import numpy as np, math, sys

def load(tag):
    return np.load(f'scratch/wh_resolvent_data_{tag}.npz')

def edge_fit(q, nmax, s_lo, s_hi, npow=7):
    """q: array q[1..nmax]. Returns coef dict + rms for fit over s in [s_lo,s_hi]."""
    n = np.arange(1, nmax+1)
    # s grid: geometric, dense in the window
    ss = np.geomspace(s_lo, s_hi, 60)
    # D(s) = sum q_n (1-e^{-ns}); compute via expm1
    # to save memory chunk over s
    D = np.zeros(len(ss))
    for i,s in enumerate(ss):
        D[i] = np.sum(q * (-np.expm1(-n*s)))
    m = np.ones(len(ss), bool)
    x = ss[m]; y = D[m]
    powers = [0,0.5,1,1.5,2,2.5,3,3.5,4][:npow]
    A = np.vstack([x**p for p in powers]).T
    coef,res,_,_ = np.linalg.lstsq(A,y,rcond=None)
    rms = np.sqrt(np.mean((y-A@coef)**2))
    return dict(zip(powers,coef)), rms, ss, D

def report(tag, s_lo, s_hi, npow=7):
    d = load(tag); nmax=int(d['nmax']); ystars=d['ystars']
    print(f'=== {tag} nmax={nmax} window [{s_lo},{s_hi}] npow={npow} ===')
    print(' s   a0      a1      a2      a3      rms')
    for j in range(len(ystars)):
        q = d['qs'][1:nmax+1, j]
        cf, rms, ss, D = edge_fit(q, nmax, s_lo, s_hi, npow)
        a0 = cf.get(0.5,0)/(2*math.sqrt(math.pi))
        a1 = 3*cf.get(1.5,0)/(4*math.sqrt(math.pi))
        a2 = 15*cf.get(2.5,0)/(8*math.sqrt(math.pi))
        a3 = 105*cf.get(3.5,0)/(16*math.sqrt(math.pi))
        print(' s=%2d %+.4f %+.4f %+.4f %+.4f  %.2e'%(j+3,a0,a1,a2,a3,rms))

if __name__=='__main__':
    tag = sys.argv[1] if len(sys.argv)>1 else 'big'
    s_lo = float(sys.argv[2]) if len(sys.argv)>2 else 1e-4
    s_hi = float(sys.argv[3]) if len(sys.argv)>3 else 3e-2
    npow = int(sys.argv[4]) if len(sys.argv)>4 else 7
    report(tag, s_lo, s_hi, npow)
