"""Fourier coefficients of positive inverse-residue sets by lattice-path DP."""
import cmath


def inv3_power(i, mod):
    return pow(pow(3, -1, mod), i, mod)


def positive_residue_fourier(L, a):
    """Return sum over positive length-L parity words of exp(2pi i a x/2^L).

    The inverse residue is x=-sum_i 2^alpha_i 3^-i (mod 2^L).
    Positions alpha are zero-based.  DP states are partial odd counts.
    """
    mod = 1 << L
    inv3 = [inv3_power(i, mod) for i in range(L + 2)]
    # dp[w] is weighted sum after processed positions, with w odd bits.
    dp = [0j] * (L + 1)
    dp[0] = 1 + 0j
    for pos in range(L):
        ndp = [0j] * (L + 1)
        for w, val in enumerate(dp):
            if val == 0:
                continue
            length = pos + 1
            # zero bit contributes no inverse-residue term.
            if 3 ** w >= 2 ** length:
                ndp[w] += val
            # one bit is the (w+1)-st odd bit at this position.
            nw = w + 1
            if 3 ** nw >= 2 ** length:
                residue_term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * cmath.pi * ((a * residue_term) % mod) / mod
                ndp[nw] += val * cmath.exp(1j * phase)
        dp = ndp
    return sum(dp)


def brute_positive_residue_fourier(L, a):
    total = 0j
    mod = 1 << L
    def rec(pos, weight, positions):
        nonlocal total
        if pos == L:
            x = 0
            for i, alpha in enumerate(positions, 1):
                x = (x - (1 << alpha) * pow(3, -i, mod)) % mod
            total += cmath.exp(2j * cmath.pi * a * x / mod)
            return
        # zero
        if 3 ** weight >= 2 ** (pos + 1):
            rec(pos + 1, weight, positions)
        nw = weight + 1
        if 3 ** nw >= 2 ** (pos + 1):
            rec(pos + 1, nw, positions + [pos])
    rec(0, 0, [])
    return total


def positive_fourier_table(L, frequencies):
    return {str(a): positive_residue_fourier(L, a) for a in frequencies}
