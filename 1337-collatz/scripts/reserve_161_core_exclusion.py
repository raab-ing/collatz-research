"""Exact first-crossing exclusions for the reserve-161 core and pure tail."""
import json

C = 161
P = [2**i for i in range(C + 1)]
Q = [3**i for i in range(C + 1)]


def reverse(i, s, x):
    word = []
    for r in range(C - i, C):
        if (x + 1) & P[r]:
            x += P[r] * Q[s]
            word.append("F")
        else:
            if not s:
                return "odd_underflow", C - r - 1, s, "".join(word)
            s -= 1
            word.append("G")
        if r + 1 < C and P[C - r - 1] < Q[s]:
            return "earlier_crossing", C - r - 1, s, "".join(word)
    status = "match" if (s, x) == (0, P[C] - 1) else "wrong_start"
    return status, 0, s, "".join(word)


def main():
    early = []
    q = 1
    for i in range(1, C + 1):
        while P[i] > Q[q]:
            q += 1
        if P[i - 1] < Q[q - 1]:
            continue
        modulus = P[C - i]
        a = (-pow(Q[q], -1, modulus)) % modulus
        row = dict(clock=i, odd_count=q, candidates=0, earlier_crossing=0,
                   odd_underflow=0, wrong_start=0, match=0)
        while 2 * a > -(i - q) * modulus:
            status, _, _, _ = reverse(i, q, a * Q[q])
            row["candidates"] += 1
            row[status] += 1
            a -= modulus
        early.append(row)
    late = []
    for u in range(1, 8):
        status, clock, q, word = reverse(C, 101, -u * Q[103])
        late.append(dict(u=u, status=status, reverse_word=word,
                         stop_clock=clock, odd_count=q))
    print(json.dumps(dict(reserve=C, early=early, late=late), indent=2))


if __name__ == "__main__":
    main()
