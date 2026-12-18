"""Exact short-clock sixth even sites: transport plus alternate-parent search."""
import json
from itertools import product
from phase1_clock03_cut_census import census
from phase1_absorbing_long_clocks import saving
from phase1_fifth_physical_census import load, cost_profile

C3 = (-6, -9, -4)
LABELS = (0, -4, -6, -9)

def alternate_tags(t, suffix):
    # Numerator over the fixed denominator 2^6 for the full inverse prefix.
    num, den = C3[t%3], 1
    for c in suffix:
        num = num+den if c == "E" else 3*num
        den *= 2
    words = []
    for letters in product("FG", repeat=5):
        rev = "G"+"".join(letters)
        r = num
        for c in rev:
            if c == "F":
                r = 2*r-den
            elif r%3:
                break
            else:
                r = 2*r//3
        else:
            if not r%den:
                words.append((r//den,suffix.count("O")-rev.count("G"),rev))
    b, d = 2+t-(t+1)//3, t+1
    tags = []
    if not words:
        return 0, tags
    for a in LABELS:
        for ell in range(b+min(c for _,c,_ in words)-d,
                         b+max(c for _,c,_ in words)+1):
            f = 3**max(0,-ell)
            x, odds = a*f - 3**max(0,ell), 0
            for _ in range(d):
                if x%2:
                    x = (x+f)//2
                else:
                    x //= 2
                    odds += 1
                    if f > 1:
                        f //= 3
                    else:
                        x *= 3
            if f == 1:
                for r,c,rev in words:
                    if x == r and odds == b+c-ell:
                        tags.append([a,ell,r,c,rev])
    return len(words), sorted(tags)

def main():
    new = census([(3,2)])["cases"]
    profiles = {}
    for cases in (new, load("phase1-fourth-physical-census")["new_root_checks"],
                  load("phase1-clock03-cut-census")["cases"],
                  load("phase1-extra-cut-census")["cases"]):
        for case in cases:
            profiles[case["ell"], case["h"]] = case["tail_selectors"]
    totals = {"all":0,"partial":0,"none":0,"changed":0,"newly_paying":0}
    rows = []
    signed_rows = 0
    for t,prefix,e0,m0,p0,b0,s0,_ in load("phase1-fifth-physical-census")["rows"]:
        residue = 0
        for c in prefix:
            residue = 0 if c == "O" else 2*(residue+1)%3
        if residue == 0:
            continue
        suffix, e = prefix+"E", e0+1
        num, tags = alternate_tags(t,suffix)
        signed_rows += num
        constants = [] if b0 is None else [(b0[0],b0[1]+1)]
        selectors = [(c+1,r,m) for c,r,m in s0]
        for a,ell in sorted({(a,ell) for a,ell,*_ in tags}-{(-4,2),(-6,5)}):
            clear = e-1+ell
            if a == 0:
                if ell < 0:
                    raise ValueError(("zero fractional terminal",t,suffix,ell))
                constants.append((0,clear))
            elif ell <= 2:
                constants.append((1,clear-saving(a,ell)))
            elif ell <= 13:
                for _,_,cost,_,_,k0,km,_ in profiles[ell,{-4:0,-6:1,-9:2}[a]]:
                    selectors.append((clear+cost,k0,km))
        cap = 18+e
        baseline = min((v for v in constants if v <= (1,cap)), default=None)
        selectors = sorted({(c,r,m) for c,r,m in selectors
                            if c <= cap and (baseline is None or (1,c) < baseline)})
        mod, over = cost_profile(baseline, selectors)
        oldbase = None if b0 is None else (b0[0],b0[1]+1)
        oldmod, oldover = cost_profile(oldbase, [(c+1,r,m) for c,r,m in s0])
        counts, improvements, gained = {}, 0, 0
        common = max(mod,oldmod)
        for k in range(common):
            prev = (1,oldover[k%oldmod]) if k%oldmod in oldover else oldbase
            now = (1,over[k%mod]) if k%mod in over else baseline
            if now is not None:
                counts[now] = counts.get(now,0)+1
                if prev is None or now < prev:
                    improvements += 1
                    gained += (prev is None)
        eligible = sum(counts.values())
        totals["none" if not eligible else "all" if eligible == common else "partial"] += 1
        totals["changed"] += (improvements > 0)
        totals["newly_paying"] += (p0 == 0 and gained > 0)
        rows.append([t,suffix,e,common,eligible,baseline,selectors,
                     [[u,v,n] for (u,v),n in sorted(counts.items())],
                     improvements,gained,tags])
    print(json.dumps({"counts":totals,"signed_prefix_rows":signed_rows,
                      "new_cut_profile":new,"rows":rows},separators=(",",":")))

if __name__ == "__main__":
    main()
