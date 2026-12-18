# Sweep (dz,dy) boxes for the period-4 [T2,T2,T1,T1] minimal polynomial
# P(z,y) of B(z)=sum b_p z^p over Q(rho). Tries boxes in increasing size;
# for each, collects verified null vectors across good primes (CRT later).
# A box "works" if a unique null vector verifies on all Mtot orders for
# most primes -- i.e. it contains the true minimal polynomial.
import sys, json, time
from find_minpoly_qrho import (load_bp4, good_primes, SMALL_PRIMES,
                               MED_PRIMES, solve_box_q)

def main():
    bs = load_bp4('bp4_exact.txt')
    Mtot = len(bs)
    gp = good_primes(SMALL_PRIMES + MED_PRIMES)
    detect = gp[:10]          # small subset to DETECT a working box fast
    print(f'{Mtot} terms, {len(gp)} good primes (detect on {len(detect)})', flush=True)
    # ordered candidate boxes (dz,dy): increasing y-degree then z-degree
    boxes = [(8,4),(10,4),(12,4),(10,5),(12,5),(14,5),(12,6),(14,6),
             (16,6),(14,7),(16,7),(18,7),(16,8),(18,8),(20,8),(20,9),
             (22,9),(20,10),(22,10),(24,10),(24,12)]
    for dz, dy in boxes:
        ncols = (dz+1)*(dy+1)
        if ncols + 40 > Mtot + 60:   # need enough rows; allow some slack
            print(f'box ({dz},{dy}) ncols={ncols}: too big for {Mtot} terms, skip', flush=True)
            continue
        t = time.time()
        try:
            res, nc, _ = solve_box_q(dz, dy, primes=detect, verbose=False)
        except Exception as e:
            print(f'box ({dz},{dy}): ERROR {e}', flush=True)
            continue
        dt = time.time()-t
        # a working box: null vector found for (nearly) all detect primes
        if len(res) >= max(2, int(0.8*len(detect))):
            print(f'*** box ({dz},{dy}) ncols={ncols}: {len(res)}/{len(detect)} detect primes VERIFIED in {dt:.0f}s -- running full CRT set', flush=True)
            res_full, nc, _ = solve_box_q(dz, dy, primes=gp, verbose=False)
            out = {'dz':dz,'dy':dy,'ncols':ncols,
                   'results':[(q,[int(x) for x in v]) for q,v in res_full]}
            fn = f'p4_minpoly_d{dz}_y{dy}.json'
            json.dump(out, open(fn,'w'))
            print(f'    FULL: {len(res_full)}/{len(gp)} primes, saved {fn}', flush=True)
        else:
            print(f'box ({dz},{dy}) ncols={ncols}: {len(res)}/{len(detect)} detect in {dt:.0f}s', flush=True)

if __name__ == '__main__':
    main()
