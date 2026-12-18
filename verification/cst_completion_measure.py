"""Exact fixed-prefix completion measures for coefficient-positive lattice paths."""

import json
import math
import multiprocessing as mpc
import time

from cst_inverse_rotation_law import inverse_residue

ALPHA = math.log2(3)


def min_positive_weight(pos):
    return int(pos / ALPHA) + 1 if pos else 0


def positive_prefix(bits):
    weight = 0
    for pos, bit in enumerate(bits, 1):
        weight += bit
        if 3 ** weight < 2 ** pos:
            return False
    return True


def positive_prefixes(length):
    out = []
    for mask in range(1 << length):
        bits = tuple((mask >> (length - 1 - i)) & 1 for i in range(length))
        if positive_prefix(bits):
            out.append(bits)
    return out


def backward_completion_rows(length, targets):
    """Exact completion counts F(pos,w) for every requested absolute position.

    F(pos,w) is the number of suffixes through the final length that keep the
    lattice path positive, starting at position pos with accumulated weight w.
    """
    minw = [min_positive_weight(pos) for pos in range(length + 2)]
    following = [1] * (length + 2)
    rows = {}
    for pos in range(length - 1, -1, -1):
        need = minw[pos + 1]
        cur = [0] * (pos + 2)
        for weight in range(pos + 1):
            value = 0
            if weight >= need:
                value += following[weight]
            if weight + 1 >= need:
                value += following[weight + 1]
            cur[weight] = value
        if pos in targets:
            rows[pos] = cur
        following = cur
    return rows


def completion_distribution(length, prefix_length):
    rows = backward_completion_rows(length, {0, prefix_length})
    total = sum(rows[0][:1])  # F(0,0)
    total = rows[0][0]
    state_row = rows[prefix_length]
    prefixes = positive_prefixes(prefix_length)
    entries = []
    integer_sum = 0
    for bits in prefixes:
        weight = sum(bits)
        count = state_row[weight]
        integer_sum += count
        entries.append({
            "prefix": "".join(map(str, bits)),
            "weight": weight,
            "inverse_residue": inverse_residue(bits),
            "count": count,
            "fraction": count / total,
        })
    return {
        "length": length,
        "prefix_length": prefix_length,
        "positive_count": total,
        "prefix_count_sum": integer_sum,
        "sum_matches_positive_count": integer_sum == total,
        "entries": entries,
    }


def cylinder_consistency(length, max_prefix_length=8):
    """Exact consistency checks between parent and child completion masses.

    Counts rather than floating fractions are compared.  For every positive
    parent prefix, the masses of its valid one-bit children must sum exactly
    to the parent mass because both are normalized by the same positive count.
    """
    rows = backward_completion_rows(length, set(range(max_prefix_length + 1)))
    failures = []
    checked = 0
    for r in range(1, max_prefix_length):
        parents = positive_prefixes(r)
        children = {}
        for bits in positive_prefixes(r + 1):
            children.setdefault(bits[:-1], []).append(bits)
        for parent in parents:
            checked += 1
            parent_count = rows[r][sum(parent)]
            child_sum = sum(rows[r + 1][sum(child)] for child in children.get(parent, []))
            if child_sum != parent_count:
                failures.append({
                    "prefix_length": r,
                    "prefix": "".join(map(str, parent)),
                    "parent_count": str(parent_count),
                    "child_count_sum": str(child_sum),
                })
    return {"checked_parents": checked, "failures": failures}


def one_length(length):
    return {
        "length": length,
        "distributions": [completion_distribution(length, r) for r in range(3, 9)],
    }


def main():
    lengths = [100, 300, 1000, 2000]
    start = time.time()
    with mpc.Pool(processes=min(4, len(lengths))) as pool:
        rows = pool.map(one_length, lengths)
    out = {
        "schema": "cst-positive-completion-measure/v1",
        "theorem": "For an actually positive prefix, its number of positive completions depends only on prefix length and weight, not on the positions of its one bits.",
        "lengths": lengths,
        "rows": rows,
        "seconds": time.time() - start,
    }
    # Add compact r=3 ratio summary.
    summary = []
    for row in rows:
        dist = next(d for d in row["distributions"] if d["prefix_length"] == 3)
        entries = {e["prefix"]: e for e in dist["entries"]}
        summary.append({
            "length": row["length"],
            "ratio_111_to_110": entries["111"]["count"] / entries["110"]["count"],
            "fraction110": entries["110"]["fraction"],
            "fraction111": entries["111"]["fraction"],
        })
    out["r3_summary"] = summary
    out["cylinder_consistency"] = [
        dict({"length": length}, **cylinder_consistency(length, 8))
        for length in lengths
    ]
    path = "data/cst-positive-completion-measure.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"r3_summary": summary, "seconds": out["seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
