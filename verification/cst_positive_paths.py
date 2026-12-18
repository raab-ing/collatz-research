"""Exact counts of coefficient-positive binary prefix paths."""


def positive_prefix_counts(length: int) -> list[int]:
    """Return A_t for 1<=t<=length by exact lattice-path dynamic programming."""
    dp = [1]  # dp[w] after processing t bits
    out = []
    for t in range(1, length + 1):
        nd = [0] * (len(dp) + 1)
        for w, count in enumerate(dp):
            if not count:
                continue
            for bit in (0, 1):
                nw = w + bit
                if 3 ** nw > 2 ** t:
                    nd[nw] += count
        dp = nd
        out.append(sum(dp))
    return out
