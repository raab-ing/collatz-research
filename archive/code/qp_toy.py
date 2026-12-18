# Quasiperiodic toy: construct a cocycle A(theta) with a KNOWN invariant
# section sigma(theta) satisfying A(theta) sigma(theta+nu) = sigma(theta)
# (eigenvalue 1 = critical, analog of WY0=Y0). Then build the skew-product
# transfer operator T on the orbit and test whether [s^1] of its resolvent
# is proportional to sigma -- i.e. whether the s^1-cancellation mechanism
# ([s^1]G in ker(I-T)) survives quasiperiodic forcing.
#
# Construction: choose sigma(theta)>0 smooth on T. For each theta pick
# A(theta)=[[a,b],[c,d]]>0 solving A(theta) sigma(theta+nu)=sigma(theta):
#   a*sig1+ + b*sig2+ = sig1      (sig+ = sigma(theta+nu), sig = sigma(theta))
#   c*sig1+ + d*sig2+ = sig2
# 2 eqs, 4 unknowns -> choose a,c small positive, solve b,d; keep A>0.

import numpy as np

NU = 0.3690702464
J = 2

def sigma_of_theta(th):
    c = np.cos(2*np.pi*th); s = np.sin(2*np.pi*th)
    return np.array([1.0 + 0.35*c + 0.10*s,
                     1.0 - 0.35*c - 0.10*s])   # positive (|coeffs|<1)

def A_of_theta(th, rho=0.8):
    """2x2 positive matrix with A(th) sigma(th+nu) = sigma(th).
    a=rho*s0/sp0, c=rho*s1/sp0 -> b=(1-rho)s0/sp1>0, d=(1-rho)s1/sp1>0."""
    sp = sigma_of_theta((th + NU) % 1.0)   # sigma(theta+nu)
    s  = sigma_of_theta(th)                # sigma(theta)
    a = rho * s[0] / sp[0]
    c = rho * s[1] / sp[0]
    b = (s[0] - a*sp[0]) / sp[1]
    d = (s[1] - c*sp[0]) / sp[1]
    return np.array([[a, b], [c, d]])

def check_pos():
    bad = 0
    for i in range(2000):
        th = i/2000.0
        A = A_of_theta(th)
        if A.min() <= 0:
            bad += 1
    return bad

def orbit(N, nu=NU, th0=0.31):
    return [(th0 + n*nu) % 1.0 for n in range(N)]

if __name__ == '__main__':
    print('nonpositive entries in A over torus:', check_pos())
    # verify the section identity on orbit points
    ths = orbit(50)
    err = 0.0
    for n in range(49):
        A = A_of_theta(ths[n])
        lhs = A @ sigma_of_theta(ths[n+1])
        rhs = sigma_of_theta(ths[n])
        err = max(err, np.abs(lhs-rhs).max())
    print('max |A(th)sig(th+nu)-sig(th)| over orbit:', err)
    # sample A matrices
    for th in [0.0, 0.3, 0.7]:
        print('th=%.2f A=' % th); print(A_of_theta(th))
