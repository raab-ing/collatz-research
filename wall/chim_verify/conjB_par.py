"""
Parallel Conjecture B scan — positive-lift zero-run, ALL s >= 1.

Same math as conjB_scan.py but:
  - Vcut computed directly (~3.7X) instead of capped 40000/doubling
  - multiprocessing Pool over (q,s) cases
  - per-worker result files merged at the end

Usage: python conjB_par.py XMAX [NPROC] [QMIN QMAX]
"""
import sys, os, time
import multiprocessing as mp

RHO = 0.5714117969775414  # log2(4095)/21
LN2 = 0.6931471805599453
LN3 = 1.0986122886681098
LOG2_3 = LN3 / LN2

def v2i(n):
    return (n & -n).bit_length() - 1

def case_params(q, s):
    X = (1 << (q - 3)) * s
    L = pow(3, X) + (1 << (q - 1)) - 1
    vL = v2i(L)
    r = vL - (q - 1)
    w = L >> vL
    return X, r, w

def Lambda(V, q, X, r):
    return RHO * (X + q + V - 1) - X - q - r + 1

def cutoff_ok(q, X, r, w, V):
    """Size argument: w + (2^Lam-1)*3^X < 2^(V+1-r) => no threat at V or beyond."""
    lam = Lambda(V, q, X, r)
    if lam <= 0:
        return False
    logw = w.bit_length()
    t1 = logw + 1.0
    t2 = lam + X * LOG2_3
    m = t1 if t1 > t2 else t2
    return (m + 1.0) < (V + 1 - r)

def find_Vend(q, s, X):
    """Smallest V >= ~4X where cutoff holds; verify tail stays cut off."""
    Xc, r, w = case_params(q, s)
    Vend = int(4.0 * X) + 64
    # safety: if cutoff fails, grow geometrically
    while not cutoff_ok(q, X, r, w, Vend):
        Vend = int(Vend * 1.5) + 64
        if Vend > 40 * X + 100000:
            break
    # verify tail: cutoff at Vend, Vend+997, Vend+4099 (monotone once past crossover)
    tail = (cutoff_ok(q, X, r, w, Vend)
            and cutoff_ok(q, X, r, w, Vend + 997)
            and cutoff_ok(q, X, r, w, Vend + 4099))
    return Vend, tail, r, w

def scan_case(q, s):
    X, r, w = case_params(q, s)
    U = X - 1
    Vend, tail, r, w = find_Vend(q, s, X)
    vs = (X + q + r - 1) / RHO - (X + q - 1)   # V_safe
    Vlo = max(r, int(vs) + 1, 1)
    if Vlo > Vend:
        return (q, s, X, r, Vlo, Vend, tail, 9.0, None, [], 0)
    M = Vend - r + 2
    mod = 1 << M
    inv3X = pow(pow(3, X, mod), -1, mod)
    alpha = (-w * inv3X) % mod
    nbytes = (M + 7) // 8
    ab = alpha.to_bytes(nbytes, 'little')
    # precompute bit lookup via int bit tests on chunks is slow; keep byte table
    best = (9.0, None)
    flags = []
    h = -1
    # initialize h = highest set bit < Vlo+1-r
    kk0 = Vlo + 1 - r
    # find highest set bit below kk0 by scanning alpha bits downward in chunks
    # simpler: h = alpha.bit_length() if alpha < 2^kk0 else find via masking
    a0 = alpha & ((1 << kk0) - 1) if kk0 > 0 else 0
    h = a0.bit_length() - 1
    for V in range(Vlo, Vend + 1):
        kk = V + 1 - r
        if kk - 1 > h and kk - 1 < M:
            if (ab[(kk - 1) >> 3] >> ((kk - 1) & 7)) & 1:
                h = kk - 1
        lam = Lambda(V, q, X, r)
        bl = h + 1
        if lam > 0 and bl <= int(lam) + 1:
            tp = alpha & ((1 << kk) - 1)
            A = 1 + (1 << (q + r - 1)) * tp
            m = (1 << X) * A - 1
            ra = m.bit_length()  # placeholder, compute log below
            # exact-ish ratio via bit lengths then float refine only if close
            # log2(m) ~ blm; use float on top bits
            import math
            lb = m.bit_length()
            top = m >> max(0, lb - 53)
            log2m = (lb - 53) + math.log2(top) if lb > 53 else math.log2(m)
            ra = log2m / (U + q + V)
            if ra < best[0]:
                best = (ra, V, bl, int(lam))
            if ra < RHO - 1e-12:
                flags.append((V, ra, bl))
    return (q, s, X, r, Vlo, Vend, tail, best[0], best[1], flags, len(flags))

def worker(arg):
    q, s = arg
    try:
        return scan_case(q, s)
    except Exception as e:
        return (q, s, -1, -1, -1, -1, False, -1.0, ('ERR', repr(e)), [], -1)

def run_chunk(arg):
    """Top-level (picklable): process a list of (q,s) cases, return list of results."""
    ic, clist = arg
    return ic, [worker(c) for c in clist]

def run_one(c):
    return worker(c)

def gen_cases(XMAX, qmin=4, qmax=64):
    cases = []
    for q in range(qmin, qmax + 1):
        p2 = 1 << (q - 3)
        if p2 > XMAX:
            break
        s = 1
        while p2 * s <= XMAX:
            cases.append((q, s))
            s += 1
    return cases

if __name__ == '__main__':
    import json
    from concurrent.futures import ProcessPoolExecutor, as_completed
    XMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16384
    NPROC = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 8) - 4)
    qmin = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    qmax = int(sys.argv[4]) if len(sys.argv) > 4 else 64
    cases = gen_cases(XMAX, qmin, qmax)
    outdir = os.path.dirname(os.path.abspath(__file__))
    resfile = os.path.join(outdir, f'conjB_res_{XMAX}_{qmin}_{qmax}.jsonl')
    # resume: skip cases already in resfile
    done = set()
    if os.path.exists(resfile):
        with open(resfile) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    done.add((r[0], r[1]))
                except Exception:
                    pass
    todo = [c for c in cases if c not in done]
    print(f'XMAX={XMAX} cases={len(cases)} todo={len(todo)} (done={len(done)}) procs={NPROC} q=[{qmin},{qmax}]', flush=True)
    t0 = time.time()
    ndone = 0
    errs = []
    flags = []
    worst = []
    notail = 0
    with open(resfile, 'a', buffering=1) as out:
        with ProcessPoolExecutor(max_workers=NPROC) as ex:
            futs = {ex.submit(run_one, c): c for c in todo}
            for fut in as_completed(futs):
                r = fut.result()
                out.write(json.dumps(r) + '\n')
                ndone += 1
                if ndone % 500 == 0 or ndone == len(todo):
                    el = time.time() - t0
                    rate = ndone / el if el > 0 else 0
                    eta = (len(todo) - ndone) / rate if rate > 0 else 0
                    print(f'  {ndone}/{len(todo)}  {rate:.1f}/s  ETA {eta/60:.0f}min  t={el:.0f}s', flush=True)
    # final merge from resfile
    allres = []
    with open(resfile) as f:
        for line in f:
            allres.append(json.loads(line))
    errs = [r for r in allres if r[7] == -1.0]
    notail = [r for r in allres if r[6] is False and r[7] != -1.0]
    flags = [(r[0], r[1], r[9]) for r in allres if len(r) > 10 and r[10] and r[10] > 0]
    worst = sorted([r for r in allres if r[7] >= 0], key=lambda r: r[7])[:15]
    print(f'=== DONE XMAX={XMAX} q[{qmin},{qmax}] cases={len(allres)} time={time.time()-t0:.0f}s ===')
    print(f'errors={len(errs)} tail_not_verified={len(notail)} rho*-violations={sum(r[10] for r in allres if len(r)>10 and r[10]>0)}')
    for e in errs[:10]:
        print('  ERR', e[0], e[1], e[8])
    for r in worst:
        print(f'  minratio={r[7]:.6f} q={r[0]} s={r[1]} X={r[2]} V={r[8]} Vend={r[5]} tail={r[6]}')
    for q, s, fl in flags[:50]:
        print('  !!FLAG', q, s, fl)
