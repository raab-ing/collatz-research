"""Classify four signed dyadic terminals via unique odd-denominator orbits."""
import json

T_MAX = 179
CYCLE = (-6, -9, -4)
TARGETS = (0, -4, -6, -9)


def evens(t):
    return (t+1)//3


def numerator_power(t):
    return 2+t-evens(t)


def main():
    d_max = T_MAX+1
    assert 9**60 > 491*8**60
    assert 4*17*3*17**100 < 8*2*18**100
    assert 2**9*17**1018 < 8**18*18**1000
    assert 16*18**100 > 12*17**101
    assert 16**18*18**1000 > 9*2**9*17**1018
    assert 9**100 > 6*8**100
    assert 9**1000 > 10*8**1000
    low = numerator_power(T_MAX)-d_max
    high = numerator_power(T_MAX)
    power = [3**ell for ell in range(max(high, -low)+1)]
    hits = []
    cycle_stops = nodes = 0
    for a in TARGETS:
        for ell in range(low, high+1):
            den, num = (power[-ell], a*power[-ell]-1) if ell < 0 else (1, a-power[ell])
            q = 0
            for d in range(d_max+1):
                nodes += 1
                if num >= 0 or (den == 1 and num == -16):
                    break
                if d and den == 1 and num in CYCLE:
                    cycle_stops += 1
                    t = d-1
                    if num == CYCLE[t%3] and q == numerator_power(t)-ell:
                        hits.append([a, ell, t, q])
                    break
                if num & 1:
                    num = (num+den)//2
                else:
                    num //= 2
                    q += 1
                    if den > 1:
                        den //= 3
                    else:
                        num *= 3
    if hits != [[-4, 2, 0, 0], [-6, 5, 12, 5]]:
        raise ValueError(("new or missing terminal", hits))
    print(json.dumps({"last_possible_new_site": T_MAX, "ell_range": [low, high],
                      "seeds": len(TARGETS)*(high-low+1), "cycle_stops": cycle_stops,
                      "nodes": nodes, "tags": hits}))


if __name__ == "__main__":
    main()
