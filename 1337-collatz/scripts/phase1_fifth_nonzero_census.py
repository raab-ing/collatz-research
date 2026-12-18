"""Exact signed terminal census of nonzero targets at five letters after the negative-five lock."""
from fractions import Fraction as Q
from itertools import product
import json

C3 = (-6, -9, -4)
C11 = (-16, -24, -36, -54, -81, -40, -60, -90, -135, -67, -33)
A = (0, -4, -6, -9)
STOP = 528
LO, HI = -181, 361

def forward(x, letter):
    return (x+1)/2 if letter == "E" else 3*x/2

def inverse(x, letter):
    return 2*x-1 if letter == "F" else 2*x/3

def main():
    rows = []
    lookup = {}
    exceptional_fractional = []
    nonperiodic = {}
    known = set(C3+C11+(0,))
    for phase, center in enumerate(C3):
        for tail in product("EO", repeat=4):
            word = ("O" if phase == 1 else "E") + "".join(tail)
            y = Q(center)
            for a in word:
                y = forward(y, a)
            for tup in product("FG", repeat=5):
                rev = "".join(tup)
                r = y
                for a in rev:
                    r = inverse(r, a)
                c = word.count("O")-rev.count("G")
                rows.append([phase, word, rev, str(r), c])
                if r.denominator != 1:
                    for t in range(phase, 4, 3):
                        b = 2+t-(t+1)//3
                        if 3**max(0,-b-c) == r.denominator:
                            exceptional_fractional.append([t,word,rev,str(r),c])
                    continue
                r = int(r)
                if r == 0:
                    continue  # the absorbing target needs a different cutoff
                if r == center and c == 0:
                    continue
                lookup.setdefault((phase, r), []).append((word,rev,c))
                if r < 0 and r not in known:
                    trajectory = [r]
                    for _ in range(100):
                        x = trajectory[-1]
                        if x in known:
                            break
                        trajectory.append((x+1)//2 if x%2 else 3*x//2)
                    nonperiodic[r] = trajectory

    fractional_tags = []
    lookup_fractions = {}
    for t,word,rev,r,c in exceptional_fractional:
        lookup_fractions.setdefault((t,Q(r)), []).append((word,rev,c))
    finite, persistent = [], {}
    visits = 0
    for a in A:
        for ell in range(LO,HI+1):
            d = 3**max(0,-ell)
            x = a*d-3**max(0,ell)
            q = 0
            for t in range(STOP):
                visits += 1
                if x % 2:
                    x = (x+d)//2
                else:
                    q += 1
                    x //= 2
                    if d > 1:
                        d //= 3
                    else:
                        x *= 3
                b = 2+t-(t+1)//3
                if d > 1:
                    if t < 4:
                        for word,rev,c in lookup_fractions.get((t,Q(x,d)),()):
                            if q == b+c-ell:
                                fractional_tags.append([t,word,rev,a,ell])
                    continue
                for word,rev,c in lookup.get((t%3,x),()):
                    if q != b+c-ell:
                        continue
                    if x in C3:
                        key = (word,rev,x,c,a,ell)
                        persistent.setdefault(key,t)
                    else:
                        finite.append([t,word,rev,x,c,a,ell])
    clock302_tags = []
    for a in A:
        for ell in range(-101,39):
            d=3**max(0,-ell)
            x=a*d-3**max(0,ell)
            q=0
            for _ in range(303):
                if x%2:
                    x=(x+d)//2
                else:
                    q+=1
                    x//=2
                    if d>1:
                        d//=3
                    else:
                        x*=3
            if x==0:
                for c in (0,-1):
                    if q==203+c-ell:
                        clock302_tags.append([a,ell,c])
    print(json.dumps({"clock_limit_exclusive":STOP, "ell_range":[LO,HI],
        "visits":visits, "first_omitted_bound_fails":
            3**16*2048**3 > 17744*(33*16+34)*2187**3,
        "rows":rows,"exceptional_fractional":exceptional_fractional,
        "fractional_tags":fractional_tags,"clock302_zero_target_tags":sorted(clock302_tags),"nonperiodic_paths":nonperiodic,
        "persistent":sorted([t,*key] for key,t in persistent.items()),
        "finite":sorted(finite)},separators=(",",":")))

if __name__ == "__main__":
    main()
