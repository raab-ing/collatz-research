#!/usr/bin/env python3
"""Finite independent check of the small-even integer offset barriers."""
from itertools import combinations_with_replacement
import json


def offset(a, positions):
    return sum(2**(j+i)*3**(a-j) for i,j in enumerate(positions))


def main():
    max_a = 14
    counts = []
    for e in range(1,6):
        full, isolated, originals = 0,0,0
        for a in range(max_a+1):
            layers = []
            for k in range(1,e):
                p, modulus = a+k,3**(a+k)
                high = {}
                for ss in combinations_with_replacement(range(p+1),e-k):
                    B = offset(p,ss)
                    t = B % modulus
                    high[t] = max(B,high.get(t,-1))
                layers.append((modulus,high))
            for ss in combinations_with_replacement(range(a+1),e-1):
                B = offset(a,(0,)+ss)
                originals += 1
                okay = any(high.get(B % mod,-1)>B for mod,high in layers)
                full += okay
                isolated += okay and bool(ss) and ss[0]>0
        if (e <= 3 and full) or (e <= 4 and isolated):
            raise ArithmeticError(("small-even barrier failed", e,full,isolated))
        counts.append([e,originals,full,isolated])
    sharp = [offset(0,(0,0,0,0)),offset(1,(0,0,0)),
             offset(1,(0,1,1,1,1)),offset(2,(0,0,1,1))]
    if sharp != [15,21,63,99]:
        raise ArithmeticError(("sharp witnesses changed",sharp))
    print(json.dumps(dict(max_actual_odd_count=max_a,
                          count_fields=["evens","originals","positive","positive_after_isolated"],
                          counts=counts,sharp_numerators=sharp),separators=(",",":")))


if __name__ == "__main__":
    main()
