"""Lattice-path counting of coefficient-first-crossing parity words.

The admissible position vectors are in bijection with binary words of length
k=sigma(n) and weight d=n+1 whose proper prefixes remain strictly above the
coefficient diagonal 3^w>2^t.  Counting those words is a simple dynamic
program, so exact class counts are available far beyond exhaustive position
enumeration.
"""

from __future__ import annotations

from cst import power3, sigma


def count_first_crossing_words(n: int) -> tuple[int, int]:
    """Return (class count, length) for layer n."""
    weight = n + 1
    length = sigma(n)
    bitlengths = [power3(w).bit_length() for w in range(weight + 1)]
    dp = [0] * (weight + 1)
    dp[0] = 1
    for t in range(1, length + 1):
        nxt = [0] * (weight + 1)
        for w, count in enumerate(dp):
            if count == 0:
                continue
            # Append an even bit.
            if t == length or bitlengths[w] > t:
                nxt[w] += count
            # Append an odd bit.
            if w + 1 <= weight and (t == length or bitlengths[w + 1] > t):
                nxt[w + 1] += count
        dp = nxt
    return dp[weight], length


def modulus_word_spacing(n: int) -> tuple[int, int, int]:
    """Return (2^k // count, count, k), the mean spacing scale of realizer residues."""
    count, length = count_first_crossing_words(n)
    return (1 << length) // count, count, length
