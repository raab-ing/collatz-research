"""Compose exact short-clock fifth-site minima from the signed and physical censuses."""
from itertools import product
import json
from pathlib import Path

from phase1_absorbing_long_clocks import first_zero, saving

ROOT = Path(__file__).resolve().parent.parent

def load(name):
    return json.loads((ROOT / "results" / (name + ".json")).read_text())

def cost_profile(baseline, selectors):
    modulus = max((m for cost, r, m in selectors), default=1)
    overrides = {}
    for cost, r, m in selectors:
        for k in range(r, modulus, m):
            overrides[k] = min(overrides.get(k, cost), cost)
    return modulus, overrides

def main():
    signed = load("phase1-fifth-nonzero-census")
    fourth = load("phase1-fourth-physical-census")
    profiles = {}
    for cases in (fourth["new_root_checks"], load("phase1-clock03-cut-census")["cases"],
                  load("phase1-extra-cut-census")["cases"]):
        for case in cases:
            profiles[case["ell"], case["h"]] = case["tail_selectors"]
    zero = {}
    for a in (0,-4,-6,-9):
        for ell in range(-25,52):
            hit = first_zero(a, ell, 75)
            if hit is None:
                continue
            d, even = hit
            for c in (0,-1):
                r = even + c - ell
                t = 3*r + 2
                if 0 <= t <= 74 and d <= t+1 and -r-1 <= ell <= 2*r+3:
                    zero.setdefault(t, set()).add((a,ell))
    fourth_rows = {(m["clock"],m["suffix"]): m
                   for key in ("every_cofactor","conditional_cofactor") for m in fourth[key]}
    rows = []
    totals = {"none":0,"all":0,"partial":0}
    forced = 0
    for t in range(75):
        for tail in product("EO", repeat=4):
            s = ("O" if t%3 == 1 else "E") + "".join(tail)
            e = (t+1)//3 + s.count("E")
            tags = {tuple(row[-2:]) for row in signed["finite"] if row[:2] == [t,s]}
            tags |= {tuple(row[-2:]) for row in signed["persistent"]
                     if row[1] == s and t >= row[0] and (t-row[0])%3 == 0}
            if s == "EEEEO" and t%3 == 2:
                tags |= zero.get(t, set())
            constants, selectors = [], []
            for a,ell in sorted(tags - {(-4,2),(-6,5)}):
                clear = e-1+ell
                if a == 0:
                    if ell < 0:
                        raise ValueError(("unclassified zero label", t,s,a,ell))
                    constants.append((0,clear))
                elif ell <= 2:
                    constants.append((1,clear-saving(a,ell)))
                elif (a,ell) == (-9,3) and (t,s) == (8,"EOOEE"):
                    if (-9,2) not in tags:
                        raise ValueError("missing dominating clock-8 tag")
                elif ell <= 13:
                    for _,_,cost,_,_,k0,km,_ in profiles[ell,{-4:0,-6:1,-9:2}[a]]:
                        selectors.append((1,clear+cost,k0,km))
            cap = 18+e
            baseline = min((v for v in constants if v <= (1,cap)), default=None)
            selectors = sorted({(c,r,m) for slope,c,r,m in selectors
                                if c <= cap and (baseline is None or (slope,c) < baseline)})
            modulus, overrides = cost_profile(baseline, selectors)
            counts = {}
            for c in overrides.values():
                counts[1,c] = counts.get((1,c),0) + 1
            if baseline is not None and len(overrides) < modulus:
                counts[baseline] = modulus-len(overrides)
            eligible = sum(counts.values())
            totals["none" if not eligible else "all" if eligible == modulus else "partial"] += 1
            residue = 0
            for letter in s[:-1]:
                residue = 0 if letter == "O" else 2*(residue+1)%3
            if t <= 36 and s[-1] == "E" and not residue:
                fourth_row = fourth_rows.get((t,s[:-1]), {})
                old_base = fourth_row.get("baseline")
                old_base = None if old_base is None else (old_base[0],old_base[1]+1)
                old_m, old_over = cost_profile(old_base, [(c+1,r,m) for c,r,m in
                                                  fourth_row.get("added_selectors",[])])
                for k in range(max(old_m,modulus)):
                    want = (1,old_over[k%old_m]) if k%old_m in old_over else old_base
                    have = (1,overrides[k%modulus]) if k%modulus in overrides else baseline
                    if want != have:
                        raise ValueError(("forced predecessor mismatch",t,s,k,want,have))
                forced += 1
            rows.append([t,s,e,modulus,eligible,baseline,selectors,
                         [[a,b,n] for (a,b),n in sorted(counts.items())]])
    print(json.dumps({"totals":totals,"forced_predecessor_agreements":forced,
        "zero_target_tags":[[t,sorted(tags)] for t,tags in sorted(zero.items())],
        "rows":rows},separators=(",",":")))

if __name__ == "__main__":
    main()
