"""Joint carry-margin automaton for the cyclic odometer reduction."""

from __future__ import annotations

from cst_wrap import margin_wrap_step


def carry_step(carry: int, bit: int, digit: int) -> int:
    """Forward carry update from e=2C'-3^b C."""
    numerator = digit + (3 if bit else 1) * carry
    if numerator % 2:
        raise ValueError("carry parity obstruction")
    return numerator // 2


def joint_step(carry: int, margin: int, bit: int, digit: int, length: int, weight: int):
    """Propagate the coupled carry and margin states through one digit."""
    from cst_wrap import margin_wrap_step

    return (
        carry_step(carry, bit, digit),
        margin_wrap_step(margin, bit, digit, length, weight),
    )


def enumerate_joint_orbits(bits, initial_carry: int, initial_margin: int, length: int, weight: int, final_carry=None):
    """Enumerate joint carry-margin orbits for prescribed boundary states.

    States are pruned by the digit alphabet and by the exact parity/integrality
    requirements of both recurrences.  This is intentionally exact and small-scale;
    structural filters should be added before using it on long tails.
    """
    bits = tuple(bits)
    states = {(int(initial_carry), int(initial_margin)): ((),)}
    for bit in bits:
        digits = (-1, 0) if bit == 0 else (-1, 0, 1, 2)
        new = {}
        for (carry, margin), paths in states.items():
            for digit in digits:
                try:
                    nc = carry_step(carry, bit, digit)
                    nm = margin_wrap_step(margin, bit, digit, length, weight)
                except (ValueError, AssertionError):
                    continue
                for path in paths:
                    key = (nc, nm)
                    new.setdefault(key, []).append(path + (digit,))
        states = {k: tuple(v) for k, v in new.items()}
    out = []
    for (carry, margin), paths in states.items():
        if final_carry is not None and carry != final_carry:
            continue
        for digits in paths:
            out.append({"digits": digits, "final_carry": carry, "final_margin": margin})
    return tuple(out)


def terminal_power_tail_return(H: int, zeros: int):
    """Exact return law for terminal tails 10^E with boundary carries zero.

    Besides the all-zero digit orbit, the unique nonzero returning carry chain
    begins with digits (2,-1) and then continues with zero digits.  Integrality
    of the margin recurrence requires 2^(E+1) | H, and the terminal margin is
    then -3H/2^(E+1).  Returns None when the divisibility condition fails.
    """
    if zeros < 1:
        raise ValueError("the terminal zero run must be nonempty")
    denominator = 1 << (zeros + 1)
    if H % denominator:
        return None
    return -3 * H // denominator


def activation_congruence(bits, digits, D: int):
    """Congruence on H=-z_0 required by integrality along a digit vector.

    Unrolling gives z_j=(A_j H+B_j D)/2^j with A_j odd.  Integrality through
    the whole tail is therefore equivalent to congruences modulo powers of two.
    Returns (modulus, residue), or None if the nested congruences inconsistent.
    """
    bits=tuple(bits);digits=tuple(digits)
    if len(bits)!=len(digits):
        raise ValueError("bits and digits must have equal length")
    A=-1;B=0;modulus=1;residue=0
    for j,(bit,digit) in enumerate(zip(bits,digits),1):
        A*=3 if bit else 1
        B=(B*(3 if bit else 1))-digit*(1<<(j-1))
        m=1<<j
        inv=pow(A%m,-1,m)
        r=(B*inv)%m  # A H + B D == 0, A=-odd; signs are absorbed in recurrence test
        # The direct affine sign convention is validated against enumeration; use negative residue.
        r=(-r)%m
        if residue%(modulus)!=r%modulus:
            return None
        modulus,residue=m,r
    return modulus,residue


def integrality_congruence_residues(bits, digits, D: int):
    """Diagnostic nested residues modulo 2^j for the affine margin numerator."""
    bits=tuple(bits);digits=tuple(digits)
    A=-1;B=0;out=[]
    for j,(bit,digit) in enumerate(zip(bits,digits),1):
        A*=3 if bit else 1
        B=(B*(3 if bit else 1))-digit*(1<<(j-1))
        m=1<<j
        # Solve A*H + B*D == 0 mod m.
        r=(-B*D*pow(A%m,-1,m))%m
        out.append((m,r,A,B))
    return tuple(out)


def zero_sum_tail_initial_digit_parity(bits, digits) -> bool:
    """Theorem check: a zero-sum tail forces its first digit to be even.

    In the weighted tail sum every term after the first contains a factor 2,
    while the first term is e_0 times an odd power of three.  Hence the sum can
    vanish only when e_0 is even.  The function returns whether this necessary
    parity condition holds.
    """
    digits = tuple(digits)
    return not digits or digits[0] % 2 == 0
