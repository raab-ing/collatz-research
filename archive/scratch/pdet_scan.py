"""pdet_scan.py — dense scan of resid(m) for NON-record m to map the
quasi-periodic amplitude Q({alpha m}) and extract the smooth 1/m coefficient.

For each m: L = floor(alpha*m)  (offset L-alpha*m = -{alpha m} in (-1,0),
record-like on average).  resid = logC - m logLam + 1.5 log m.
Then bin by {alpha m}.
"""
import math, json, time, sys
import numpy as np
from pdet_dp import logC, ALPHA, LOGLAM

def main(mlo, mhi, step):
    out=[]
    t0=time.time()
    for m in range(mlo, mhi+1, step):
        L=int(math.floor(ALPHA*m))
        H=int(3.2*math.sqrt(m*math.log(m))+80)
        lc,_=logC(m,L,H=H)
        resid=lc - m*LOGLAM + 1.5*math.log(m)
        phase=(ALPHA*m)%1.0
        out.append((m,L,resid,phase))
    json.dump(out, open(f'pdet_scan_{mlo}_{mhi}.json','w'))
    print(f'done {len(out)} pts in {time.time()-t0:.0f}s -> pdet_scan_{mlo}_{mhi}.json')

if __name__=='__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
