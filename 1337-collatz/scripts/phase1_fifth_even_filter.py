"""Check the modulo-three filter against the fourth-departure census."""
from itertools import product
import json

def u_remainder(phase, word):
    a = (-6,-9,-4)[phase] % 3
    for x in word:
        a = 0 if x == "O" else 2*(a+1)%3
    return a

with open("results/phase1-fourth-physical-census.json") as f:
    fourth = json.load(f)
for name in ("no_capped_merger", "conditional_cofactor", "every_cofactor"):
    counts = [0]*3
    for row in fourth[name]:
        t,suffix = row if isinstance(row,list) else (row["clock"],row["suffix"])
        counts[u_remainder(t%3,suffix)] += 1
    print(name,counts)
for phase in range(3):
    live = []
    for tail in product("EO",repeat=3):
        w = ("O" if phase == 1 else "E")+"".join(tail)
        if u_remainder(phase,w) == 2:
            live.append(w+"E")
    print(phase," ".join(live))
