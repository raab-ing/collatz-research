"""SMT search for exact renewal collisions in positive uplift blocks."""

import math

from z3 import If, Int, Solver, Sum, sat


def required_ones(t: int) -> int:
    """Minimum ones in a prefix of length t for coefficient positivity."""
    # log2(3) is irrational, so equality never occurs for positive t.
    return math.floor(t / math.log2(3)) + 1


def exact_collision_solver(length: int, weight: int, suffix_realizer: int, timeout_ms=10000):
    """Solve the exact-hit congruence for a positive uplift scale.

    Variables are binary bits b_t.  The correction recurrence is linear:
    q <- 3q+2^t on a one bit, q <- q otherwise.  Positivity is a simple
    prefix-count/rational-Dyck constraint.  Exact collision requires
    q == x_B 2^l (mod 3^w).
    """
    z3bits = [Int(f"b{i}") for i in range(length)]
    solver = Solver()
    solver.set("timeout", timeout_ms)
    for bit in z3bits:
        solver.add(bit >= 0, bit <= 1)
    solver.add(Sum(*z3bits) == weight)
    pref = 0
    for t in range(1, length + 1):
        pref = pref + z3bits[t - 1]
        solver.add(pref >= required_ones(t))
    qvars = [Int("q0")]
    solver.add(qvars[0] == 0)
    for t in range(length):
        qnext = Int(f"q{t+1}")
        solver.add(qnext == If(z3bits[t] == 1, 3 * qvars[-1] + (1 << t), qvars[-1]))
        qvars.append(qnext)
    quotient = Int("collision_quotient")
    solver.add(qvars[-1] - suffix_realizer * (1 << length) == (3 ** weight) * quotient)
    # Exact regeneration gives x_new=-quotient=(x_B/C)-M_P, so 1<=x_new<x_B.
    solver.add(quotient <= -1, quotient >= -(suffix_realizer - 1))
    return solver, z3bits, qvars, quotient


def check_exact_collision(length: int, weight: int, suffix_realizer: int, timeout_ms=10000):
    solver, bits, qvars, quotient = exact_collision_solver(length, weight, suffix_realizer, timeout_ms)
    result = solver.check()
    out = {"length": length, "weight": weight, "suffix_realizer": suffix_realizer, "result": str(result)}
    if result == sat:
        model = solver.model()
        out["bits"] = "".join(str(model.eval(bit, model_completion=True).as_long()) for bit in bits)
        out["correction"] = model.eval(qvars[-1], model_completion=True).as_long()
        out["quotient"] = model.eval(quotient, model_completion=True).as_long()
    return out
