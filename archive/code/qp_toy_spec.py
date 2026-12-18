# Spectral test: build the skew-product transfer operator T on an orbit
# window and examine its spectrum near eigenvalue 1.
#
# T acts on F(n,j), n=0..N-1 orbit points, j=0,1:
#   (T F)(n,j) = sum_{j'} A(theta_n)_{j,j'} F(n+1 mod N, j')
# sigma(n,j)=sigma(theta_n)_j is an approximate eigenvector with eigenvalue ~1.
# Question: does spec(T) have a band/cluster accumulating at 1 (continuous-
# spectrum signature -> branch cut -> Puiseux s-expansion -> s^1 mechanism),
# or isolated eigenvalues (finite-size artifact)?

import numpy as np
from qp_toy import A_of_theta, sigma_of_theta, NU

def build_T(N):
    ths = [(0.31 + n*NU) % 1.0 for n in range(N)]
    As = [A_of_theta(t) for t in ths]
    # state index = n*J + j
    J = 2
    T = np.zeros((N*J, N*J))
    for n in range(N):
        m = (n+1) % N
        for j in range(J):
            for jp in range(J):
                T[n*J+j, m*J+jp] = As[n][j, jp]
    return T, ths

def sigma_vec(N):
    J = 2
    s = np.zeros(N*J)
    for n in range(N):
        th = (0.31 + n*NU) % 1.0
        s[n*J:n*J+J] = sigma_of_theta(th)
    return s

if __name__ == '__main__':
    N = 300
    T, ths = build_T(N)
    s = sigma_vec(N)
    # check eigenvalue: T s ~? s
    Ts = T @ s
    # ratio where s nonzero
    ratio = Ts / np.where(np.abs(s) > 1e-12, s, np.nan)
    print('T sigma / sigma: mean=%.6f std=%.2e  (should be ~1)' %
          (np.nanmean(ratio), np.nanstd(ratio)))
    # eigenvalues
    w = np.linalg.eigvals(T)
    w = np.sort_complex(w)
    # eigenvalues near 1
    near = w[np.abs(w - 1.0) < 0.15]
    print('num eigenvalues:', len(w))
    print('eigenvalues within 0.15 of 1:', len(near))
    print('closest to 1:', np.sort(np.abs(w-1.0))[:8])
    # spectral radius / top eigenvalues
    print('max |w|:', np.abs(w).max())
    top = w[np.argsort(-np.abs(w))[:6]]
    print('top |w|:', np.sort(np.abs(w))[-6:])
