import cmath, math, sys
from collections import defaultdict

theta = math.log2(3.0)

def dp_counts(L):
    """Count PSC words of total weight exactly L via DP over (W,r).
    State: after r letters, prefix sum W. Transitions add letter a>=1.
    PSC: every prefix W_r < r*theta (strict). Terminal: W==L."""
    # dp[(W,r)] = count ; process in order of W (DAG since a>=1)
    dp = defaultdict(int)
    dp[(0,0)] = 1
    # iterate W from 0..L; for each state try letters
    # to ensure correctness process states in increasing W order
    states = sorted(dp.keys())
    # simpler: loop W=0..L, r=1..L, relax
    # use dict-of-dicts: byW[W][r]
    byW = [defaultdict(int) for _ in range(L+1)]
    byW[0][0] = 1
    total = 0
    for W in range(L+1):
        for r,c in list(byW[W].items()):
            if c==0: continue
            if W==L:
                total += c
                continue
            # add letter a: new W'=W+a<=L, r'=r+1, need W' < r'*theta
            amax = L - W
            for a in range(1, amax+1):
                W2 = W+a; r2 = r+1
                if W2 >= r2*theta - 1e-12:  # strict W2 < r2*theta
                    # since W2 increases with a, break
                    break
                byW[W2][r2] += c
    return total

def dp_fourier(L, t, N=None):
    """S(t) = sum over PSC weight-L words of exp(2pi i * t * r_w / 2^L).
    r_w = -sum_r 2^{W_{r-1}} 3^{-r} mod 2^L.
    Per-letter weight: exp(-2pi i t * 2^{W_prev} * inv3^r / 2^L).
    DP over (W,r) carrying complex amplitude."""
    mod = 1<<L
    # precompute 3^{-r} mod 2^L and the phase factor per (W,r)
    # weight for letter r placed at prefix W_prev=W: phase = -t * 2^W * 3^{-r} / 2^L mod 1
    # = -t * 2^{W-L} * 3^{-r}  -> need 2^{W-L} mod 1 -> fractional: t*3^{-r}*2^{W-L}
    # compute as rational mod 1: value = (t * pow(3,-r,mod) * pow(2,W-L... 
    # careful: 2^{W-L} is fraction; t*3^{-r}*2^{W-L} mod 1 = t*3^{-r}*2^W / 2^L mod 1
    # = (t * 3^{-r} mod 2^L) * 2^W / 2^L -> numerator mod 2^L then /2^L
    inv3 = [0]*(L+2)
    inv3[0]=1
    i3 = pow(3,-1,mod)
    for r in range(1,L+2): inv3[r]=inv3[r-1]*i3%mod
    # phase numerator: tn = t * inv3[r] * 2^W mod 2^L ; phase = -tn/2^L turns
    byW = [defaultdict(complex) for _ in range(L+1)]
    byW[0][0] = 1+0j
    S = 0j
    for W in range(L+1):
        for r,c in list(byW[W].items()):
            if abs(c)<1e-30: continue
            if W==L:
                S += c; continue
            amax = L - W
            for a in range(1, amax+1):
                W2 = W+a; r2 = r+1
                if W2 >= r2*theta - 1e-12: break
                # letter r2 placed at prefix W: term = 2^W * 3^{-r2}
                tn = (t * inv3[r2] % mod) * pow(2,W,mod) % mod
                ph = -2*math.pi*tn/mod
                byW[W2][r2] += c * cmath.exp(1j*ph)
    return S

if __name__=='__main__':
    L = int(sys.argv[1]) if len(sys.argv)>1 else 20
    N = dp_counts(L)
    print(f'L={L} PSC_words={N} sqrtN={math.sqrt(N):.1f}')
    import random
    random.seed(0)
    ts = [random.randrange(1,1<<L) for _ in range(40)]
    # add structured: small t, powers of 2
    ts += [1,2,3,5,7,11,13,17,19,23]
    ts += [(1<<j)+1 for j in range(1,min(L,12))]
    best=0; vals=[]
    for t in ts:
        S = dp_fourier(L,t)
        vals.append((abs(S),t))
        best=max(best,abs(S))
    vals.sort(reverse=True)
    print('top |S(t)|:', [(round(v,1),t) for v,t in vals[:10]])
    print(f'max/sqrtN = {best/math.sqrt(N):.3f}')
