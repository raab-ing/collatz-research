"""Physical fourth-letter classification, using the published signed tag census."""
import json
from pathlib import Path
from itertools import product
from phase1_clock03_cut_census import census

ROOT = Path(__file__).resolve().parent.parent
def load(name):
    return json.loads((ROOT/"results"/name).read_text())

def main():
    # Previously unresolved strong or large-grade roots.
    new = census([(3,0),(5,0),(5,1)] + [(ell,h) for ell in range(6,14) for h in range(3)])
    profiles = {}
    for data in [new, load("phase1-clock03-cut-census.json"), load("phase1-extra-cut-census.json")]:
        for case in data["cases"]:
            profiles[(case["ell"],case["h"])] = case["tail_selectors"]
    signed = load("phase1-fourth-switched-step.json")
    low = {(-4,0):17, (-6,1):11, (-6,2):2, (-9,2):5}
    inherited = {(-4,2),(-6,5)}
    no_capped_merger = []
    every_cofactor = []
    conditional_cofactor = []
    for t in range(37):
        for tail in product("EO", repeat=3):
            s = ("O" if t%3 == 1 else "E")+"".join(tail)
            e = (t+1)//3 + s.count("E")
            tags = {tuple(r[-2:]) for r in signed["finite"] if r[0] == t and r[1] == s}
            tags |= {tuple(r[-2:]) for r in signed["persistent"]
                     if r[1] == s and t >= r[0] and (t-r[0])%3 == 0}
            constants, residue_costs = [], []
            for a,ell in sorted(tags-inherited):
                clearance = e-1+ell
                if a == 0:
                    constants.append((0,clearance))
                elif (a,ell) in low:
                    constants.append((1,clearance-low[(a,ell)]))
                elif ell <= 13:
                    h = {-4:0,-6:1,-9:2}[a]
                    for j,d,cost,f,q,k0,km,w in profiles[(ell,h)]:
                        residue_costs.append((clearance+cost,k0,km))
                # ell >= 14 cannot reach the necessary trit cut at this cap.
            baseline = min(constants, default=None)
            if baseline is not None:
                residue_costs = [(c,r,m) for c,r,m in residue_costs if (1,c)<baseline]
            kmod = max((m for c,r,m in residue_costs), default=1)
            costs = {}
            for c,r,m in residue_costs:
                for k in range(r,kmod,m):
                    costs[k]=min(costs.get(k,c),c)
            counts = {}
            if baseline is not None and kmod-len(costs):
                counts[baseline] = kmod-len(costs)
            for c in costs.values():
                counts[(1,c)] = counts.get((1,c),0)+1
            meta = {"clock":t,"suffix":s,"original_evens":e,
                    "eligible":sum(counts.values()),"common_k_mod":kmod,
                    "baseline":baseline,
                    "added_selectors":sorted(set(residue_costs)),
                    "minimum_counts":[[slope,offset,count] for (slope,offset),count
                                      in sorted(counts.items())]}
            if not counts:
                no_capped_merger.append([t,s])
            elif meta["eligible"] == kmod:
                every_cofactor.append(meta)
            else:
                conditional_cofactor.append(meta)
    print(json.dumps({"new_root_checks":new["cases"],
        "all_cells_count":37*8,"no_capped_merger":no_capped_merger,
        "every_cofactor":every_cofactor,"conditional_cofactor":conditional_cofactor},separators=(",",":")))

if __name__ == "__main__":
    main()
