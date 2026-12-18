"""Exact finite residue checks for two later rebound witnesses."""

import json


def first_passages(root, r, cap):
    todo = [(root, 0, 0, "")]
    visited, matches = 0, []
    while todo:
        u, e, q, word = todo.pop()
        visited += 1
        if q >= r and 3 ** (q - r) > 2 ** (e + q - r):
            matches.append(word)
            continue
        if e < cap:
            todo.append((2 * u - 1, e + 1, q, word + "F"))
        if u % 3 == 0:
            todo.append((2 * u // 3, e, q + 1, word + "G"))
    return {"nodes": visited, "first_passages": sorted(matches)}


def record(k, r, word):
    modulus = 3**14
    z = (1 - pow(pow(2, -1, modulus), k, modulus)) % modulus
    # A modular integer representative, not necessarily a positive trajectory.
    roots = [z, 3 * z * pow(2, -1, modulus)]
    value = z * 3**r * pow(2**r, -1, modulus)
    e = q = 0
    for letter in word:
        if letter == "F":
            value = 2 * value - 1
            e += 1
        else:
            if value % 3:
                raise ValueError((k, r, e, q))
            value = 2 * value // 3
            q += 1
    return {
        "k": k, "period": 2 * 3**13, "r": r,
        "two_to_k_mod_3_14": pow(2, k, modulus),
        "witness_word": word, "witness_evens": e, "witness_odds": q,
        "earlier_cap_7": [first_passages(root, j, 7)
                          for j, root in enumerate(roots)],
    }


rows = [record(3088343, 2, "FFFFGFFFGGFGGGGGGGGGGGGG"),
        record(778493, 3, "FFFFFFGGFGFGGGGGGGGGGGGGG")]
print(json.dumps(rows, indent=2))
