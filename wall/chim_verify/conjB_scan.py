"""
Conjecture B verification â€” positive-lift zero-run scan, ALL s >= 1.

For stratum case (q,s), X = 2^(q-3)*s:
  L = 3^X + 2^(q-1) - 1 ; vL = v2(L) ; r = vL - (q-1) ; w = L >> vL (odd)
  alpha = -w * 3^(-X) mod 2^M
  t'(V) = alpha mod 2^(V+1-r)  (nondecreasing step function)
  ratio(V) = log2(2^X*(1 + 2^(q+r-1)*t') - 1)/(X+q+V-1)

Threat (ratio < rho*): V >= r (positive lift), V > V_safe, and t' < 2^Lambda(V)
where Lambda(V) = rho*(X+q+V-1) - X - q - r + 1  [approx; exact check on flags]
Hard cutoff: if w + 2^Lambda(V)*3^X < 2^(V+1-r) then no threat (size).
"""
from math import log2, log

RHO = log2(4095)/21
LN2 = log(2.0); LN3 = log(3.0)
LOG2_3 = LN3/LN2

def v2i(n):
    return (n & -n).bit_length() - 1

def case_params(q, s):
    X = (1 << (q-3)) * s
    L = pow(3, X) + (1 << (q-1)) - 1
    vL = v2i(L)
    r = vL - (q - 1)
    w = L >> vL
    return X, r, w

def V_safe(q, X, r):
    return (X + q + r - 1)/RHO - (X + q - 1)

def Lambda(V, q, X, r):
    return RHO*(X + q + V - 1) - X - q - r + 1

def cutoff_ok(q, X, r, w, V):
    """True if V is provably safe by the size argument:
    w + 2^Lambda*3^X < 2^(V+1-r)  =>  t' < 2^Lambda incompatible with congruence."""
    lam = Lambda(V, q, X, r)
    if lam <= 0: return False
    # compare log2(w + 2^lam * 3^X) vs V+1-r  (upper bound the sum)
    # w + 2^lam*3^X <= 2^(log2w+1) + 2^(lam + X*log2_3)
    logw = w.bit_length()  # log2 w < bit_length
    t1 = logw + 1.0
    t2 = lam + X*LOG2_3
    m = t1 if t1 > t2 else t2
    # add 1 bit for the sum
    return (m + 1.0) < (V + 1 - r)

def scan_case(q, s, XMAX_V=40000):
    X, r, w = case_params(q, s)
    U = X - 1
    vs = V_safe(q, X, r)
    Vlo = max(r, int(vs) + 1, 1)
    # find Vmax: largest V where cutoff fails; scan upward until cutoff holds
    # and stays (monotone once V > ~4X)
    Vend = Vlo + 1
    # exponential probe then binary â€” simpler: evaluate cutoff at grid
    # cutoff holds for all V >= Vcut; find Vcut by scanning from Vlo upward
    # but window ~ O(X); just cap at XMAX_V and verify cutoff beyond
    M_needed = None
    # first find approximate Vcut via logs
    # solve w + 2^lam(V)*3^X = 2^(V+1-r):  lam ~ rho*V + const
    # => rho*V + X log2 3 ~ V  => V ~ X log2 3/(1-rho*) ~ 3.7X
    Vend = min(XMAX_V, int(4.2*X + 300))
    # ensure cutoff holds at Vend (else extend)
    while not cutoff_ok(q, X, r, w, Vend) and Vend < XMAX_V*4:
        Vend *= 2
    # M must cover bits up to Vend - r
    M = Vend - r + 2
    mod = 1 << M
    inv3X = pow(pow(3, X, mod), -1, mod)
    alpha = (-w * inv3X) % mod
    # byte table of alpha bits for O(1) lookup
    nbytes = (M + 7) // 8
    ab = alpha.to_bytes(nbytes, 'little')
    def abit(j):
        return (ab[j >> 3] >> (j & 7)) & 1
    # scan V: t'(V) = alpha mod 2^(V+1-r); bitlen = highest set bit < kk, +1
    best = (9.0, None)
    flags = []
    h = -1          # highest set-bit position of alpha below current kk
    kk = Vlo + 1 - r
    # advance h to highest set bit < kk
    j = kk - 1
    while j >= 0 and h < j:
        if abit(j):
            h = j
            break
        j -= 1
    # NOTE: h must be THE highest set bit < kk; scan downward once is enough
    # since alpha fixed: find it directly
    # (the while above finds first set bit scanning down from kk-1 = highest)
    for V in range(Vlo, Vend + 1):
        kk = V + 1 - r
        # extend h upward as kk grows: check bits h+1..kk-1 — but h only needs
        # the highest set bit < kk; since kk increases by 1 each step, just
        # check bit kk-1
        if kk - 1 > h:
            if abit(kk - 1):
                h = kk - 1
        lam = Lambda(V, q, X, r)
        bl = h + 1    # bitlen of t'
        if lam > 0 and bl <= int(lam) + 1:
            tp = alpha & ((1 << kk) - 1)
            A = 1 + (1 << (q + r - 1)) * tp
            m = (1 << X) * A - 1
            ra = log2(m) / (U + q + V)
            if ra < best[0]:
                best = (ra, V, bl, int(lam))
            if ra < RHO - 1e-12:
                flags.append((V, ra, bl))
    # verify cutoff holds for ALL V > Vend (monotone tail): check at Vend and Vend+50
    tail_ok = cutoff_ok(q, X, r, w, Vend) and cutoff_ok(q, X, r, w, Vend + 100)
    return best, flags, Vend, tail_ok, r

if __name__ == '__main__':
    import sys, time
    XMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
    t0 = time.time()
    worst = []
    ncases = 0
    for q in range(4, 20):
        p2 = 1 << (q - 3)
        if p2 > XMAX: break
        s = 1
        while p2 * s <= XMAX:
            ncases += 1
            best, flags, Vend, tail, r = scan_case(q, s)
            worst.append((best[0], q, s, best[1], r, Vend, tail, flags))
            s += 1   # ALL s, odd and even
    worst.sort(key=lambda t: t[0])
    print('rho* = %.13f' % RHO)
    print('cases:', ncases, ' time: %.1fs' % (time.time() - t0))
    print('--- 15 lowest positive-lift min-ratios ---')
    for w_ in worst[:15]:
        print('  ratio=%.6f q=%d s=%d V=%s r=%d Vend=%d tailok=%s flags=%s' % w_)
    nfl = sum(len(w_[7]) for w_ in worst)
    print('total rho*-violations flagged:', nfl)
    for w_ in worst:
        for f in w_[7]:
            print('   !!', w_[1], w_[2], f)
