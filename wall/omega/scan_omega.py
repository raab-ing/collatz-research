"""Large-scale scan of Hypothesis Omega ratios.

ratio(U,q,V) = bitlength(m) / (U+q+V), m = least realizer of 1^U q 1^V.
Hypothesis: inf over all U,V>=1, q>=2 is > 1/2.
Paper measured min 0.5714 at (11,5,5) on grids U,V <= 45, q <= 7.
We push far beyond and watch for drift.
"""
import sys, time
from omega_core import scan_fixed_Xq

def scan(Xmax, qmax, Vmax, outpath):
    t0 = time.time()
    best = []          # (ratio, X, q, V, A) top worst
    worst = (10.0, 0,0,0,0)
    min_by_Xband = {}
    count = 0
    for X in range(2, Xmax+1):
        for q in range(2, qmax+1):
            for V, A, bl in scan_fixed_Xq(X, q, Vmax):
                U = X - 1
                S = U + q + V
                r = bl / S
                count += 1
                if r < worst[0]:
                    worst = (r, X, q, V, A.bit_length())
                band = X // 50
                key = band
                if key not in min_by_Xband or r < min_by_Xband[key][0]:
                    min_by_Xband[key] = (r, X, q, V, A.bit_length())
                # record near-record offenders
                if r < 0.65:
                    best.append((r, X, q, V, A.bit_length()))
    best.sort()
    with open(outpath, 'w') as f:
        f.write(f"scan Xmax={Xmax} qmax={qmax} Vmax={Vmax} configs={count} time={time.time()-t0:.1f}s\n")
        f.write(f"GLOBAL MIN RATIO: {worst}\n\n")
        f.write("min ratio by X band (X//50):\n")
        for k in sorted(min_by_Xband):
            f.write(f"  band {k*50}-{k*50+49}: {min_by_Xband[k]}\n")
        f.write(f"\nall configs with ratio < 0.65 (count {len(best)}):\n")
        for row in best[:200]:
            f.write(f"  r={row[0]:.4f} X={row[1]} q={row[2]} V={row[3]} Abits={row[4]}\n")
    print(f"done {count} configs in {time.time()-t0:.1f}s; global min {worst}")
    print("bands:", {k: round(v[0],4) for k,v in sorted(min_by_Xband.items())})

if __name__ == '__main__':
    scan(int(sys.argv[1]) if len(sys.argv)>1 else 200,
         int(sys.argv[2]) if len(sys.argv)>2 else 30,
         int(sys.argv[3]) if len(sys.argv)>3 else 200,
         sys.argv[4] if len(sys.argv)>4 else 'scan_out.txt')
