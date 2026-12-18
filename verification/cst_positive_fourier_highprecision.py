"""High-precision Fourier coefficients of positive inverse-residue sets.

The lattice-path DP is exact in combinatorial structure; mpmath is used only to
control cancellation in the resulting root-of-unity sums.
"""
import mpmath as mp


def positive_residue_fourier_mp(L, a, precision=80):
    mp.mp.dps = precision
    mod = 1 << L
    inv3 = [pow(pow(3, -1, mod), i, mod) for i in range(L + 2)]
    dp = [mp.mpc(0)] * (L + 1)
    dp[0] = mp.mpc(1)
    for pos in range(L):
        nd = [mp.mpc(0)] * (L + 1)
        for w, val in enumerate(dp):
            if val == 0:
                continue
            length = pos + 1
            if 3 ** w >= 2 ** length:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** length:
                term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * mp.pi * mp.mpf((a * term) % mod) / mp.mpf(mod)
                nd[nw] += val * mp.exp(mp.j * phase)
        dp = nd
    return sum(dp)
