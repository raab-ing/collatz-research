# High-precision asymptotic fit of c_p^{(j)} from p4_cseq_mpfr.txt.
# Model: c_p * p^{3/2} = sum_{k=0}^{NCOR-1} e_k / p^k   (+ optional p^{-1/2}? no)
# Fit window [PLO,PHI] via mpmath least squares (normal equations).
# Then report e_k and the amplitude combination; algdep e_k*sqrt(pi) etc.
import sys
import mpmath as mp

mp.mp.dps = 80
fn = sys.argv[1] if len(sys.argv) > 1 else 'p4_cseq_mpfr.txt'
PLO = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
PHI = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
NCOR = int(sys.argv[4]) if len(sys.argv) > 4 else 10

# load (PMAX+1) x (JMAX+1) mpf
rows = []
with open(fn) as f:
    for line in f:
        line = line.strip()
        if line:
            rows.append([mp.mpf(x) for x in line.split()])
JMAX = len(rows[0]) - 1
print('loaded', len(rows), 'rows, JMAX', JMAX)

ps = list(range(PLO, PHI + 1))
# precompute powers
p32 = {p: mp.mpf(p) ** mp.mpf('1.5') for p in ps}

def fit(j):
    # normal equations for basis p^{-k}
    # A[k][l] = sum_p p^{-(k+l)} ; b[k] = sum_p (c_p p^{3/2}) p^{-k}
    A = mp.zeros(NCOR, NCOR)
    b = mp.zeros(NCOR, 1)
    for p in ps:
        y = rows[p][j] * p32[p]
        pinv = [mp.mpf(1) / mp.mpf(p) ** k for k in range(2 * NCOR)]
        for k in range(NCOR):
            b[k] += y * pinv[k]
            for l in range(NCOR):
                A[k, l] += pinv[k + l]
    # solve A e = b
    e = mp.lu_solve(A, b)
    return [e[i] for i in range(NCOR)]

E = {}
for j in range(JMAX + 1):
    E[j] = fit(j)
    print(f'j={j}: ' + ' '.join(mp.nstr(E[j][k], 12) for k in range(4)))

# amplitude combination: A0 = e1[1] + Y01 * sum_j V_j (e1[j] + 1.5 e0[j])
# Y01 = 1+3rho/4 ; V_j = v_j/729, v=(-224,-320,-240,-96,-16)
rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75') * rho
v = [mp.mpf(x) / 729 for x in (-224, -320, -240, -96, -16)]
A0 = E[1][1] + Y01 * sum(v[j] * (E[j][1] + mp.mpf('1.5') * E[j][0]) for j in range(5))
lead = E[1][0] + Y01 * sum(v[j] * E[j][0] for j in range(5))
print('p^{-3/2} coeff of b_p (should ~0):', mp.nstr(lead, 8))
print('A0 from fit:', mp.nstr(A0, 30))
print('true A0     : -2.7678780899761170376485')

# save E for algdep
with open('p4_ek.txt', 'w') as f:
    for j in range(JMAX + 1):
        for k in range(NCOR):
            f.write(f'{j} {k} {mp.nstr(E[j][k], 50)}\n')
print('saved p4_ek.txt')
