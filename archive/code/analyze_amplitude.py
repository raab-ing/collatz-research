# Algebraic identification of the [T2,T2,T1,T1] amplitude A0.
# A0 = lim b_p p^{5/2}  (real embedding at rho_real).
# Tests, in order of increasing field degree:
#   R1: pi*A^2 in Q                      (r*sqrt(d/pi) form -- known FALSE)
#   A2: pi*A^2/6 a perfect square in a cubic field  (sqrt6 * cubic elt)
#   A3: A*sqrt(pi) algebraic deg<=6      (gamma in Q(rho,sqrt6)-type)
#   A4: A*sqrt(pi)/sqrt6 algebraic
#   A5: pi*A^2 algebraic deg<=3/6
# For each real candidate X we run algdep over degrees and PSLQ against
# small algebraic constants.  Needs A0 to ~1e-18+.
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 100

def load_rec(path):
    return [mp.mpf(x) for x in np.load(path)]

def fit_A0(rec, pmin, pmax, ncor):
    ps = [p for p in range(pmin, pmax + 1) if p < len(rec)]
    xs = [[mp.mpf(1)] + [mp.mpf(1) / mp.mpf(p) ** k for k in range(1, ncor + 1)] for p in ps]
    ys = [rec[p] * mp.mpf(p) ** mp.mpf('2.5') for p in ps]
    n = ncor + 1
    Am = mp.matrix([[sum(x[i] * x[j] for x in xs) for j in range(n)] for i in range(n)])
    bb = mp.matrix([sum(x[i] * y for x, y in zip(xs, ys)) for i in range(n)])
    sol = mp.lu_solve(Am, bb)
    resid = max(abs(y - sum(sol[j] * x[j] for j in range(n))) for x, y in zip(xs, ys))
    return sol[0], resid

def algdep_all(X, label, degs=(2, 3, 4, 5, 6, 8, 9), tol=None):
    print(f'=== {label} ===')
    print('   ', mp.nstr(X, 40))
    best = None
    for d in degs:
        for t in ([tol] if tol else ['1e-20', '1e-30', '1e-45']):
            try:
                cf = mp.algdep(X, d, tol=mp.mpf(t))
            except Exception:
                cf = None
            if cf:
                v = sum(c * X ** i for i, c in enumerate(cf))
                score = abs(v)
                if best is None or score < best[0]:
                    best = (score, d, cf)
        if best and best[1] == d and best[0] < mp.mpf('1e-35'):
            break
    if best:
        print(f'    BEST deg{best[1]}: {best[2]}  resid={mp.nstr(best[0],3)}')
    else:
        print('    (no relation)')
    return best

def pslq_small(X, label, consts, maxcoeff=10**6):
    print(f'--- PSLQ {label} vs {consts}')
    basis = [X] + list(consts)
    try:
        rel = mp.pslq(basis, tol=mp.mpf('1e-60'), maxcoeff=maxcoeff)
        if rel:
            print('    RELATION:', rel)
        else:
            print('    none')
    except Exception as e:
        print('    err', e)

def main(path):
    rec = load_rec(path)
    n = len(rec)
    print('terms:', n)
    hi = min(n - 1, 8000)
    # try several windows/orders for stability
    A0 = None
    for ncor in [6, 8, 10]:
        for (lo, h) in [(2000, hi), (3000, hi), (1500, hi - 1000)]:
            if h <= lo:
                continue
            a0, res = fit_A0(rec, lo, h, ncor)
            print(f'ncor={ncor} [{lo},{h}]: A0={mp.nstr(a0, 32)} resid={mp.nstr(res,2)}')
            if A0 is None:
                A0 = a0
    a0, _ = fit_A0(rec, 2000, hi, 8)
    print('\n===== FINAL A0 =====', mp.nstr(a0, 45))
    pi = mp.pi
    sq6 = mp.sqrt(6)
    cands = {
        'pi*A^2': a0 * a0 * pi,
        'pi*A^2/6': a0 * a0 * pi / 6,
        'pi*A^2/2': a0 * a0 * pi / 2,
        'pi*A^2/3': a0 * a0 * pi / 3,
        'A*sqrt(pi)': a0 * mp.sqrt(pi),
        'A*sqrt(pi)/sqrt6': a0 * mp.sqrt(pi) / sq6,
        'A*sqrt(pi)*sqrt6': a0 * mp.sqrt(pi) * sq6,
        'A': a0,
        'A^2*pi^2': a0 * a0 * pi * pi,
    }
    for name, X in cands.items():
        algdep_all(X, name, degs=(2, 3, 4, 6))
    # also sqrt of pi*A^2/6 (candidate gamma in Q(rho))
    X = mp.sqrt(a0 * a0 * pi / 6)
    algdep_all('sqrt(pi*A^2/6)', X, degs=(2, 3, 4, 6))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'bp4_real_8000.npy')
