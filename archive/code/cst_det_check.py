import numpy as np, math, time, json

# Killed height walk 19/12: v'[k]=v[k+12]+[k>=8]v[k-7], heights 1..M
# Resolvent G_{ij}(t_c)=sum_n (T^n)_{ij}/mu^n  (t_c=1/mu), u_n=T^n e_j/mu^n ~ n^-3/2 on coset
mu = 1.9311390062938603
t_c = 1.0/mu
P, Q = 19, 12
H = 36                      # truncation: w(j)!=1 for j<H
F = list(range(1, H+7))     # sources 1..H-1 and targets j+7<=H+6 -> F={1..H+6}
M = 1600
N = 40000
nf = len(F)
print('F size', nf, 'range', F[0], F[-1])

# weights w(j)=exp(-2 pi i * 2^{-j/Q}/27); Delta_{j+7,j}=w(j)-1 for j=1..H-1
w = {j: np.exp(-2j*np.pi*(2.0**(-j/Q))/27.0) for j in range(0, H)}

# propagate all sources j in F simultaneously: U[:,s]=e_{j_s}/mu^0 at n=0
U = np.zeros((M+2, nf))
for s, j in enumerate(F):
    U[j, s] = 1.0
S = U.copy()                # S[:,s] = sum_n u_n[:,s] = G_{:,j_s}(t_c)

t0 = time.time()
for n in range(1, N+1):
    NU = np.zeros((M+2, nf))
    NU[1:M-11] += U[13:M+1]     # down-step v[k+12]->k, k=1..M-12
    NU[8:M+1]  += U[1:M-6]      # up-step   v[k-7]->k,  k=8..M
    U = NU / mu
    S += U
    if n % 10000 == 0:
        print('n=%d  elapsed=%.0fs  maxS=%.3e' % (n, time.time()-t0, np.abs(S).max()))

# extract G_F[i,j] for i,j in F  -> rows i in F, cols j in F
idx = [i for i in F]
G = S[idx, :][:, [F.index(j) for j in F]]   # G[a,b]=G_{F[a],F[b]}(t_c)
# wait: S rows are heights i, cols are sources j_s. G_{ij}=S[i, col_of_j]
G = np.array([[S[i, F.index(j)] for j in F] for i in F])

# build (t_c Delta)_F : nonzero at (row=j+7, col=j)=t_c*(w(j)-1), j=1..H-1, both in F
D = np.zeros((nf, nf), dtype=complex)
for j in range(1, H):
    tgt, src = j+7, j
    if tgt in F and src in F:
        D[F.index(tgt), F.index(src)] = t_c*(w[j]-1.0)

A = np.eye(nf) - G @ D
det = np.linalg.det(A)
print('det[I_F - G_F (t_c Delta)_F] =', det)
print('|det| =', abs(det))
np.save('G_F.npy', G); np.save('D_F.npy', D)
json.dump({'det': [det.real, det.imag], 'H': H, 'nf': nf, 'N': N, 'M': M},
          open('det_result.json','w'))
print('saved. elapsed %.0fs' % (time.time()-t0))
