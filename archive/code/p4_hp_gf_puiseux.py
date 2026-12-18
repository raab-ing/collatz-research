# High-precision GF Puiseux extraction for period-4 (optimized).
# G_W(j,1;z)=sum c_p z^p evaluated by Horner; tail via e_k asymptotics.
import sys
import mpmath as mp

mp.mp.dps = 100
fn = sys.argv[1] if len(sys.argv) > 1 else 'p4_cseq_mpfr.txt'
P1 = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
NCOR = int(sys.argv[3]) if len(sys.argv) > 3 else 6
FITLO = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
FITHI = int(sys.argv[5]) if len(sys.argv) > 5 else 10000

rows = []
with open(fn) as f:
    for line in f:
        t = line.split()
        if t:
            rows.append([mp.mpf(x) for x in t])
P0 = len(rows) - 1
JMAX = len(rows[0]) - 1
print('loaded c_p to p=%d, JMAX=%d' % (P0, JMAX), flush=True)

ps = list(range(FITLO, FITHI + 1))
NC = NCOR
A = mp.zeros(NC, NC)
# accumulate A once (same for all j)
for p in ps:
    pinv = [mp.mpf(1) / mp.mpf(p) ** k for k in range(2 * NC)]
    for k in range(NC):
        for l in range(NC):
            A[k, l] += pinv[k + l]

E = {}
for j in range(JMAX + 1):
    b = mp.zeros(NC, 1)
    for p in ps:
        y = rows[p][j] * mp.mpf(p) ** mp.mpf('1.5')
        for k in range(NC):
            b[k] += y / mp.mpf(p) ** k
    e = mp.lu_solve(A, b)
    E[j] = [e[i] for i in range(NC)]
print('e0 per j:', [mp.nstr(E[j][0], 15) for j in range(JMAX + 1)], flush=True)

# precompute tail coefficients callist[j] = [c_{P0+1},...,c_{P1}]
sgrid = [mp.mpf(x) for x in ['0.08','0.06','0.05','0.04','0.032','0.025','0.02','0.016','0.012','0.010','0.008','0.006']]
DEG = 7

# pass 1: compute and SAVE raw G values
Gall = {}
for j in range(JMAX + 1):
    c = [rows[p][j] for p in range(P0 + 1)]
    Ej = E[j]
    for p in range(P0 + 1, P1 + 1):
        pinv = mp.mpf(1) / mp.mpf(p)
        s = mp.mpf(0)
        pk = mp.mpf(1)
        for k in range(NC):
            s += Ej[k] * pk
            pk *= pinv
        c.append(s * mp.mpf(p) ** mp.mpf('-1.5'))
    Gs = []
    for s in sgrid:
        z = 1 - s * s
        acc = mp.mpf(0)
        for cp in reversed(c):
            acc = acc * z + cp
        Gs.append(acc)
    Gall[j] = Gs
    print(f'j={j} G computed', flush=True)
    del c
with open('p4_Gvals.txt', 'w') as f:
    f.write('sgrid ' + ' '.join(mp.nstr(s, 20) for s in sgrid) + '\n')
    for j in range(JMAX + 1):
        f.write(f'j={j} ' + ' '.join(mp.nstr(g, 50) for g in Gall[j]) + '\n')
print('saved p4_Gvals.txt', flush=True)

Hs = {}
for j in range(JMAX + 1):
    Gs = Gall[j]
    # Puiseux fit degree DEG
    n = len(sgrid)
    Amat = mp.zeros(n, DEG + 1)
    for i, s in enumerate(sgrid):
        sp = mp.mpf(1)
        for m in range(DEG + 1):
            Amat[i, m] = sp
            sp *= s
    AtA = Amat.T * Amat
    Atb = Amat.T * mp.matrix(Gs)
    h = mp.lu_solve(AtA, Atb)
    Hs[j] = [h[m] for m in range(DEG + 1)]
    # residual
    res = mp.mpf(0)
    for i in range(n):
        pred = sum(Amat[i, m] * h[m] for m in range(DEG + 1))
        res = max(res, abs(pred - Gs[i]))
    print(f'j={j} res={mp.nstr(res,3)} h1={mp.nstr(h[1],16)} h3={mp.nstr(h[3],16)}', flush=True)

with open('p4_hPuiseux.txt', 'w') as f:
    for j in range(JMAX + 1):
        for m in range(DEG + 1):
            f.write(f'{j} {m} {mp.nstr(Hs[j][m], 55)}\n')
print('saved p4_hPuiseux.txt')
