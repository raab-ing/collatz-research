# Numerical algebraicity test for period-4 defect GF B(z)=sum b_p z^p.
# b_p assembled from cseq via rank-one collapse (verified -> A0=-2.767).
# If B is algebraic of degree dy over Q(z) with z-degree dz, there is a
# nonzero P(z,y)=sum_{i<=dz,j<=dy} c_{ij} z^i y^j with P(z,B(z))=0.
# Coefficient of z^m: sum_{i,j} c_{ij} [z^{m-i}] B^j = 0, where
# [z^k] B^j = (b^{*j})_k (j-fold self-convolution). Solve for c_{ij}.
import numpy as np

# ---- assemble b_p from cseq (same collapse as before) ----
import mpmath as mp
mp.mp.dps = 50
data = np.loadtxt('p4_cseq_mpfr30k.txt')
rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75')*rho
v = [mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
Nuse = 4000
b = np.zeros(Nuse)
for p in range(1, Nuse):
    corr = sum(v[j]*mp.mpf(float(data[p-1,j])) for j in range(5))
    b[p] = float(data[p,1] + Y01*corr)
b[0] = 0.0
# normalize: scale z -> z*s0 so coefficients O(1); use b as-is but center
# work with c_p = b_p (decaying); for convolution stability use first NE terms
NE = 1500
b = b[:NE].copy()
# rescale amplitude so max|b|~1 (doesn't affect algebraicity, just conditioning)
b = b / np.max(np.abs(b[1:200]))

def conv_pow(b, j):
    # j-fold self convolution, truncated to len(b)
    r = np.zeros(len(b)); r[0] = 1.0
    for _ in range(j):
        r = np.convolve(r, b)[:len(b)]
    return r

def test_box(dz, dy, Mcheck):
    # unknowns c_{ij}, i=0..dz, j=0..dy  -> ncols=(dz+1)*(dy+1)
    ncols = (dz+1)*(dy+1)
    Bp = [conv_pow(b, j) for j in range(dy+1)]   # Bp[j][k]=[z^k]B^j
    # equations for z^m, m=0..Mcheck-1
    rows = []
    for m in range(Mcheck):
        row = np.zeros(ncols)
        for j in range(dy+1):
            Bj = Bp[j]
            for i in range(dz+1):
                k = m - i
                if 0 <= k < len(Bj):
                    row[j*(dz+1)+i] += Bj[k]
        rows.append(row)
    A = np.array(rows)
    # smallest singular value -> residual if we take null vector
    U,S,Vt = np.linalg.svd(A, full_matrices=False)
    nullity = np.sum(S < S[0]*1e-9)
    # reconstruct candidate and check residual on MORE equations
    v = Vt[-1]
    # residual on fresh equations m=Mcheck..Mcheck+200
    res = []
    for m in range(Mcheck, Mcheck+300):
        acc = 0.0
        for j in range(dy+1):
            for i in range(dz+1):
                k = m-i
                if 0 <= k < len(Bp[j]):
                    acc += v[j*(dz+1)+i]*Bp[j][k]
        res.append(abs(acc))
    return nullity, S[-1]/S[0], max(res), v

if __name__ == '__main__':
    # try increasing boxes; report smallest-singular-value ratio + held-out residual
    for (dz,dy) in [(4,4),(6,4),(8,4),(6,6),(8,6),(10,6),(8,8),(10,8),(12,8),(10,10),(12,10),(14,10)]:
        ncols=(dz+1)*(dy+1)
        if ncols+60 > NE: 
            print(f'({dz},{dy}) skip: ncols {ncols} too big for NE={NE}')
            continue
        try:
            nullity, svratio, hres, v = test_box(dz,dy,ncols+40)
            print(f'box dz={dz} dy={dy} ncols={ncols}: nullity={nullity} smin/smax={svratio:.2e} heldout_res={hres:.2e}')
        except Exception as e:
            print(f'({dz},{dy}) ERROR {e}')
