"""Compute absolute residue-window exclusions for the fixed 306-letter rational control."""
from contextlib import redirect_stdout
from io import StringIO

with redirect_stdout(StringIO()):
    from cycle_factor_spacing import D, a, nums, r

LIMIT = 40
lo = (min(nums)+D-1)//D
hi = max(nums)//D

def coefficients(i, length):
    k, c = 0, 0
    for j in range(length):
        c = 3*c + (1 << k)
        k += a[(i+j) % r]
    return k, c

def joint_class(i, past, future):
    u, A = coefficients(i-past, past)
    v, B = coefficients(i, future)
    m, n = 3**past, 1 << (v+1)
    x = (((1 << v)-B)*pow(3**future, -1, n)) % n
    y = (A*pow(1 << u, -1, m)) % m if m > 1 else 0
    z = x + n*((y-x)*pow(n, -1, m) % m) if m > 1 else x
    return z, m*n

def first_exclusion(mode):
    for length in range(1, LIMIT+1):
        if mode == "past":
            splits = ((length, 0),)
        elif mode == "future":
            splits = ((0, length),)
        else:
            splits = tuple((p, length-p) for p in range(1, length))
        for i in range(r):
            for p, f in splits:
                z, q = joint_class(i, p, f)
                first = lo + ((z-lo) % q)
                if first > hi:
                    return length, i, p, f, z, q
    return None

print(f"Global integer interval: [{lo}, {hi}]; search cap: {LIMIT}")
print("mode: (length, phase, past, future, residue, modulus)")
for mode in ("future", "past", "two-sided"):
    print(f"{mode}: {first_exclusion(mode)}")
