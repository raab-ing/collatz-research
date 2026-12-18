"""Record-endpoint killed pinned DP: exact q_L(0,w0) and twist mass at record (L,w0).

For each record (k,d) and s=3..15:  L = k-1-s,  w0 = d-2,  xL = w0 - L*rho -> x_s*.
The record subsequence has xL -> x_s* (frozen quasi-periodic factor), so
q_L(0,w0) * L^{3/2} = A(x_s*) + B(x_s*)/L + C(x_s*)/L^2 + ...  (integer powers,
per SL equivalence #4).  We compute d[w0] (killed pinned prob) and the
twist-weighted mass tm[w0] EXACTLY at each record endpoint -- no interpolation.

Same truncated DP as wh_resolvent_dp.py (H_CAP = C0 sqrt(t ln t)+C1, verified exact).
"""
import numpy as np, math, sys, time, json
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = 2.0*math.pi/27.0
LN3 = math.log(3.0); LN2 = math.log(2.0)
V_CUT = 30.0

@njit(cache=True)
def minw_arr(nmax):
    mw = np.zeros(nmax+1, np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw

@njit(cache=True)
def hcap(t, C0, C1):
    return C0*math.sqrt(t*math.log(t+2.0)) + C1

@njit(cache=True)
def wcap_at(t, C0, C1, nmax):
    wc = int(t*RHO + hcap(t, C0, C1)) + 1
    if wc > nmax: wc = nmax
    return wc

@njit(cache=True)
def dp_records(nmax, rec_t, rec_w0, rec_idx_sorted, C0, C1):
    """rec_t,rec_w0 sorted by rec_t; rec_idx_sorted[i]=original query index.
    Returns qrec[nq], tmre[nq], tmim[nq] filled at matching t."""
    mw = minw_arr(nmax)
    nq = len(rec_t)
    W = nmax + 16
    d   = np.zeros(W); mr = np.zeros(W); mi = np.zeros(W)
    nd  = np.zeros(W); nmr = np.zeros(W); nmi = np.zeros(W)
    d[0]=1.0; mr[0]=1.0
    qrec = np.zeros(nq); tmre = np.zeros(nq); tmim = np.zeros(nq)
    ptr = 0
    for t in range(1, nmax+1):
        mm = mw[t]
        wc  = wcap_at(t,   C0, C1, nmax)
        wcp = wcap_at(t-1, C0, C1, nmax) if t>1 else 0
        lo = mw[t-1] if t-1>=1 else 0
        hi = min(t-1, wcp)
        nz_lo = lo-1
        if nz_lo < 0: nz_lo = 0
        nz_hi = hi+3
        if nz_hi > wc+1: nz_hi = wc+1
        if nz_hi >= W: nz_hi = W-1
        for w in range(nz_lo, nz_hi+1):
            nd[w]=0.0; nmr[w]=0.0; nmi[w]=0.0
        pm1rho = (t-1)*RHO
        for w in range(lo, hi+1):
            cw = d[w]
            if cw == 0.0 and mr[w]==0.0 and mi[w]==0.0:
                continue
            V = w - pm1rho
            if V >= V_CUT:
                fr = 1.0; fi = 0.0
            else:
                ang = -TW * math.exp((t-1)*LN2 - w*LN3)
                fr = math.cos(ang); fi = math.sin(ang)
            re_w = mr[w]; im_w = mi[w]
            if w >= mm and w <= wc:
                nd[w] += cw*(1.0-RHO)
                nmr[w] += (re_w*fr - im_w*fi)*(1.0-RHO)
                nmi[w] += (re_w*fi + im_w*fr)*(1.0-RHO)
            w1 = w+1
            if w1 >= mm and w1 <= wc:
                nd[w1] += cw*RHO
                nmr[w1] += (re_w*fr - im_w*fi)*RHO
                nmi[w1] += (re_w*fi + im_w*fr)*RHO
        d,nd = nd,d; mr,nmr = nmr,mr; mi,nmi = nmi,mi
        # record queries at this t
        while ptr < nq and rec_t[ptr] == t:
            w0 = rec_w0[ptr]
            if w0 >= 0 and w0 < W and w0 >= mm and w0 <= wc:
                qrec[ptr] = d[w0]
                tmre[ptr] = mr[w0]; tmim[ptr] = mi[w0]
            ptr += 1
    return qrec, tmre, tmim

def build_queries(Lmin=100, smax=15):
    kd = json.load(open('scratch/det_records_kd.json'))
    rows = []
    for (k,d) in kd:
        w0 = d-2
        for s in range(3, smax+1):
            L = k-1-s
            if L < Lmin: continue
            xL = w0 - L*RHO
            rows.append(dict(k=k,d=d,s=s,L=L,w0=w0,xL=xL))
    return rows

if __name__=='__main__':
    Lmin = int(sys.argv[1]) if len(sys.argv)>1 else 100
    nmax_arg = int(sys.argv[2]) if len(sys.argv)>2 else 0
    tag = sys.argv[3] if len(sys.argv)>3 else 'r'
    rows = build_queries(Lmin=Lmin)
    maxL = max(r['L'] for r in rows)
    nmax = nmax_arg if nmax_arg>0 else maxL
    # keep only rows with L<=nmax
    rows = [r for r in rows if r['L']<=nmax]
    # sort by L
    rows.sort(key=lambda r: r['L'])
    rec_t   = np.array([r['L'] for r in rows], np.int64)
    rec_w0  = np.array([r['w0'] for r in rows], np.int64)
    order   = np.argsort(rec_t, kind='stable')
    rec_t_s   = rec_t[order]; rec_w0_s = rec_w0[order]
    idx_sorted = order  # position i in sorted arrays -> original index order[i]
    print(f'{len(rows)} record queries, L in [{rec_t_s[0]},{rec_t_s[-1]}], nmax={nmax}')
    t0=time.time()
    qrec,tmre,tmim = dp_records(nmax, rec_t_s, rec_w0_s, idx_sorted, 5.0, 50.0)
    dt=time.time()-t0
    print(f'DP took {dt:.1f}s')
    # unsort back to rows order
    qout=np.zeros(len(rows)); tore=np.zeros(len(rows)); tiim=np.zeros(len(rows))
    for i,oi in enumerate(order):
        qout[oi]=qrec[i]; tore[oi]=tmre[i]; tiim[oi]=tmim[i]
    np.savez(f'scratch/wh_record_{tag}.npz',
             q=qout, tmre=tore, tmim=tiim,
             k=np.array([r['k'] for r in rows]), d=np.array([r['d'] for r in rows]),
             s=np.array([r['s'] for r in rows]), L=np.array([r['L'] for r in rows]),
             w0=np.array([r['w0'] for r in rows]), xL=np.array([r['xL'] for r in rows]),
             nmax=nmax)
    print('saved', f'scratch/wh_record_{tag}.npz')
