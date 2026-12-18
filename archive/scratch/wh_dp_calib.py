"""Calibrate wh_record_dp speed at nmax, then optionally run the big record.
Usage: python wh_dp_calib.py [nmax] [mode]
  mode 'calib' : time dp_records at nmax with the 13 s-queries for the TOP record only.
"""
import numpy as np, math, sys, time, json
from numba import njit

RHO = 1.0/math.log2(3.0)
TW = math.pi/18.0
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
def dp_records(nmax, rec_t, rec_w0, C0, C1):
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
        while ptr < nq and rec_t[ptr] == t:
            w0 = rec_w0[ptr]
            if w0 >= 0 and w0 < W and w0 >= mm and w0 <= wc:
                qrec[ptr] = d[w0]
                tmre[ptr] = mr[w0]; tmim[ptr] = mi[w0]
            ptr += 1
    return qrec, tmre, tmim

def run(nmax, krec, drec):
    # queries: L=k-1-s for s=3..15, w0=d-2
    rows=[]
    for s in range(3,16):
        L=krec-1-s; w0=drec-2
        rows.append((L,w0,s))
    rows.sort()
    rec_t=np.array([r[0] for r in rows],np.int64)
    rec_w0=np.array([r[1] for r in rows],np.int64)
    print(f'nmax={nmax} k={krec} d={drec} : {len(rows)} queries, Lmax={rec_t[-1]}')
    t0=time.time()
    qrec,tmre,tmim=dp_records(nmax,rec_t,rec_w0,5.0,50.0)
    dt=time.time()-t0
    print(f'DP took {dt:.1f}s  ({dt/nmax*1e6:.2f} us/step)')
    for i,(L,w0,s) in enumerate(rows):
        print(f'  s={s} L={L} w0={w0} q={qrec[i]:.6e} tm=({tmre[i]:.6e},{tmim[i]:.6e})')
    return dt

if __name__=='__main__':
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 301994
    krec=int(sys.argv[2]) if len(sys.argv)>2 else 301994
    drec=int(sys.argv[3]) if len(sys.argv)>3 else 190537
    run(nmax,krec,drec)
