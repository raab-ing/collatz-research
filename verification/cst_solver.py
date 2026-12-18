"""SMT witness generation for coefficient-stopping counterexamples.

The solver is used adversarially: for a fixed coefficient-positive
first-crossing word, search for a positive integer whose accelerated orbit
follows that word without ordinary descent.  Such a model would be a finite
cryptographic-style witness against the Canonical Descent Property.
"""

from __future__ import annotations

from dataclasses import dataclass

try:
    from z3 import Int, Optimize, Solver, sat
except ImportError:  # pragma: no cover - dependency is optional at import time
    Int = Optimize = Solver = sat = None


@dataclass(frozen=True)
class WitnessSearchResult:
    status: str
    model_x: int | None
    endpoint: int | None
    minimum_x: int | None
    constraints: int
    reason: str | None = None


def build_nondescender_problem(bits, minimize: bool = True):
    """Build the exact finite linear arithmetic problem for one fixed word."""
    if Solver is None:
        raise ImportError("z3-solver is required for cst_solver")
    bits = tuple(int(b) for b in bits)
    if not bits:
        raise ValueError("empty word")
    x = Int("x")
    values = [x]
    constraints = [x > 2]  # exclude the trivial 1-2 cycle
    current = x
    for t, bit in enumerate(bits):
        nxt = Int(f"v{t + 1}")
        if bit:
            constraints.append(2 * nxt == 3 * current + 1)
        else:
            constraints.append(2 * nxt == current)
        values.append(nxt)
        current = nxt
    # Every proper accelerated state must avoid ordinary descent; the final
    # coefficient-crossing state must also fail to descend.
    constraints.extend(value >= x for value in values[1:])
    solver = Optimize() if minimize else Solver()
    solver.add(*constraints)
    return solver, x, values, constraints


def search_nondescender_witness(bits, timeout_ms: int = 2000) -> WitnessSearchResult:
    """Search for the least nontrivial positive non-descending witness of a fixed word."""
    bits = tuple(int(b) for b in bits)
    solver, x, values, constraints = build_nondescender_problem(bits, minimize=True)
    solver.set("timeout", timeout_ms)
    status = solver.check()
    if status == sat:
        model = solver.model()
        xv = model.eval(x, model_completion=True).as_long()
        endpoint = model.eval(values[-1], model_completion=True).as_long()
        return WitnessSearchResult(
            status="sat",
            model_x=xv,
            endpoint=endpoint,
            minimum_x=xv,
            constraints=len(constraints),
        )
    return WitnessSearchResult(
        status=str(status),
        model_x=None,
        endpoint=None,
        minimum_x=None,
        constraints=len(constraints),
        reason=solver.reason_unknown() if str(status) == "unknown" else None,
    )


def direct_endpoint_margin(bits, x: int) -> tuple[int, int]:
    """Exact endpoint and endpoint margin for a seed following a fixed word."""
    value = int(x)
    for bit in bits:
        value = value // 2 if not bit else (3 * value + 1) // 2
    return value, value - int(x)


def minimum_odd_weight_for_prefix(length: int) -> int:
    """Least integer w with 3^w >= 2^length."""
    if length < 0:
        raise ValueError("length must be nonnegative")
    w = 0
    while 3**w < (1 << length):
        w += 1
    return w


def build_layer_problem(length: int, timeout_ms: int = 5000):
    """Boolean-linear witness problem over all first-crossing words at a layer.

    Boolean bit variables choose the word, while integer variables x,y,q are
    linked by exact linear arithmetic.  Boolean case splits are control flow,
    not nonlinear arithmetic.  A model with x>2 would be a nontrivial finite
    coefficient-stopping witness.
    """
    if Optimize is None:
        raise ImportError("z3-solver is required for cst_solver")
    from z3 import If, Sum

    from cst_lattice import admissible_odd_weight

    d = admissible_odd_weight(length)
    if d is None:
        raise ValueError(f"layer {length} has no admissible odd weight")
    bits = [Int(f"b{i}") for i in range(length)]
    x, y, q_final = Int("x"), Int("y"), Int("q")
    constraints = [x > 2]
    constraints.extend(0 <= bit for bit in bits)
    constraints.extend(bit <= 1 for bit in bits)
    constraints.append(Sum(bits) == d)
    constraints.append(bits[-1] == 0)
    # Coefficient positivity is linear in prefix odd weights once the exact
    # integer power thresholds are precomputed.
    for t in range(1, length):
        constraints.append(Sum(bits[:t]) >= minimum_odd_weight_for_prefix(t))
    # Forward correction recurrence: every odd position alpha contributes
    # through q <- 3q+2^alpha; zero positions leave q unchanged.
    q = Int("q0")
    constraints.append(q == 0)
    for i, bit in enumerate(bits):
        nxt = Int(f"q{i + 1}")
        constraints.append(nxt == If(bit == 1, 3 * q + (1 << i), q))
        q = nxt
    constraints.append(q_final == q)
    constraints.append((1 << length) * y == (3**d) * x + q_final)
    constraints.append(y >= x)
    solver = Optimize()
    solver.set("timeout", timeout_ms)
    solver.add(*constraints)
    solver.minimize(x)
    return solver, x, y, q_final, bits, constraints


def search_layer_witness(length: int, timeout_ms: int = 5000) -> dict:
    """Search all length-layer words simultaneously for the smallest witness."""
    try:
        solver, x, y, q, bits, constraints = build_layer_problem(length, timeout_ms)
    except ValueError as exc:
        return {"length": length, "status": "empty", "reason": str(exc)}
    status = solver.check()
    out = {"length": length, "status": str(status), "constraints": len(constraints)}
    if str(status) == "unknown":
        out["reason"] = solver.reason_unknown()
    if status == sat:
        model = solver.model()
        out.update({
            "x": model.eval(x, model_completion=True).as_long(),
            "y": model.eval(y, model_completion=True).as_long(),
            "q": model.eval(q, model_completion=True).as_long(),
            "bits": "".join(str(model.eval(bit, model_completion=True).as_long()) for bit in bits),
        })
    return out


def scalar_witness_data(bits) -> dict:
    """Reduce the fixed-word witness problem to its exact modular inequality.

    For a coefficient-positive word, coefficient correction terms are
    nonnegative, so every proper-prefix survival constraint is automatic.
    The endpoint constraints therefore reduce to

        3^d x + q == 0 (mod 2^k),   x > 2,   D x <= q,

    where D=2^k-3^d.  If r is the least positive residue of the congruence,
    feasibility is exactly r <= floor(q/D).
    """
    from cst_necklace import necklace_realizers

    bits = tuple(int(b) for b in bits)
    k = len(bits)
    d = sum(bits)
    row = necklace_realizers(bits)[0]
    q = row.q
    D = (1 << k) - 3**d
    bound = q // D
    return {
        "length": k,
        "odd_weight": d,
        "least_realizer": row.x,
        "correction": q,
        "D": D,
        "floor": bound,
        "endpoint_non_descent": row.x <= bound,
        "bits": bits,
    }
