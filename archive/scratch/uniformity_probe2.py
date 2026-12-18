"""Probe part 2: twist ratio D/C and unconditioned pinned prob W-factor."""
import math
from math import comb, floor, log2, log, exp, pi, cos, sin
from uniformity_probe import C_count, pinned_prob, char_ratio, ALPHA, RHO

def pinned_and_bridge(k, d, s, sigma, boundary_kind):
    """Return (P_sigma(positive,w_L=w0), P_sigma(w_L=w0)) via weighted DP."""
    L = k-1-s; w0 = d-2
    W = w0+2
    dist = [0.0]*W; dist[0]=1.0
    for t in range(1, L+1):
        nd = [0.0]*W
        mw = floor(t/ALPHA)+1 if boundary_kind=='irr' else floor(t*d/k)+1
        for w in range(W):
            c = dist[w]
            if c==0.0: continue
            if w >= mw: nd[w] += c*(1.0-sigma)
            if w+1 <= w0+1 and w+1 >= mw: nd[w+1] += c*sigma
        dist = nd
    num = dist[w0]
    den = comb(L, w0) * (sigma**w0) * ((1.0-sigma)**(L-w0))
    return num, den, num/den

if __name__=='__main__':
    print("=== A) twist ratio D/C (certificate Phi) vs scan ===")
    # scan values for k=485: read csv
    import csv
    scan={}
    for r in csv.DictReader(open('data/cst-memory-family-scan-ext2.csv')):
        try:
            L=int(r['length']); s=int(r['gap_sum'])
            scan[(L,s)]=complex(float(r['char_real']),float(r['char_imag']))
        except: pass
    # our char_ratio at (k,s): L=k-1-s -> need k with L+1+s=k. scan 'length' col = k? check
    # In scanner, out<<k (record length) ... 'length' column = k. prefix_length = pos.
    # char at record k, gap s uses L=k-1-s.
    for (k,d) in [(149,94),(233,147),(317,200),(401,253),(485,306)]:
        sigk=d/k
        for s in [3,5]:
            val=char_ratio(k,d,s)
            # scan key: length=k, gap_sum=s
            sv=scan.get((k,s))
            print(f"k={k} s={s}: DP={val:.8f}  scan={sv}")

    print("\n=== B) unconditioned pinned prob P_sigma(positive,w_L=w0): sigma_k vs rho ===")
    print(f"{'k':>4} {'s':>2} {'P_sigk':>12} {'P_rho':>12} {'ratio W':>10} {'logW':>8} {'Wpred':>10}")
    for (k,d) in [(149,94),(233,147),(317,200),(401,253),(485,306),(5755,3631)]:
        sigk=d/k
        for s in [3,8]:
            L=k-1-s; w0=d-2
            numk,denk,brk = pinned_and_bridge(k,d,s,sigk,'rat')
            numr,denr,brr = pinned_and_bridge(k,d,s,RHO,'irr')
            # predicted W = [sigk^w0 (1-sigk)^(L-w0)] / [rho^w0 (1-rho)^(L-w0)]
            Wpred = (sigk**w0)*((1-sigk)**(L-w0))/((RHO**w0)*((1-RHO)**(L-w0)))
            W=numk/numr
            print(f"{k:>4} {s:>2} {numk:>12.5e} {numr:>12.5e} {W:>10.5f} {log(W):>8.4f} {Wpred:>10.5f}")
