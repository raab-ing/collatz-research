"""R1d probe 2: edge/middle decomposition of the bridge twist at record endpoints.

Single forward DP (rho-walk, killed at positivity boundary) carrying:
  cnt[w]      : P_rho(survive to w at time t)   [real]
  (reX,imX)   : twisted mass for twist-mask X in {all, edge(T), mid(T)}
  bE[w],bM[w] : sum over surviving paths of B restricted to edge/mid windows
                (B = sum_{up t} 3^{-V_t}, V_t = w_t - t*rho)

Reports E[F_S] = (reS+i imS)/cnt[w0] and E[B_S] = bS[w0]/cnt[w0].
"""
import numpy as np, math, sys, json, time

ALPHA = math.log2(3.0); rho = 1.0 / ALPHA; LN2 = math.log(2.0); TWOPI = 2 * math.pi

def minw_arr(n):
    m = np.zeros(n + 2, dtype=np.int64); t = np.arange(n + 2)
    m[1:] = np.floor(t[1:] / ALPHA).astype(np.int64) + 1
    return m

def probe(n, wn, Tedge, label=''):
    """Tedge: edge window half-width (departure times t<Tedge or t>=n-Tedge are 'edge')."""
    mw = minw_arr(n); W = wn + 2
    ar = np.arange(W)
    cnt = np.zeros(W); cnt[0] = 1.0
    # complex twist accumulators: all, edge-only, mid-only
    reA = np.zeros(W); imA = np.zeros(W); reA[0] = 1.0
    reE = np.zeros(W); imE = np.zeros(W); reE[0] = 1.0
    reM = np.zeros(W); imM = np.zeros(W); reM[0] = 1.0
    bE = np.zeros(W); bM = np.zeros(W)
    for t in range(1, n + 1):
        pos = t - 1  # departure time
        g3 = None
        # height factor for up-step departing pos: 3^{-V_pos}, V_pos = w - pos*rho
        # compute lazily only where needed (w range that can be reached)
        ncnt = np.zeros(W); nreA = np.zeros(W); nimA = np.zeros(W)
        nreE = np.zeros(W); nimE = np.zeros(W); nreM = np.zeros(W); nimM = np.zeros(W)
        nbE = np.zeros(W); nbM = np.zeros(W)
        inedge = (pos < Tedge) or (pos >= n - Tedge)
        # ---- stay: w -> w, allowed if w >= mw[t] ----
        zm = ar >= mw[t]
        ncnt[zm] += cnt[zm] * (1 - rho)
        nreA[zm] += reA[zm] * (1 - rho); nimA[zm] += imA[zm] * (1 - rho)
        nreE[zm] += reE[zm] * (1 - rho); nimE[zm] += imE[zm] * (1 - rho)
        nreM[zm] += reM[zm] * (1 - rho); nimM[zm] += imM[zm] * (1 - rho)
        nbE[zm] += bE[zm] * (1 - rho); nbM[zm] += bM[zm] * (1 - rho)
        # ---- up: w -> w+1, allowed if w+1 >= mw[t]; twist uses H at departure ----
        src = ar[:-1]; dst = ar[1:]
        ok = (src + 1 >= mw[t])
        # height V_pos = w - pos*rho ; g = 3^{-V} = exp(-V ln3); clip for safety
        Vpos = src - pos * rho
        g = np.exp(-np.maximum(Vpos, 0.0) * math.log(3.0))
        g = np.where(ok, g, 0.0)
        # twist phase: a = exp(-2pi i * 2^{-H}/27), 2^{-H} = 3^{-V} = g
        ang = -TWOPI * g / 27.0
        ca = np.cos(ang); sa = np.sin(ang)
        # multiply complex accumulators by phase (all three masks share phase;
        # mask decides whether THIS step contributes to that accumulator)
        # For 'all': every up-step twists. For 'edge': only inedge steps.
        # For 'mid': only not-inedge steps.
        frA = reA[:-1] * ca - imA[:-1] * sa
        fiA = reA[:-1] * sa + imA[:-1] * ca
        frE = reE[:-1] * ca - imE[:-1] * sa
        fiE = reE[:-1] * sa + imE[:-1] * ca
        frM = reM[:-1] * ca - imM[:-1] * sa
        fiM = reM[:-1] * sa + imM[:-1] * ca
        wgt = cnt[:-1] * rho
        ncnt[1:] += wgt
        if inedge:
            nreE[1:] += frE * rho; nimE[1:] += fiE * rho
            nreA[1:] += frA * rho; nimA[1:] += fiA * rho
            # mid gets NO twist on this step -> plain propagation
            nreM[1:] += reM[:-1] * rho; nimM[1:] += imM[:-1] * rho
            # B accumulators: edge gets g, mid gets 0 on this step
            nbE[1:] += (bE[:-1] + cnt[:-1] * g) * rho
            nbM[1:] += bM[:-1] * rho
        else:
            nreM[1:] += frM * rho; nimM[1:] += fiM * rho
            nreA[1:] += frA * rho; nimA[1:] += fiA * rho
            nreE[1:] += reE[:-1] * rho; nimE[1:] += imE[:-1] * rho
            nbM[1:] += (bM[:-1] + cnt[:-1] * g) * rho
            nbE[1:] += bE[:-1] * rho
        cnt, reA, imA, reE, imE, reM, imM, bE, bM = \
            ncnt, nreA, nimA, nreE, nimE, nreM, nimM, nbE, nbM
    C = cnt[wn]
    FA = complex(reA[wn], imA[wn]) / C
    FE = complex(reE[wn], imE[wn]) / C
    FM = complex(reM[wn], imM[wn]) / C
    BE = bE[wn] / C; BM = bM[wn] / C; BAll = BE + BM
    out = {
        'label': label, 'n': n, 'w0': wn, 'Tedge': Tedge,
        'F_all': [FA.real, FA.imag], 'F_edge': [FE.real, FE.imag],
        'F_mid': [FM.real, FM.imag],
        'B_edge': BE, 'B_mid': BM, 'B_all': BAll,
        'C_w0': C,
    }
    print(f"{label:22s} n={n} w0={wn} T={Tedge}: "
          f"F_all={FA.real:+.5f}{FA.imag:+.5f}i |{abs(FA):.4f}|  "
          f"F_edge={FE.real:+.5f}{FE.imag:+.5f}i  F_mid={FM.real:+.5f}{FM.imag:+.5f}i  "
          f"B_e={BE:.4f} B_m={BM:.5f} B={BAll:.4f}")
    return out

if __name__ == '__main__':
    cases = [
        (2589, 1634, 200), (5751, 3629, 75), (5751, 3629, 800), (6805, 4294, 800),
    ]
    results = []
    for n, wn, T in cases:
        results.append(probe(n, wn, T, label=f's3_L{n}_T{T}'))
    json.dump(results, open('scratch/twist_probe2_out.json', 'w'), indent=1)
