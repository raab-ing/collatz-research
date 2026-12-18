"""Signed phase exits: enumerate every inverse word with at most 32 doublings."""
import json
from fractions import Fraction


def census(d0, baseline):
    cap = 32
    stack = [(2*d0+1, 1, 0, "F")]
    seen = 0
    best = None
    best_word = None
    powers_two = [2**i for i in range(3*cap+16)]
    powers_three = [3**i for i in range(2*cap+16)]
    while stack:
        d, f, q, word = stack.pop()
        seen += 1
        n = powers_two[f+q]*baseline.denominator
        b = powers_three[q]*baseline.numerator
        if best is None or n*best[1] < b*best[0]:
            best = (n, b)
            best_word = word
        if f < cap:
            stack.append((2*d+1, f+1, q, word+"F"))
        if d % 3 == 0:
            stack.append((2*d//3, f, q+1, word+"G"))
    ratio = Fraction(*best)
    return {"label": d0, "even_cap": cap, "nodes": seen,
            "min_ratio": str(ratio), "word": best_word}


def main():
    tail_lower = 2*Fraction(18,17)**32*Fraction(8,9)**21
    height_loss = 4*Fraction(9,8)**21
    assert tail_lower > Fraction(26,25) and height_loss < 48
    assert 4*15*10**21*45**100 > 5*14*11**21*44**100
    print(json.dumps([census(9, Fraction(4,9)), census(6, Fraction(2,3))]))


if __name__ == "__main__":
    main()
