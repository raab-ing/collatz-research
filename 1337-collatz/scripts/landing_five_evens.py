"""Exact residue census for k = 5 mod 6 at even budgets four and five."""
import json


def threshold(e):
    q = 0
    while 3**q < 2**(q+e):
        q += 1
    return q


def census(e):
    q = threshold(e)
    modulus = 3**q
    period = 2*modulus//3

    def visit(x, m, evens, odds):
        if evens == e and odds == q:
            return ""
        if evens < e:
            tail = visit((2*x-1) % m, m, evens+1, odds)
            if tail is not None:
                return "F"+tail
        if odds < q and x % 3 == 0:
            tail = visit((2*x//3) % (m//3), m//3, evens, odds+1)
            if tail is not None:
                return "G"+tail
        return None

    words = {}
    for k in range(5, period, 6):
        x = (1-pow(2, period-k, modulus)) % modulus
        word = visit(x, modulus, 0, 0)
        if word is not None:
            words[k] = word
    return dict(even_count=e, odd_threshold=q, modulus=modulus,
                length_period=period, classes_examined=period//6, words=words)


if __name__ == "__main__":
    four, five = (census(e) for e in (4, 5))
    union = [k for k in range(5, five["length_period"], 6)
             if k % four["length_period"] in four["words"] or k in five["words"]]
    print(json.dumps(dict(exact=[four, five], cumulative_five_classes=union),
                     indent=2))
