"""Validate endpoint conservation and Lyapunov decrease on renewal graphs."""

from __future__ import annotations

import json
from fractions import Fraction

from cst_necklace import necklace_realizers
from cst_renewal import endpoint_excess_renewal_decrement, positive_lift_data


def word_data(word: str) -> dict:
    bits = tuple(map(int, word))
    r = necklace_realizers(bits)[0]
    weight = sum(bits)
    power = 3 ** weight
    gap = Fraction((1 << len(bits)) - power, power)
    memory = Fraction(r.q, power)
    margin = r.x - r.y
    return {
        "x": r.x,
        "y": r.y,
        "q": r.q,
        "gap": gap,
        "memory": memory,
        "margin": margin,
        "endpoint_excess": Fraction(margin, gap),
    }


def audit_graph(path: str) -> dict:
    edges = json.load(open(path))
    endpoint_mismatches = []
    margin_violations = []
    excess_violations = []
    decrement_mismatches = []
    min_decrement = None
    max_decrement = None
    min_row = max_row = None
    cache = {}
    for edge in edges:
        rows = {}
        for key in ("parent", "suffix"):
            word = edge[key]
            if word not in cache:
                cache[word] = word_data(word)
            rows[key] = cache[word]
        if rows["parent"]["y"] != rows["suffix"]["y"]:
            endpoint_mismatches.append(edge)
        if rows["parent"]["margin"] >= rows["suffix"]["margin"]:
            margin_violations.append(edge)
        ep = rows["parent"]["endpoint_excess"]
        es = rows["suffix"]["endpoint_excess"]
        if ep >= es:
            excess_violations.append(edge)
        actual = es - ep
        if min_decrement is None or actual < min_decrement:
            min_decrement, min_row = actual, edge
        if max_decrement is None or actual > max_decrement:
            max_decrement, max_row = actual, edge
        lift = positive_lift_data(tuple(map(int, edge["uplift"])))
        try:
            predicted = endpoint_excess_renewal_decrement(
                lift["coefficient"], lift["memory"], rows["suffix"]["memory"], rows["suffix"]["gap"]
            )
        except ValueError:
            decrement_mismatches.append({"edge": edge, "error": "nonpositive remaining gap"})
        else:
            if predicted != actual:
                decrement_mismatches.append({"edge": edge, "predicted": str(predicted), "actual": str(actual)})
    return {
        "edge_count": len(edges),
        "endpoint_mismatches": len(endpoint_mismatches),
        "margin_nondecreasing": len(margin_violations),
        "endpoint_excess_nondecreasing": len(excess_violations),
        "decrement_formula_mismatches": len(decrement_mismatches),
        "min_decrement": str(min_decrement),
        "min_decrement_float": float(min_decrement),
        "min_decrement_edge": min_row,
        "max_decrement": str(max_decrement),
        "max_decrement_float": float(max_decrement),
        "max_decrement_edge": max_row,
    }


if __name__ == "__main__":
    result = audit_graph("data/cst-endpoint-renewal-graph-5-24.json")
    with open("data/cst-endpoint-renewal-lyapunov-audit.json", "w") as handle:
        json.dump(result, handle, indent=2)
    print(json.dumps(result, indent=2))
