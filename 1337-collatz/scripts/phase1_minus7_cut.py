"""Exhaust the fixed-excess trit cut and the signed tails at S = -7."""
import json

K = 16
S = -7
N0 = 600


def cuts():
    e_max = 1
    while 9**K * 17**e_max >= 4**K * 18**e_max:
        e_max += 1
    limit = 4*9**K // 4**K
    yield 0, 4
    for d in range(6, limit+1, 2):
        x = -d-1
        f = q = 0
        while x not in (-5, -1, -17) and f <= e_max+2 and q <= 2*e_max+4:
            if x % 2:
                x = (3*x+1)//2
                q += 1
            else:
                x //= 2
                f += 1
        if x != -5 or q % 2:
            continue
        j = f-q//2
        if 1 <= j <= K and d*4**j <= 4*9**j:
            yield j, d


def main():
    q_cap = next(q for q in range(1, 2*K+1) if 3**q > 2**(K+q))
    assert q_cap == 28
    assert 28*11**K*44**N0 < 45*5**K*45**N0
    assert 15*10**K*45**N0 > 28*11**K*44**N0
    count = nodes = 0
    max_q = 0
    per_excess = [0]*(K+1)
    for j, d in cuts():
        count += 1
        per_excess[j] += 1
        stack = [(2**j*(S+4)-d, 0, 0)]
        while stack:
            x, f, q = stack.pop()
            nodes += 1
            max_q = max(max_q, q)
            if 2**(j+f+q) < 3**q:
                raise ValueError(("crossing", j, d, f, q))
            if q == q_cap:
                raise ValueError(("truncation", j, d, f, q))
            if f < K-j:
                stack.append((2*x-1, f+1, q))
            if x % 3 == 0:
                stack.append((2*x//3, f, q+1))
    print(json.dumps({"excess": K, "signed_start": S, "candidate_cuts": count,
                      "cuts_by_excess": per_excess, "tail_nodes": nodes,
                      "max_tail_odds": max_q, "trit_cap": q_cap}))


if __name__ == "__main__":
    main()
