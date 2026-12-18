"""Exact first-slope crossings at the sixth-fall shifted anchor 4Z."""

import json


def case(h, even_cap, odd_cap):
    c = 2 * 3 ** (h - 1) - 1
    if c < odd_cap:
        raise ValueError("the deep-reserve class does not determine legality")
    modulus = 3**odd_cap
    root = 4 * (1 - pow((modulus + 1) // 2, c, modulus)) % modulus
    power3 = [3**q for q in range(odd_cap + 1)]
    best = None
    visited = 0

    def walk(u, m, e, q, word):
        nonlocal best, visited
        visited += 1
        # Initial homogeneous slope relative to Z is 4.
        if (4 << (e + q)) < power3[q]:
            candidate = (e, q, word)
            if best is None or candidate < best:
                best = candidate
            return
        if e < even_cap:
            walk((2 * u - 1) % m, m, e + 1, q, word + "F")
        if q < odd_cap and u % 3 == 0:
            walk((2 * (u // 3)) % (m // 3), m // 3, e, q + 1, word + "G")

    walk(root, modulus, 0, 0, "")
    result = {
        "h": h, "even_cap": even_cap, "odd_cap": odd_cap,
        "root_residue": root, "visited_prefixes": visited, "first": None,
    }
    if best is not None:
        e, q, word = best
        a, b, d = 4, 0, 1
        for letter in word:
            a *= 2
            if letter == "F":
                b = 2 * b + d
            else:
                b *= 2
                d *= 3
        result["first"] = {
            "even": e, "odd": q, "word": word,
            "endpoint": {"coefficient": a, "subtract": b, "denominator": d},
        }
    return result


if __name__ == "__main__":
    records = [case(h, 25, 47) for h in range(4, 24)]
    records.append(case(23, 32, 59))
    print(json.dumps(records, indent=2))
