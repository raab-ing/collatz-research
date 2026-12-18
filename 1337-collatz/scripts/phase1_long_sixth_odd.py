"""Long sixth-odd signed targets and absorbing clocks (exact integer arithmetic)."""
from itertools import product
from fractions import Fraction as Q
import json
from phase1_absorbing_long_clocks import first_zero, saving
from phase1_fifth_nonzero_census import A, C3, C11, forward, inverse

LIMIT = 462
MAX_CLOCK = 1200

def main():
    rows = []
    lookup = {}
    for phase, center in enumerate(C3):
        for tail in product("EO", repeat=4):
            suffix = ("O" if phase == 1 else "E")+"".join(tail)+"O"
            x = Q(center)
            for letter in suffix:
                x = forward(x,letter)
            for tail2 in product("FG",repeat=5):
                rev = "F"+"".join(tail2)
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
                    if r:
                        lookup.setdefault((phase,r),[]).append((suffix,rev,c))
    target_paths = {}
    for r in sorted({r for _,_,_,r,_ in rows}):
        chain = [r]
        for _ in range(60):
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
    zero_rows = sorted({(phase,suffix,c) for phase,suffix,_,r,c in rows if r == 0})
    abs_rows, small = absorbing(zero_rows)
    print(json.dumps({"prefix_rows":rows,"target_paths":target_paths,
        "clock_limit_exclusive":LIMIT,"ell_range":[lo,hi],
        "cutoff_comparison":3**14*2048**3 > 6624*(33*14+34)*2187**3,
        "absorbing_rows":abs_rows,"small_nonzero_seeds":small,
        "finite":sorted(finite),
        "persistent":sorted([t,*row] for row,t in persistent.items())},separators=(",",":")))

def absorbing(zero_rows):
    # The fourth row group is the inherited fifth-odd seed condition.
    branches = sorted(set(zero_rows) | {(2,"EEEEOO",-1),(2,"EEEEOO",0)})
    hits = {}
    max_r = MAX_CLOCK//3
    for a in A:
        for ell in range(-max_r-4,2*max_r+7):
            if (a == 0 and ell < 0) or (a and ell >= 6):
                continue
            hit = first_zero(a,ell,MAX_CLOCK+1)
            if hit is None:
                continue
            d,e0 = hit
            for phase,suffix,c in branches:
                r = e0+c-ell+(phase == 0)
                t = 3*r+phase
                if not 75 <= t <= MAX_CLOCK or d > t+1:
                    continue
                cost = [0,r+4+ell] if a == 0 else [1,r+4+ell-saving(a,ell)]
                hits.setdefault((phase,suffix,t),[]).append([a,ell,c,d,e0,cost])
    out = []
    for phase,suffix in sorted({(p,s) for p,s,_ in branches}):
        rows = []
        wins = 0
        for (p,s,t),tags in sorted(hits.items()):
            if (p,s) == (phase,suffix):
                best = min(row[-1] for row in tags)
                if suffix != "EEEEEO" or best < [1,t//3-6]:
                    wins += 1
                rows.append([t,best,sorted(tags)])
        out.append({"phase":phase,"suffix":suffix,"hit_clocks":len(rows),
                    "improved_clocks":wins,"rows":rows})
    small = []
    for a in (-4,-6,-9):
        for ell in range(6):
            x = a-3**ell
            path = [x]
            for _ in range(19):
                if x in C3+C11+(0,):
                    break
                x = (x+1)//2 if x%2 else 3*x//2
                path.append(x)
            if x not in C3+C11+(0,):
                raise ArithmeticError(("unresolved small seed",a,ell))
            small.append([a,ell,path])
    return out, small

if __name__ == "__main__":
    main()
