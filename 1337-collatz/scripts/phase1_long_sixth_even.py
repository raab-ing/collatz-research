"""Long sixth-even alternate-parent signed targets and exact first-hit clocks."""
from itertools import product
from fractions import Fraction as Q
import json
from phase1_fifth_nonzero_census import A, C3, C11, forward, inverse

LIMIT = 429

def main():
    rows = []
    lookup = {}
    for phase, center in enumerate(C3):
        for tail in product("EO", repeat=4):
            suffix = ("O" if phase == 1 else "E")+"".join(tail)+"E"
            x = Q(center)
            for letter in suffix:
                x = forward(x,letter)
            for tail2 in product("FG",repeat=5):
                rev = "G"+"".join(tail2)
                y = x
                for letter in rev:
                    y = inverse(y,letter)
                    if y.denominator%3 == 0:
                        break
                else:
                    if y.denominator != 1:
                        raise ArithmeticError("dyadic denominator did not clear")
                    r = int(y)
                    c = suffix.count("O")-rev.count("G")
                    rows.append([phase,suffix,rev,r,c])
                    lookup.setdefault((phase,r),[]).append((suffix,rev,c))
    target_paths = {}
    for r in sorted({r for _,_,_,r,_ in rows}):
        chain = [r]
        for _ in range(27):
            n = chain[-1]
            if n in C3+C11+(0,):
                break
            chain.append((n+1)//2 if n%2 else 3*n//2)
        target_paths[r] = chain
    finite, persistent = [], {}
    lo = min(2+t-(t+1)//3+c-(t+1) for phase,_,_,_,c in rows
             for t in range(phase,LIMIT,3))
    hi = max(2+t-(t+1)//3+c for phase,_,_,_,c in rows
             for t in range(phase,LIMIT,3))
    for a in A:
        for ell in range(lo,hi+1):
            den = 3**max(0,-ell)
            x = a*den-3**max(0,ell)
            q = 0
            for t in range(LIMIT):
                if x%2:
                    x = (x+den)//2
                else:
                    q += 1
                    x //= 2
                    if den > 1:
                        den //= 3
                    else:
                        x *= 3
                if den != 1:
                    continue
                for suffix,rev,c in lookup.get((t%3,x),()):
                    if q != 2+t-(t+1)//3+c-ell:
                        continue
                    key = (suffix,rev,x,c,a,ell)
                    if x in C3:
                        persistent.setdefault(key,t)
                    else:
                        finite.append([t,*key])
    print(json.dumps({"prefix_rows":rows,"target_paths":target_paths,
        "clock_limit_exclusive":LIMIT,"ell_range":[lo,hi],
        "cutoff_comparison":3**13*2048**3 > 2064*(33*13+34)*2187**3,
        "finite":sorted(finite),
        "persistent":sorted([t,*row] for row,t in persistent.items())},separators=(",",":")))

if __name__ == "__main__":
    main()
