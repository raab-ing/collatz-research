#!/usr/bin/env python3
"""Enumerate the least positive offset-deficit template on depth-12 survivors."""
import json
from pathlib import Path


def trace(x, word):
    values = [x]
    for c in word:
        if x % 2 != (c == "O"):
            raise ArithmeticError(("wrong parity", x, word))
        x = (3*x+1)//2 if c == "O" else x//2
        values.append(x)
    return values


def offset(word):
    b = 0
    for i,c in enumerate(word):
        b = 3*b if c == "O" else b+2**i
    return b


def has_dyadic_companion(v):
    for L in range(1,len(v)+1):
        w = v[:L]
        a = w.count("O")
        for p in range(a+1,L):
            r, d, odds = offset(w), 3**p, 0
            for _ in w:
                if r % 2:
                    r = (r-d)//2
                else:
                    r, odds = 3*r//2, odds+1
            if r == 0 and odds == p:
                return True
    return False


def deficit_four():
    out = []
    from fractions import Fraction
    for k,v,W in ((3,"EOEEEEOOEE","EEOOEOOOEO"),(4,"EOEEEOEEEE","EOOEOEEOOO")):
        L,K,a = len(v),3*k,v.count("O")
        M,B = 2**L,offset(v)
        if len(W) != L or W.count("O") != a+k or offset(W)-B != 4*3**(a+k):
            raise ArithmeticError(("bad deficit-four offset", k, v, W))
        if has_dyadic_companion(v):
            raise ArithmeticError(("earlier equal offset", v))
        u = (-B*pow(3**(K+a),-1,M)) % M
        n = 2**K*u-1
        orig = "O"*K+v
        ingress = "OOE"*k+W
        x,z = trace(n,orig),trace(n-4,ingress)
        if len(orig) != len(ingress) or x[-1] != z[-1]:
            raise ArithmeticError("bad equal-clock pair")
        slopes = [Fraction(3**ingress[:j].count("O"),2**j) for j in range(len(ingress)+1)]
        slope = min(slopes)
        out_min = min(Fraction(3**orig[:j].count("O"),2**j) for j in range(len(orig)+1))
        shift = 1+Fraction((B-M)*2**K,3**(K+a))
        if out_min < 1 or not slope < Fraction(1,2) or not 0 < shift < 2:
            raise ArithmeticError("normalization check failed")
        if (set(x[:-1]) & set(z[:-1])):
            raise ArithmeticError("reference path meets earlier")
        out.append(dict(K=K, k=k, v=v, W=W, B=B, alternate_B=offset(W),
                        clock=K+L, u_residue=u, reference=[n,n-4,x[-1]],
                        coefficient_minimum_clock=slopes.index(slope),
                        coefficient_minimum=str(slope)))
    return out


def main():
    bound = 20
    p2, p3 = [[base**i for i in range(bound+1)] for base in (2,3)]
    src = Path("results/merger-depth-12.json")
    if not src.exists():
        src = Path("deficit_baseline_12.json")  # hosted replay of the same pinned input
    old = json.loads(src.read_text())
    parents = set(old["binary_residues_without_these_prefix_mergers"])
    survivors9 = old["remaining_start_residues_mod9"]
    layer = [("E", 0, 1, True)]
    patterns = []
    for L in range(1, bound):
        if L > 1:
            layer = [z for w, a, b, safe in layer
                     for z in ((w+"O", a+1, 3*b, safe),
                               (w+"E", a, b+p2[L-1], safe))]
        lookup = [dict() for _ in range(L)]
        for w, a, b, _ in layer:
            if b in lookup[a]:
                raise ArithmeticError(("offset decoding not unique", L, a, b))
            lookup[a][b] = w
        for j, (v, a, b, safe) in enumerate(layer):
            if safe and any(b in lookup[q] for q in range(a+1,L)):
                layer[j] = (v, a, b, False)
                safe = False
            if not safe or not v.startswith("EO"):
                continue
            for k in range(1,L-a):
                p = a+k
                W = lookup[p].get(b+2*p3[p])
                if W is None:
                    continue
                for K in range(k,bound-L+1):
                    if p2[K] < p3[K-k]:
                        continue
                    q = K
                    for t, c in enumerate(v, K+1):
                        q += c == "O"
                        if p3[q] < p2[t]:
                            break
                    else:
                        u = (-b*pow(p3[K+a], -1, p2[L])) % p2[L]
                        n = p2[K]*u-1
                        stride = p2[K+L]
                        if not any(x % 4096 in parents
                                   for x in range(n % min(4096,stride),4096,min(4096,stride))):
                            continue
                        # The result is for sufficiently large members of the cylinder.
                        V = u if n >= 2**bound else u+p2[L]
                        y, m = p2[K]*V-1, p3[K-k]*V-3
                        original = trace(y, "O"*K+v)
                        visitor = trace(m, W)
                        if not 0 < m < y or min(original) < y or original[-1] != visitor[-1]:
                            raise ArithmeticError(("invalid mixed witness", v, W, y, m))
                        patterns.append(dict(K=K, v=v, W=W, k=k, B=b,
                                             alternate_B=b+2*p3[p], clock=K+L,
                                             n_residue=n, u_residue=u,
                                             example=[y,m,original[-1]]))
    lifted = sorted({x for z in patterns for x in range(z["n_residue"], p2[bound], p2[z["clock"]])
                     if x % 4096 in parents})
    by_parent = sorted({x % 4096 for x in lifted})
    mixed = len(lifted)*len(survivors9)
    four = deficit_four()
    combined_width = max(bound, max(z["clock"] for z in four))
    all_lifts = {x for l in lifted for x in range(l,2**combined_width,p2[bound])}
    for z in four:
        all_lifts.update(x for x in range(z["reference"][0],2**combined_width,2**z["clock"])
                         if x % 4096 in parents)
    print(json.dumps(dict(max_original_clock=bound, deficit=2, patterns=patterns,
                          binary_lifts=lifted, binary_parents=by_parent,
                          newly_covered_mod9_lifts=mixed,
                          remaining_from_depth12_at_combined_modulus=
                              old["combined_classes_remaining"]*p2[bound-12]-mixed,
                          combined_modulus=9*p2[bound],
                          deficit_four_pairs=four,
                          combined_binary_lifts_at_modulus_2_to_22=len(all_lifts),
                          combined_mod9_lifts_at_width_22=len(all_lifts)*len(survivors9)),
                     separators=(",", ":")))


if __name__ == "__main__":
    main()
