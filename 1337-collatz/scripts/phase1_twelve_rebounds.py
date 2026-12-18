"""Clear all dyadic shadows on twelve OEO rebounds and replay the new cycle exit."""
import json

from phase1_minus7_cut import cuts as base_cuts


def clearance():
    h, den, b = -3, 2, 2
    rows = []
    for t in range(37):
        assert abs(h) <= 16*den and h % 2 == 1
        stack = [(h, den, 0)]
        terminals = 0
        tags = {}
        while stack:
            x, d, q = stack.pop()
            if d == 1:
                terminals += 1
                if x == 0:
                    raise ValueError(("zero terminal", t, q))
                if x in (-4, -6, -9):
                    key = (x, b-q)
                    tags[key] = tags.get(key, 0) + 1
                continue
            stack.append((x-d//2, d//2, q))
            if x % 3 == 0:
                stack.append((x//3, d//2, q+1))
        want = {(-4, 2): 1}
        if t >= 12:
            want[(-6, 5)] = 1
        if tags != want:
            raise ValueError((t, tags))
        rows.append([t, terminals, [[a, l, tags[(a, l)]] for a, l in sorted(tags)]])
        if t % 3 == 1:
            h += den
        else:
            h *= 3
            b += 1
        den *= 2
    return rows


def minus_six_tails():
    roots = nodes = max_q = 0
    for j0, d in base_cuts():
        if j0 > 12:
            continue
        j = j0 + 4
        roots += 1
        stack = [(-3*2**j-d, 0, 0)]
        while stack:
            x, f, q = stack.pop()
            nodes += 1
            max_q = max(max_q, q)
            if 2**(j+f+q) <= 3**q or q >= 18:
                raise ValueError(("tail crosses or reaches trit limit", j, d, f, q))
            if f < 16-j:
                stack.append((2*x-1, f+1, q))
            if x % 3 == 0:
                stack.append((2*x//3, f, q+1))
    return {"roots": roots, "tail_nodes": nodes, "max_tail_odds": max_q}


def main():
    n = 1800
    assert 2**50*17**(30+n)*3**37 < 8**30*2**37*18**n
    assert 16**30*18**n > 9*2**50*3**37*17**(30+n)
    assert 9**n > 10*3**37*2**37*8**n
    print(json.dumps({"clearance": clearance(), "minus_six_tails": minus_six_tails()}))


if __name__ == "__main__":
    main()
