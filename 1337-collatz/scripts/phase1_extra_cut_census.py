"""Complete the three outstanding nonzero-root scans."""
import json
from phase1_clock03_cut_census import census

def union(rows):
    common = max(row[6] for row in rows)
    costs = {}
    for _, _, cost, _, _, k0, km, _ in rows:
        for k in range(k0, common, km):
            costs[k] = min(cost, costs.get(k, cost))
    hist = {offset: sum(n == offset for n in costs.values())
            for offset in sorted(set(costs.values()))}
    return {"common_k_mod": common, "minimum_offsets": hist,
            "uncovered": common-len(costs)}

def main():
    data = census(((4, 0), (4, 1), (5, 2)))
    c = data["cases"]
    data["clock5_EEO_union"] = union(c[0]["tail_selectors"] + c[1]["tail_selectors"])
    data["clocks6_EOO_and13_OEE_union"] = union(c[2]["tail_selectors"])
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
