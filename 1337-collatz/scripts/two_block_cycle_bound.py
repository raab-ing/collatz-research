"""Exact Farey lower bound for cycles in the two-block inverse return map."""
from fractions import Fraction

def log_bounds(m):
    # log((m+1)/(m-1)): 20 atanh terms and a geometric remainder.
    lower = sum(Fraction(2, (2*k+1)*m**(2*k+1)) for k in range(20))
    upper = lower + Fraction(2, 41*m**39*(m*m-1))
    return lower, upper

a0, a1 = log_bounds(17)
b0, b1 = log_bounds(7)
theta_lo = a0 / b1
theta_hi_plus = a1 / b0 + Fraction(1, 2**69)
left, right = Fraction(0), Fraction(1)
while True:
    middle = Fraction(left.numerator + right.numerator,
                      left.denominator + right.denominator)
    if middle < theta_lo:
        left = middle
    elif middle > theta_hi_plus:
        right = middle
    else:
        break
determinant = right.numerator*left.denominator - left.numerator*right.denominator
print("lower", left)
print("upper", right)
print("determinant", determinant)
print("minimum_blocks", left.denominator + right.denominator)
