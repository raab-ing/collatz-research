"""Exact inverse-lift arithmetic for concatenated coefficient words."""

from cst_necklace import bits_from_positions, necklace_realizers
from cst_lattice import coefficient_prefixes


def word_realizer(bits):
    return necklace_realizers(tuple(bits))[0]


def concatenation_correction(prefix, suffix):
    """Exact correction q for concatenation prefix+suffix."""
    lp = len(prefix)
    ws = sum(suffix)
    r_pref = word_realizer(prefix)
    r_suf = word_realizer(suffix)
    return (3 ** ws) * r_pref.q + (1 << lp) * r_suf.q


def concatenation_inverse_lift(prefix, suffix):
    """Exact concatenated realizer from the suffix inverse lift.

    If x=x_P+2^l a and v_P is the endpoint of the least prefix realizer,
    then the suffix B starts at v_P+3^{w_P}a.  Hence

        a = 3^{-w_P}(x_B-v_P) mod 2^{len(B)}

    and x_{PB}=x_P+2^l a.
    """
    prefix = tuple(prefix)
    suffix = tuple(suffix)
    lp, ls = len(prefix), len(suffix)
    wp = sum(prefix)
    rp = word_realizer(prefix)
    rs = word_realizer(suffix)
    lift_modulus = 1 << ls
    a = (pow(3, -wp, lift_modulus) * (rs.x - rp.y)) % lift_modulus
    x = rp.x + (1 << lp) * a
    return {
        "x_prefix": rp.x,
        "v_prefix": rp.y,
        "x_suffix": rs.x,
        "lift": a,
        "lift_modulus": lift_modulus,
        "x_concat": x,
    }


def validate_concatenation(prefix, suffix):
    both = tuple(prefix) + tuple(suffix)
    direct = word_realizer(both)
    data = concatenation_inverse_lift(prefix, suffix)
    data["direct_x"] = direct.x
    data["matches"] = data["x_concat"] == direct.x
    return data


def appended_zero_realizer(prefix):
    """Exact realizer transition when one zero bit is appended.

    If v_P is even, the same prefix realizer realizes P0.  If v_P is odd,
    the next inverse lift bit is forced to one, so x_{P0}=x_P+2^len(P).
    """
    prefix = tuple(prefix)
    rp = word_realizer(prefix)
    lift = rp.y % 2
    endpoint_state = rp.y + (3 ** sum(prefix)) * lift
    return {
        "x_prefix": rp.x,
        "v_prefix": rp.y,
        "lift_bit": lift,
        "x_appended": rp.x + (1 << len(prefix)) * lift,
        "state_before_zero": endpoint_state,
        "endpoint_appended": endpoint_state // 2,
    }


def stripped_lattice_renewal_data(prefix, suffix):
    """Express concatenation renewal through A=prefix+terminal zero.

    If A=P0, epsilon is the forced inverse lift across that appended zero,
    and a is the suffix-renewal lift, then exactly

        x_P = x_A-epsilon 2^len(P),
        2y_A+3^w(a-epsilon)-x_B = t 2^len(suffix)

    for an integer t.  The returned dictionary exposes all quantities and
    performs the exact consistency check.
    """
    prefix = tuple(prefix)
    suffix = tuple(suffix)
    zdata = appended_zero_realizer(prefix)
    cdata = concatenation_inverse_lift(prefix, suffix)
    lattice = word_realizer(tuple(prefix) + (0,))
    w = sum(prefix)
    m = len(suffix)
    eps = zdata["lift_bit"]
    lhs = (
        2 * lattice.y
        + (3 ** w) * (cdata["lift"] - eps)
        - cdata["x_suffix"]
    )
    t, rem = divmod(lhs, 1 << m)
    return {
        "epsilon": eps,
        "x_stripped": zdata["x_prefix"],
        "x_lattice": lattice.x,
        "y_lattice": lattice.y,
        "suffix_lift": cdata["lift"],
        "power3": 3 ** w,
        "quotient": t,
        "exact": rem == 0 and zdata["x_prefix"] == lattice.x - eps * (1 << len(prefix)),
    }
