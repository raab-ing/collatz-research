"""Fast endpoint-preserving renewal graph scan through length 27."""

from __future__ import annotations

import json
import time
from collections import defaultdict

from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers

LENGTHS = [5, 7, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27]


def build_nodes():
    nodes = {}
    counts = {}
    for length in LENGTHS:
        count = 0
        for bits in iter_first_crossing_words(length):
            word = "".join(map(str, bits))
            r = necklace_realizers(bits)[0]
            nodes[(length, word)] = {
                "x": r.x,
                "y": r.y,
                "margin": r.x - r.y,
                "bits": bits,
            }
            count += 1
        counts[length] = count
    return nodes, counts


def scan_edges(nodes):
    edges = []
    for (length, word), z in nodes.items():
        bits = z["bits"]
        states = []
        value = z["x"]
        for bit in bits:
            value = (3 * value + 1) // 2 if bit else value // 2
            states.append(value)
        for cut in range(1, length - 1):
            suffix_length = length - cut
            suffix = word[cut:]
            target = nodes.get((suffix_length, suffix))
            if target is None:
                continue
            if states[cut - 1] == target["x"]:
                edges.append({
                    "parent": word,
                    "suffix": suffix,
                    "cut": cut,
                    "uplift": word[:cut],
                    "x_parent": z["x"],
                    "x_suffix": target["x"],
                    "endpoint": z["y"],
                    "margin_parent": z["margin"],
                    "margin_suffix": target["margin"],
                    "length": length,
                })
    return edges


def chain_summary(nodes, edges):
    children = defaultdict(list)
    for edge in edges:
        children[(len(edge["suffix"]), edge["suffix"])].append(edge)
    memo = {}

    def best(key):
        if key in memo:
            return memo[key]
        options = children.get(key, [])
        if not options:
            memo[key] = [key]
            return memo[key]
        memo[key] = [key] + max((best((e["length"], e["parent"])) for e in options), key=len)
        return memo[key]

    deepest = []
    lowest_margin_with_parent = []
    for key, z in nodes.items():
        chain = best(key)
        deepest.append({"length": len(chain), "margin": z["margin"], "x": z["x"], "word": key[1], "chain": [w for _, w in chain]})
        if children.get(key):
            lowest_margin_with_parent.append({"margin": z["margin"], "x": z["x"], "y": z["y"], "word": key[1], "parent_count": len(children[key])})
    deepest.sort(key=lambda z: (-z["length"], z["margin"]))
    lowest_margin_with_parent.sort(key=lambda z: z["margin"])
    return deepest[:50], lowest_margin_with_parent[:50]


if __name__ == "__main__":
    start = time.time()
    nodes, counts = build_nodes()
    edges = scan_edges(nodes)
    deepest, lowest = chain_summary(nodes, edges)
    result = {
        "lengths": LENGTHS,
        "counts": counts,
        "node_count": len(nodes),
        "edge_count": len(edges),
        "endpoint_mismatches": sum(1 for e in edges if nodes[(e["length"], e["parent"])]["y"] != nodes[(len(e["suffix"]), e["suffix"])]["y"]),
        "margin_nondecreasing": sum(1 for e in edges if e["margin_parent"] >= e["margin_suffix"]),
        "max_chain_length": max(z["length"] for z in deepest),
        "deepest_chains": deepest,
        "lowest_margin_nodes_with_parents": lowest,
        "seconds": time.time() - start,
    }
    with open("data/cst-endpoint-renewal-graph-5-27.json", "w") as handle:
        json.dump({"summary": result, "edges": edges}, handle)
    print(json.dumps({k: v for k, v in result.items() if k not in ("deepest_chains", "lowest_margin_nodes_with_parents")}, indent=2))
    print("deepest")
    for row in deepest[:10]:
        print(row)
    print("lowest")
    for row in lowest[:10]:
        print(row)
