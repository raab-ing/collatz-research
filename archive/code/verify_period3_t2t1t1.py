"""Machine verification of the exact [T2,T1,T1] rational orbit.

Composition [T2,T1,T1] (f=1/3, Lambda=256/27, r*=1/3).
Claimed orbit (FREQUENCY_FAMILY.md section 8), all coefficients rational:

    y0[k] = (1+k) 3^{-k}
    y1[k] = (1+2k) 3^{-k}
    y2[k] = (1+4k/3) 3^{-k}

with step normalizers D = (8/3, 2, 16/9), product exactly 256/27.

Verification: exact Fraction arithmetic, all transport equations
    T2(y0) = D0 * y1,   T1(y1) = D1 * y2,   T1(y2) = D2 * y0
checked row-by-row for k = 0..N-1, where profiles are represented in
scaled integer form w[k] = y[k] * 3^N (exact, no floating point).

Run: python verify_period3_t2t1t1.py
"""
from fractions import Fraction as F

N = 80          # scaled depth (profiles represented as w[k] = y[k]*3^N)
B = [F(1), F(2), F(4, 3)]
D = [F(8, 3), F(2), F(16, 9)]
POW3 = F(3) ** N


def prof(b):
    """w[k] = (1 + b k) * 3^(N-k)  ==  y[k] * 3^N."""
    return [(1 + b * k) * F(3) ** (N - k) for k in range(N)]


def T1(y):
    out = [F(0)] * len(y)
    for k in range(len(y) - 1):
        out[k] = y[k] + y[k + 1]
    out[-1] = y[-1]          # truncation row; true system has y[N] ~ 0
    return out


def T2(y):
    out = [F(0)] * len(y)
    out[0] = 2 * y[0] + y[1]
    for k in range(1, len(y) - 1):
        out[k] = 2 * y[k] + y[k + 1] + y[k - 1]
    out[-1] = 2 * y[-1] + y[-2]
    return out


def main():
    Y = [prof(b) for b in B]
    steps = [T2, T1, T1]     # Y0 -T2-> Y1 -T1-> Y2 -T1-> Y0

    max_res = F(0)
    worst = None
    for i, Tf in enumerate(steps):
        tr = Tf(Y[i])
        tgt = Y[(i + 1) % 3]
        for k in range(N - 1):      # exclude artificial truncation row N-1
            res = tr[k] - D[i] * tgt[k]
            if abs(res) > max_res:
                max_res = abs(res)
                worst = (i, k)

    # D_i consistency: D_i must equal T(y_{i-1})[0] / 3^N in scaled units
    d_ok = all(Tf(Y[i])[0] == D[i] * POW3 for i, Tf in enumerate(steps))

    prod = D[0] * D[1] * D[2]
    lam = F(256, 27)

    print("max transport residual (rows 0..N-2):", max_res, "at", worst)
    print("D_i = T[0] consistency:", d_ok)
    print("D product:", prod, "== 256/27:", prod == lam)
    print("pinning y_i[0] = 1:", all(Y[i][0] == POW3 for i in range(3)))

    ok = (max_res == 0) and d_ok and (prod == lam)
    print("VERDICT:", "EXACT ORBIT VERIFIED" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
