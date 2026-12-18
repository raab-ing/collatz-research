"""Memory-contribution tail profile for the pinned positive bridge (robust scaling).

Forward/backward weights stored row-max-normalized with log scale factors,
so arbitrarily large n works. c[t] = bridge E[ 2^{-H_t} 1_{up-step t->t+1} ].
"""
import numpy as np, math, sys, json, time

ALPHA = math.log2(3.0); rho = 1.0/ALPHA
LN2 = math.log(2.0)

def minw_arr(n):
    m = np.zeros(n+2, dtype=np.int64)
    t = np.arange(n+2)
    m[1:] = np.floor(t[1:]/ALPHA).astype(np.int64) + 1
    return m

def contrib_profile(n, wn):
    mw = minw_arr(n)
    W = wn + 2
    ar = np.arange(W)
    # ---- forward, row-max normalized ----
    fw = np.zeros((n+1, W))
    fw[0,0] = 1.0
    logM = np.zeros(n+1)
    for t in range(1, n+1):
        prev = fw[t-1]; cur = fw[t]
        zmask = ar >= mw[t]
        cur += np.where(zmask, prev*(1-rho), 0.0)
        shifted = np.zeros(W); shifted[1:] = prev[:-1]*rho
        cur += np.where(zmask, shifted, 0.0)
        mx = cur.max()
        if mx > 0:
            cur /= mx; logM[t] = logM[t-1] + math.log(mx)
        else:
            logM[t] = logM[t-1]
    # ---- backward, row-max normalized ----
    bw = np.zeros((n+1, W))
    bw[n, wn] = 1.0
    logN = np.zeros(n+1)
    for t in range(n-1, -1, -1):
        nxt = bw[t+1]; cur = bw[t]
        zmask = (ar >= mw[t+1])
        cur += np.where(zmask, nxt*(1-rho), 0.0)
        shift = np.zeros(W); shift[:-1] = nxt[1:]
        zmask2 = (ar+1 >= mw[t+1]) & (ar+1 < W)
        cur += np.where(zmask2, shift*rho, 0.0)
        cur *= (ar >= mw[t])
        mx = cur.max()
        if mx > 0:
            cur /= mx; logN[t] = logN[t+1] + math.log(mx)
        else:
            logN[t] = logN[t+1]
    # c[t] = sum_w fw_raw[t][w] * rho * bw_raw[t+1][w+1] * 2^{-H_t} / fw_raw[n][wn]
    #     = S_t * exp(logM[t]+logN[t+1]-logM[n]) / fwN[n,wn]
    c = np.zeros(n)
    logfwN_end = math.log(max(fw[n,wn],1e-300))
    for t in range(n):
        back = np.zeros(W); back[:-1] = bw[t+1,1:]
        H = ALPHA*ar - t
        # 2^{-H}: only states with fw>0 contribute, and those have H>0.
        # clip H>=0 so dead states (H<<0) give inc=1 but are killed by fw=0.
        inc = np.exp(-np.maximum(H, 0.0)*LN2)
        vals = fw[t]*rho*back*inc
        vals[ar+1 > wn] = 0
        S = vals.sum()
        if S <= 0:
            c[t] = 0.0; continue
        lc = math.log(S) + logM[t] + logN[t+1] - logM[n] - logfwN_end
        c[t] = math.exp(lc) if lc > -745 else 0.0
    return c

if __name__ == '__main__':
    # minimal-positive endpoints w0 = floor(n*rho)+1 (clearance in (0,1), s~3-like)
    cases = [(988,624),(1976,1247),(3000,1893),(3952,2494),(5000,3155)]
    if len(sys.argv) > 2:
        cases = [(int(sys.argv[1]), int(sys.argv[2]))]
    out = {}
    for n, wn in cases:
        t0 = time.time()
        c = contrib_profile(n, wn)
        total = float(c.sum())
        row = {'n': n, 'w0': wn, 'meanB': total, 'sec': round(time.time()-t0,1)}
        for T in [25,50,100,200,400,800,1600,2500]:
            if 2*T < n:
                row[f'mid_T{T}'] = float(c[T:n-T].sum())
                row[f'edgeT{T}'] = float(c[:T].sum()+c[n-T:].sum())
        out[str(n)] = row
        print(json.dumps(row), flush=True)
    json.dump(out, open('scratch/b_profile_out.json','w'), indent=1)
