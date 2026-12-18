"""Half-modulus wrap digits of cyclic rotation realizers."""

from __future__ import annotations

from cst import power3
from cst_necklace import necklace_realizers


def accelerated(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def wrap_digits(bits: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    """Return the exact half-modulus wrap digits around a rotation necklace.

    If x_t is the least realizer of the t-fold rotation, then

        T(x_t)-x_{t+1}=e_t 2^(k-1)

    with indices modulo k.  The digit is small: even input bits allow e in
    {-1,0}, while odd input bits allow e in {-1,0,1,2}.
    """
    bits = tuple(bits)
    k = len(bits)
    rows = necklace_realizers(bits)
    half = 1 << (k - 1)
    digits = []
    for t in range(k):
        diff = accelerated(rows[t].x) - rows[(t + 1) % k].x
        if diff % half:
            raise AssertionError("rotation realizers fail the half-modulus law")
        digits.append(diff // half)
    return tuple(digits)


def wrap_margin_sum(bits: tuple[int, ...] | list[int]) -> int:
    """Weighted wrap sum, exactly equal to the endpoint margin y-x."""
    bits = tuple(bits)
    k = len(bits)
    weight = sum(bits)
    digits = wrap_digits(bits)
    total = 0
    consumed = 0
    for t, digit in enumerate(digits):
        consumed += bits[t]
        remaining_weight = weight - consumed
        total += digit * (1 << t) * power3(remaining_weight)
    return total


def wrap_ranges(bits: tuple[int, ...] | list[int]) -> dict:
    digits = wrap_digits(bits)
    rows = necklace_realizers(bits)
    bad_even = []
    bad_odd = []
    for t, digit in enumerate(digits):
        if bits[t] and digit not in (-1, 0, 1, 2):
            bad_odd.append((t, digit))
        if not bits[t] and digit not in (-1, 0):
            bad_even.append((t, digit))
    return {
        "digits": digits,
        "minimum_digit": min(digits),
        "maximum_digit": max(digits),
        "nonzero_count": sum(d != 0 for d in digits),
        "bad_even": tuple(bad_even),
        "bad_odd": tuple(bad_odd),
        "margin_sum": wrap_margin_sum(bits),
        "endpoint_margin": rows[0].y - rows[0].x,
    }


def partial_wrap_sum(bits: tuple[int, ...] | list[int], cut: int) -> int:
    """Weighted wrap sum over steps 0<=i<cut."""
    bits = tuple(bits)
    weight = sum(bits)
    digits = wrap_digits(bits)
    total = 0
    consumed = 0
    for i in range(cut):
        consumed += bits[i]
        total += digits[i] * (1 << i) * power3(weight - consumed)
    return total


def inverse_tail_wrap_sum(bits: tuple[int, ...] | list[int], cut: int) -> int:
    """Weighted wrap sum over steps cut<=i<k."""
    return wrap_margin_sum(bits) - partial_wrap_sum(bits, cut)



def endpoint_wrap_digit(bits: tuple[int, ...] | list[int], cut: int) -> int:
    """Compute a wrap digit from rotation endpoints.

    The exact endpoint form is

        e_t = ((3^b y_t+b)-2y_(t+1))/3^d,

    where b=bits[cut] and indices are cyclic.
    """
    bits = tuple(bits)
    rows = necklace_realizers(bits)
    k = len(bits)
    weight = sum(bits)
    b = bits[cut]
    numerator = (power3(b) * rows[cut].y + b) - 2 * rows[(cut + 1) % k].y
    digit = numerator // power3(weight)
    if digit != wrap_digits(bits)[cut]:
        raise AssertionError("endpoint wrap formula disagrees with realizer definition")
    return digit


def margin_wrap_step(z: int, bit: int, digit: int, length: int, weight: int) -> int:
    """Propagate signed descent margin x-y through one rotation transition.

    The exact recurrence is

        z' = (3^b z - e(2^k-3^d))/2,

    where z=x-y and e is the half-modulus wrap digit.
    """
    numerator = power3(bit) * z - digit * ((1 << length) - power3(weight))
    if numerator % 2:
        raise AssertionError("margin recurrence integrality failed")
    return numerator // 2


def correction_reference_orbit(bits: tuple[int, ...] | list[int]) -> tuple:
    """Exact normalized correction orbit q_t/D around the necklace.

    The entries are Fractions.  They obey the wrap-free affine recurrence
    R' = R/2 on zero bits and R'=(3R+1)/2 on odd bits, and return exactly to
    their initial value after one full rotation cycle.
    """
    from fractions import Fraction

    bits = tuple(bits)
    rows = necklace_realizers(bits)
    gap = (1 << len(bits)) - power3(sum(bits))
    return tuple(Fraction(row.q, gap) for row in rows)


def positive_activation_impossible(length: int, x: int) -> bool:
    """Exact sufficient condition excluding a first positive wrap activation.

    If (3/2)^k (x+1) <= 2^(k-1), then an exact-forward orbit starting at x
    remains too small for a positive wrap digit to occur before a negative
    digit.  The integer form avoids floating-point arithmetic.
    """
    return 2 * power3(length) * (x + 1) <= (1 << (2 * length))


def terminal_zero_digit_stats(bits: tuple[int, ...] | list[int]) -> dict:
    """Terminal segment after the last nonzero wrap digit.

    If lambda is the last index with e_lambda != 0, all later wrap digits
    vanish.  Consequently margins propagate over the remaining L positions by
    the exact coefficient factor 3^r/2^L, where r is the number of odd bits
    after lambda.  In particular 3^r divides the initial signed margin.
    """
    bits = tuple(bits)
    digits = wrap_digits(bits)
    nonzero = [i for i, digit in enumerate(digits) if digit]
    if not nonzero:
        return {
            "last_nonzero": None,
            "tail_length": len(bits),
            "tail_odd_weight": sum(bits),
            "last_digit": 0,
            "all_digits_zero": True,
        }
    lam = nonzero[-1]
    tail = bits[lam + 1 :]
    return {
        "last_nonzero": lam,
        "tail_length": len(tail),
        "tail_odd_weight": sum(tail),
        "last_digit": digits[lam],
        "all_digits_zero": False,
    }


def margin_residue(z0: int, length: int, weight: int, odd_before: int, cut: int) -> int:
    """Least nonnegative residue of a rotation margin modulo D.

    The cyclic margin recurrence implies

        z_t = z0 3^(w_t) 2^(-t) (mod D),

    where w_t is the number of odd bits before the cut.  Since
    3^d = 2^k (mod D), this multiplication orbit is automatically periodic
    after one full necklace cycle.
    """
    gap = (1 << length) - power3(weight)
    inverse_power = pow(pow(2, cut, gap), -1, gap)
    return (z0 * power3(odd_before) * inverse_power) % gap


def trailing_zero_run_stats(bits: tuple[int, ...] | list[int]) -> dict:
    """Wrap data inside the terminal zero run.

    If j is the last nonzero wrap digit inside the terminal zero run, then all
    subsequent steps are exact halvings.  Since a nonzero digit on a zero bit
    is necessarily -1, the jump at j gives x_(j+1)>2^(k-1), and exact halving
    through the end implies x_0>2^j.  Thus small necklace-minimal seeds cannot
    have late nonzero wrap digits inside the terminal zero run.
    """
    bits = tuple(bits)
    k = len(bits)
    last_odd = max((i for i, bit in enumerate(bits) if bit), default=-1)
    zero_positions = tuple(range(last_odd + 1, k))
    digits = wrap_digits(bits)
    nonzero = [i for i in zero_positions if digits[i]]
    return {
        "last_odd": last_odd,
        "zero_run_length": len(zero_positions),
        "zero_positions": zero_positions,
        "zero_run_digits": tuple(digits[i] for i in zero_positions),
        "last_nonzero_zero_run_position": nonzero[-1] if nonzero else None,
    }

def zero_tail_carry_orbits(bits: tuple[int, ...] | list[int]) -> tuple[dict, ...]:
    """Enumerate all boundary-zero carry orbits of a zero-sum tail.

    The weighted zero-sum lattice is generated by adjacent coefficient
    relations.  Writing the carries as nonnegative integers C_j gives

        e_j = 2 C_j - 3^(b_j) C_(j-1),

    with boundary C_(-1)=C_(s-1)=0.  Nonnegativity is forced by the digit
    bounds.  Zero bits deterministically right-shift the carry and emit
    digit -parity(C), while odd bits replace C by either floor(3C/2) or
    ceil(3C/2).  Consequently at most 2^r orbits exist for tail weight r.
    """
    bits = tuple(bits)
    states = {0: [((), ())]}  # carry -> list of (digits, carries)
    for bit in bits:
        new = {}
        for carry, rows in states.items():
            if bit == 0:
                digit = -(carry & 1)
                nxt = carry // 2
                choices = ((digit, nxt),)
            else:
                floor = (3 * carry) // 2
                choices = tuple(
                    (2 * nxt - 3 * carry, nxt) for nxt in {floor, floor + 1}
                )
            for digit, nxt in choices:
                for digits, carries in rows:
                    new.setdefault(nxt, []).append((digits + (digit,), carries + (nxt,)))
        states = new
    out = []
    seen = set()
    for digits, carries in states.get(0, []):
        if digits not in seen:
            seen.add(digits)
            out.append({"digits": digits, "carries": carries})
    return tuple(out)


def tail_weighted_sum(bits: tuple[int, ...] | list[int], digits: tuple[int, ...] | list[int]) -> int:
    """Weighted wrap sum of a digit vector over a tail or full word."""
    bits = tuple(bits)
    digits = tuple(digits)
    weight = sum(bits)
    total = 0
    consumed = 0
    for i, digit in enumerate(digits):
        consumed += bits[i]
        total += digit * (1 << i) * power3(weight - consumed)
    return total


def bounded_tail_carry_orbits(
    bits: tuple[int, ...] | list[int],
    initial_carries: tuple[int, ...] | list[int] | range,
    final_carry: int = 0,
) -> tuple[dict, ...]:
    """Enumerate carry orbits with prescribed boundary carries.

    This generalizes ``zero_tail_carry_orbits``.  At present the caller supplies
    the admissible initial carries explicitly; that is useful because nonzero
    boundary carries encode the small inhomogeneous margin of a counterexample.
    Each row includes the digit vector, carry path, initial carry, and weighted
    tail sum, so algebraic target constraints can be imposed independently of
    the local automaton search.
    """
    bits = tuple(bits)
    states = {}
    for start in initial_carries:
        states.setdefault(int(start), []).append(((), (), int(start)))
    for bit in bits:
        new = {}
        for carry, rows in states.items():
            if bit == 0:
                digit = -(carry & 1)
                choices = ((digit, carry // 2),)
            else:
                floor = (3 * carry) // 2
                choices = tuple(
                    (2 * nxt - 3 * carry, nxt) for nxt in {floor, floor + 1}
                )
            for digit, nxt in choices:
                for digits, carries, start in rows:
                    new.setdefault(nxt, []).append((digits + (digit,), carries + (nxt,), start))
        states = new
    out = []
    seen = set()
    for digits, carries, start in states.get(final_carry, []):
        key = (start, digits)
        if key in seen:
            continue
        seen.add(key)
        out.append({
            "initial_carry": start,
            "final_carry": final_carry,
            "digits": digits,
            "carries": carries,
            "weighted_sum": tail_weighted_sum(bits, digits),
        })
    return tuple(out)


def signed_tail_carry_orbits(bits, initial_carries, final_carry=0):
    """Experimental signed-carry boundary enumerator.

    This extends bounded_tail_carry_orbits to negative incoming carries using
    the same local digit constraints.  It is intended for testing the sign
    asymmetry of possible counterexample odometers.
    """
    bits=tuple(bits)
    states={int(c):[((),(),int(c))] for c in initial_carries}
    for bit in bits:
        new={}
        for carry,rows in states.items():
            if bit==0:
                parity=carry%2
                digit=-parity
                nxt=(carry-parity)//2
                choices=((digit,nxt),)
            else:
                base=(3*carry)//2
                choices=tuple((2*nxt-3*carry,nxt) for nxt in {base,base+1})
            for digit,nxt in choices:
                if bit==0 and digit not in (-1,0):
                    continue
                if bit==1 and digit not in (-1,0,1,2):
                    continue
                for digits,carries,start in rows:
                    new.setdefault(nxt,[]).append((digits+(digit,),carries+(nxt,),start))
        states=new
    out=[]
    seen=set()
    for digits,carries,start in states.get(final_carry,[]):
        key=(start,digits,carries)
        if key in seen:
            continue
        seen.add(key)
        out.append({"initial_carry":start,"final_carry":final_carry,"digits":digits,"carries":carries,"weighted_sum":tail_weighted_sum(bits,digits)})
    return tuple(out)


def fractional_carry_orbit(bits: tuple[int, ...] | list[int]) -> tuple:
    """Exact cyclic fractional-carrier orbit z_t/D.

    The margin recurrence divided by D=2^k-3^d is the dual carry recurrence

        c_{t+1}=(3^b c_t-e_t)/2,

    with c_t=z_t/D.  For a hypothetical small non-descender the cyclic boundary
    value c_0=-G/D is a strict fraction in (-1,0), whereas an integer cyclic
    carry would force the weighted wrap sum to be an integer multiple of D.
    """
    from fractions import Fraction

    bits = tuple(bits)
    rows = necklace_realizers(bits)
    gap = (1 << len(bits)) - power3(sum(bits))
    return tuple(Fraction(row.x - row.y, gap) for row in rows)


def centered_realizer_displacements(bits: tuple[int, ...] | list[int]) -> tuple:
    """Exact centered displacements x_t-R_t, where R_t=q_t/D.

    The fundamental endpoint identity gives

        z_t/D = (x_t-R_t)/2^k.

    Thus the sign of the fractional carrier is exactly the sign of the
    realizer-floor comparison x_t>R_t.
    """
    from fractions import Fraction

    bits = tuple(bits)
    rows = necklace_realizers(bits)
    refs = correction_reference_orbit(bits)
    return tuple(Fraction(row.x) - ref for row, ref in zip(rows, refs))


def correction_reference_minimum_gaps(bits: tuple[int, ...] | list[int]) -> tuple:
    """Gaps R_t-R_0 of the wrap-free correction reference orbit.

    For a coefficient-positive first-crossing word these are strictly positive
    at every proper rotation: R_t=A_tR_0+B_t with A_t>=1 and B_t>0.
    """
    refs = correction_reference_orbit(bits)
    return tuple(ref - refs[0] for ref in refs)
