"""Targeted threat scan: small-A0 zero-lift families at scale.

For a candidate (a, X, q): a is the minimal Bezout A0 iff a*3^X = 1 mod 2^(q-1)
AND a is the least positive such residue (we accept a as-is since we scan small a).
Compute v2(a*3^X + 2^(q-1) - 1) = q-1+r, saturated ratio at V = r-1.
"""
import math, time, sys

def v2(x): return (x & -x).bit_length() - 1

def scan(amax, Xmax, qmax, outpath):
    t0 = time.time()
    worst = []
    events = 0
    checked = 0
    for a in range(1, amax+1, 2):
        for X in range(2, Xmax+1):
            base = a * pow(3, X) - 1   # a*3^X - 1; v2 of this must be exactly q-1 for admissibility
            v0 = v2(base)
            # for each q with q-1 = v0 exactly (admissible exact valuation) -- ONLY that q!
            # because the defect valuation is EXACTLY q-1: v2(a*3^X - 1) = q-1.
            q = v0 + 1
            if q < 2 or q > qmax:
                continue
            # also need a == inverse residue mod 2^(q-1) least positive:
            mod = 1 << (q-1)
            inv = pow(pow(3, X, mod), -1, mod)
            if inv != a:
                continue
            # y0 = base / 2^(q-1); r = v2(y0+1)
            y0 = base >> (q - 1)
            r = v2(y0 + 1)
            events += 1
            # saturated zero-lift at V = r-1 (valid if r >= 2)
            if r >= 2:
                V = r - 1
                S = (X - 1) + q + V
                bl = ((1 << X) * a - 1).bit_length()
                ratio = bl / S
                worst.append((ratio, X, q, V, a, r, bl))
            checked += 1
    worst.sort()
    with open(outpath, 'w') as f:
        f.write(f"threat scan amax={amax} Xmax={Xmax} qmax={qmax} events={events} time={time.time()-t0:.1f}s\n")
        f.write(f"admissible zero-lift events: {events}\n\nworst 40:\n")
        for w in worst[:40]:
            f.write(f"  ratio={w[0]:.4f} X={w[1]} q={w[2]} V={w[3]} a={w[4]} r={w[5]} bl={w[6]}\n")
    print(f"events={events} time={time.time()-t0:.1f}s worst5:")
    for w in worst[:5]:
        print(f"  ratio={w[0]:.4f} X={w[1]} q={w[2]} V={w[3]} a={w[4]} r={w[5]}")

if __name__ == '__main__':
    scan(int(sys.argv[1]) if len(sys.argv)>1 else 999,
         int(sys.argv[2]) if len(sys.argv)>2 else 2000,
         int(sys.argv[3]) if len(sys.argv)>3 else 60,
         sys.argv[4] if len(sys.argv)>4 else 'threat_out.txt')
