"""Lemma K' empirical check: kappa_sum(k)*sqrt(k) is quasi-periodic in frac(k rho).

kappa(k,i) = C(k, ceil(k rho)+i) mu^{-k};  kappa_sum(k) = sum_i kappa(k,i)
            = mu^{-k} * sum_{b>=ceil(k rho)} C(k,b).

Predicts kappa_sum(k) = k^{-1/2} Phi(frac(k rho)) + O(k^{-3/2}), Phi in [~1.1,~2.0].
"""
import math
import numpy as np

RHO = math.log(2) / math.log(3)


def H2(p):
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


MU = 2.0 ** H2(RHO)


def logC(k, b):
    return math.lgamma(k + 1) - math.lgamma(b + 1) - math.lgamma(k - b + 1)


def kappa_sum(k):
    """mu^{-k} * sum_{b>=ceil(k rho)} C(k,b), computed in log-space."""
    B = math.ceil(k * RHO - 1e-12)
    vals = []
    b = B
    while b <= k:
        lc = logC(k, b)
        vals.append(lc)
        b += 1
        if len(vals) > 3 and lc < vals[0] - 45:
            break
    mx = max(vals)
    logT = mx + math.log(sum(math.exp(v - mx) for v in vals))
    return math.exp(logT - k * math.log(MU))


def main():
    ks, ths, vs = [], [], []
    for k in range(400, 1400):
        ks.append(k)
        ths.append((k * RHO) % 1.0)
        vs.append(kappa_sum(k) * math.sqrt(k))
    ths = np.array(ths)
    vs = np.array(vs)
    print(f"mu={MU:.6f} rho={RHO:.6f}")
    print(f"kappa_sum*sqrt(k): min={vs.min():.4f} max={vs.max():.4f}")
    # monotonicity in frac(k rho): bin and report bin means
    bins = np.linspace(0, 1, 11)
    ib = np.digitize(ths, bins)
    for b in range(1, 11):
        m = ib == b
        if m.sum():
            print(f"  frac~[{bins[b-1]:.1f},{bins[b]:.1f}): mean={vs[m].mean():.4f} "
                  f"spread={vs[m].max()-vs[m].min():.4f} n={m.sum()}")
    # closed-form Phi(theta) = C_phi * r^{1-theta}, C_phi=(2 pi rho(1-rho))^{-1/2}/(1-r)
    r = (1 - RHO) / RHO
    Cphi = (2 * math.pi * RHO * (1 - RHO)) ** -0.5 / (1 - r)
    ks_arr = np.array(ks)
    pred = Cphi * r ** (1 - ths)
    rel = np.abs(vs - pred) / vs
    print(f"\nclosed-form C_phi={Cphi:.4f}, r={r:.5f}")
    print(f"Phi vs closed form: mean rel err={rel.mean():.4f} max={rel.max():.4f}")
    for lo, hi in [(600, 900), (900, 1200), (1200, 1600)]:
        m = (ks_arr >= lo) & (ks_arr < hi)
        if m.sum():
            print(f"  k[{lo},{hi}): mean rel err={rel[m].mean():.4f} (should ~O(1/k))")


if __name__ == "__main__":
    main()
