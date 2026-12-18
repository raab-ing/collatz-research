import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

p = Path("results/weight-twelve-shallow-ternary-excess7.json")
roots = json.loads(p.read_text())["roots"]
counts = Counter()
best = Fraction(0)
strict = None
bad = []

def inv(c, k, q, a, b=0, r=0):
    global strict
    counts["dyadic_nodes"] += 1
    if c < 0:
        bad.append(("negative", a, q, b, r, c, k))
        return
    if k:
        options = [(b, r, c)]
    else:
        counts["integer_leaves"] += 1
        options = []
        if c == 0:
            options.append((b, r, 0))
        if c == 1:
            options.append((b, r, 1))
        if c == 2:
            options.append((b+1, r+1, 1))
    for j, s, z in options:
        counts["candidate_slopes"] += 1
        lam = Fraction((1 << j)*3**q, (1 << a)*3**s)
        if lam < 1:
            bad.append(("contracting", a, q, j, s, z))
        elif lam > 1 and (strict is None or lam < strict):
            strict = lam
        elif lam == 1:
            counts["unit_slopes"] += 1
    if k:
        h = 1 << (k-1)
        inv(c,k-1,q,a,b+1,r)
        if (c-h)%3 == 0:
            inv((c-h)//3,k-1,q,a,b+1,r+1)

for u in roots:
    x, B, q = u, 0, 0
    for a in range(13):
        counts["prefixes"] += 1
        if 3**q < 1 << a:
            bad.append(("direct", u, a))
        off = Fraction(B,3**q)
        if off > best:
            best, best_at = off, (u,a)
        if off >= 2:
            bad.append(("offset", u, a))
        # For an odd start, every nonempty prefix has odd B.
        inv(B,a,q,a)
        if x&1:
            x,B,q = (3*x+1)//2,3*B+(1<<a),q+1
        else:
            x //= 2

print(json.dumps(dict(counts=counts, max_offset=[str(best), best_at],
                      min_nonunit_above_one=str(strict), violations=bad),
                 sort_keys=True))
