"""Verify Q2 gap-modulus algebra.
Setup: length k, q = #odd steps total, odd positions o_1<...<o_q (0-indexed or 1-indexed?).
Affine identity: T^k(n) = (3^q n + Q)/2^k where Q = sum over odd steps 3^{a_i}2^{...}.
GPT claims: P(w) = sum_{l=1}^q 2^{o_l} 3^{q-l},  Delta = 2^k - 3^q,
  non-descent endpoint T^k(n) = n + d gives  P(w) = Delta n + 2^k d   ... (23)
Test numerically on actual orbits + verify cyclic shift relation (27).
"""
from math import gcd

def orbit_parity(n, k):
    """parity word of length k for seed n under accelerated map; positions 0-indexed"""
    ws = []
    x = n
    for t in range(k):
        b = x & 1
        ws.append(b)
        x = (3*x+1)//2 if b else x//2
    return ws, x

def P_of_word(w):
    k = len(w)
    q = sum(w)
    odds = [t for t in range(k) if w[t]==1]  # 0-indexed positions
    # GPT indexing: o_l positions of l-th odd step; try both index bases
    P0 = sum(2**(o+1) * 3**(q - (i+1)) for i,o in enumerate(odds))  # 1-indexed positions, l=1..q
    return P0, q, odds

def test_seed(n, k):
    w, xk = orbit_parity(n, k)
    q = sum(w)
    if 2**k <= 3**q:  # need coefficient deficient (crossing) for Delta>0 test
        pass
    Delta = 2**k - 3**q
    P, qq, odds = P_of_word(w)
    # affine identity check: T^k(n) = (3^q n + Q)/2^k  => Q = 2^k T^k(n) - 3^q n
    Q = 2**k * xk - 3**q * n
    d = xk - n
    # GPT (23): P = Delta n + 2^k d ?
    rhs = Delta * n + 2**k * d
    print(f'n={n} k={k} q={q}: affine Q={Q}, P(w)={P}, Delta*n+2^k*d={rhs}, P matches Q? {P==Q}, eq23 holds? {P==rhs}')

for (n,k) in [(27,10),(7,5),(9,6),(27,20)]:
    test_seed(n,k)
print()
# derive correct relationship: expand T^k(n)
# T^1(n) = (3^{b0} n + b0)/2  -- the +1 correction only on odd steps
# iterate: T^k(n) = (3^{W} n + sum_i b_i 3^{W - W_{i+1}} 2^i ...) / 2^k  -- verify small case directly
def affine_Q(n, k):
    """compute Q in T^k(n) = (3^W n + Q)/2^k by brute force symbolically: evaluate at two seeds"""
    w1, x1 = orbit_parity(n, k)
    W = sum(w1)
    Q = 2**k * x1 - 3**W * n
    return Q, W

# test on same parity word realized by another seed: Q depends only on word
w27, _ = orbit_parity(27, 10)
print('word of 27 len10:', w27)
# find the coefficient form: conjecture Q = sum_{i odd position t_i} 3^{(#odd after pos i)} 2^{t_i}  ... test
def Q_formula(w):
    k = len(w); W = sum(w)
    total = 0
    for t in range(k):
        if w[t]==1:
            after = sum(w[t+1:])  # odd steps AFTER position t
            total += 3**after * 2**t
    return total
Q27, W27 = affine_Q(27, 10)
print('Q affine =', Q27, ' Q formula guess =', Q_formula(w27), ' match:', Q27==Q_formula(w27))
