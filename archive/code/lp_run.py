"""Full log-periodicity analysis on dense scans. Pre-registered test:
renormalization predicts the increment-decay exponent accelerates WITHIN a
CF convergent block and RESETS at block boundaries (sawtooth), vs secular
monotone increase or flat. Control: rational shadow flat at exponent ~2.
CF scale structure: within-block records dense up to length 24727 (= weight
15601, the quotient-23 deep convergent), next block starts at 75235."""
import numpy as np, math, json

def load(fn):
    d=np.load(fn)
    return d['cr'],d['ci'],d['pb']

def pick_series(cr,ci,pb,off,nmin=3000):
    n=np.arange(len(cr))
    z=cr[:,off]+1j*ci[:,off]
    good=(~np.isnan(z.real))&(pb[:,off]>1e-8)&(n>=nmin)&(n<len(cr)-1)
    idx=np.where(good)[0]
    return idx,z[idx]

def incr_exponent(idx,z,halflog=0.18):
    """local decay exponent of increments via regression in sliding log window"""
    dz=np.abs(np.diff(z))
    nn=idx[1:].astype(float)  # position of increment
    lg=np.log(nn); ly=np.log(dz+1e-300)
    out=[]
    for i in range(len(nn)):
        lo,hi=lg[i]-halflog,lg[i]+halflog
        m=(lg>=lo)&(lg<=hi)
        if m.sum()<8: continue
        A=np.vstack([lg[m],np.ones(m.sum())]).T
        sol,res,rank,sv=np.linalg.lstsq(A,ly[m],rcond=None)
        out.append((nn[i],-sol[0]))
    return np.array(out)

def sample_at(exp_arr,positions):
    r=[]
    for p in positions:
        j=np.argmin(np.abs(exp_arr[:,0]-p))
        r.append((p,exp_arr[j,1]))
    return r

# key scale positions
scales=[485,1539,2593,4850,10000,18403,24727,35000,50000,65000,75235,90000,110000,119000]
for name,fn in (('irr','data/cst-dense-irr.npz'),('rat19/12','data/cst-dense-rat19-12.npz')):
    cr,ci,pb=load(fn)
    print(f'=== {name} ===')
    for off in (1,2,4):
        idx,z=pick_series(cr,ci,pb,off)
        ex=incr_exponent(idx,z)
        if len(ex)==0: print(f'  off{off}: no data'); continue
        vals=sample_at(ex,scales)
        line=' '.join(f'{p//1000}k:{v:.2f}' for p,v in vals if p<=ex[-1,0])
        print(f'  off{off} ({len(ex)} pts): {line}')
        # reset test: mean exponent in three zones
        def zone(a,b):
            m=(ex[:,0]>=a)&(ex[:,0]<=b)
            return ex[m,1].mean() if m.sum() else float('nan')
        z1=zone(15000,24000)   # end of certificate block
        z2=zone(30000,70000)   # the gap / transition zone
        z3=zone(80000,118000)  # new block
        print(f'         zones: pre-24k {z1:.3f} | mid {z2:.3f} | post-75k {z3:.3f}')
