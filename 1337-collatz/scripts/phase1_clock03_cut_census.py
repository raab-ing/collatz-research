"""Capped clock-zero/three phase-1 cut census and exact cofactor classes."""
import json

M = 3**17
V0 = (-pow(8, -1, M)) % M
ODD_CAP = 80
SHORT_CLOCK = 3610

def first_paid_or_frontiers(x, good, f_cap):
    """Labels modulo the remaining known trits; stop before reading digit 18."""
    words = []
    paid = []
    powers = [3**(17-i) for i in range(18)]

    def go(r, f, q, word):
        if good[f][q]:
            paid.append(word)
            return
        if q == 17:
            words.append(word)
            return
        if r % 3 == 0:
            go((2*r//3) % powers[q+1], f, q+1, word+"G")
        if f < f_cap and r % 3 != 1:
            go((2*r-1) % powers[q], f+1, q, word+"F")

    go(x % M, 0, 0, "")
    return paid, words

def first_hit(d, target):
    """Deterministic reflected *forward* shortcut from cut to cycle root."""
    f = q = 0
    for i in range(SHORT_CLOCK+1):
        if d == target:
            return [f, q]
        if not d or i == SHORT_CLOCK:
            return None
        if d % 2:
            d = (d-1)//2
            f += 1
        else:
            d = 3*d//2
            q += 1

def tail_classes(shift, d, f_cap, good, prefixes):
    classes = []
    for prefix in prefixes:
        a, b = 2**shift*M, 2**shift*V0-d
        for letter in prefix:
            if letter == "G":
                a, b = 2*a//3, 2*b//3
            else:
                a, b = 2*a, 2*b-1
        f, q = prefix.count("F"), prefix.count("G")

        def go(a, b, f, q, k0, km, word):
            if good[f][q]:
                classes.append([f, q, k0, km, word])
                return
            if q == ODD_CAP:
                return
            # Before reading a new digit, X=a*k+b with 3 not dividing a.
            r = (-b*pow(a, -1, 3)) % 3
            go(2*a, 2*(a*r+b)//3, f, q+1, k0+km*r, 3*km, word+"G")
            if f < f_cap:
                go(2*a, 2*b-1, f+1, q, k0, km, word+"F")

        if q == 17:
            go(a, b, f, q, 0, 1, prefix)
        else:
            # First-stage sign already pays on all lifts of the 17-trit class.
            classes.append([f, q, 0, 1, prefix])
    return sorted(classes)

def census(inputs):
    cases = []
    for ell, h in inputs:
        rows = []
        classes = []
        for j in range((ell+2-h)//2, 20-ell):
            grade = 2*j-ell-1+h
            dmax = 4*3**grade//2**grade
            f_cap = 19-ell-j
            shift = j+ell+1
            good = [[2**(shift+f+q)<24*3**q for q in range(ODD_CAP+1)]
                    for f in range(f_cap+1)]
            possible = []
            for d in range(4, dmax+1, 2):
                paid, front = first_paid_or_frontiers(2**shift*V0-d, good, f_cap)
                if not paid and not front:
                    continue
                hit = first_hit(d, 4*3**h//2**h)
                reachable = hit is not None and hit[1]-2*hit[0] == ell+1-2*j
                possible.append({"D": d, "hit": hit, "reachable": reachable,
                                 "paid_count": len(paid), "front": front})
                if reachable:
                    classes.extend([j, d, j+row[0], *row]
                                   for row in tail_classes(shift, d, f_cap, good, paid+front))
            rows.append({"j": j, "D_max": dmax, "frontier": possible})
        max_k_mod = max((row[6] for row in classes), default=1)
        costs = {}
        for _, _, cost, _, _, k0, km, _ in classes:
            for k in range(k0, max_k_mod, km):
                costs[k] = min(cost, costs.get(k, cost))
        histogram = {c: sum(x == c for x in costs.values()) for c in sorted(set(costs.values()))}
        cases.append({"ell": ell, "h": h, "cuts": rows,
                      "tail_selectors": sorted(classes), "common_k_mod": max_k_mod,
                      "min_remaining_even_offset_counts": histogram,
                      "uncovered_count": max_k_mod-len(costs)})
    return {"v_base": V0, "first_modulus": M, "cases": cases}

def main():
    print(json.dumps(census(((3, 1), (4, 2))), indent=2))

if __name__ == "__main__":
    main()
