"""TRULY compensated count DP: double-double additions + EXACT power-of-2 rescaling
(rescale divides by 2^e — zero rounding error in binary FP).
Noise floor ~1e-31 per step. The definitive adjudicator for the count DP."""
import numpy as np, time, sys

def two_sum(a,b):
    s=a+b
    bb=s-a
    err=(a-(s-bb))+(b-bb)
    return s,err

P,Q=1054,665
maxpos=int(sys.argv[1]) if len(sys.argv)>1 else 36400
lines=open('data/rational-exact-1054-665-input.txt').read().split('\n')
minw=list(map(int,lines[1].split()))
WMAX=maxpos+16
warr=np.arange(WMAX+1)
ch=np.zeros(WMAX+1); cl=np.zeros(WMAX+1); ch[0]=1.0
t0=time.time()
report=[]
scale_exp=0  # track 2^scale_exp overall factor
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos]
    nh=np.zeros(WMAX+1); nl=np.zeros(WMAX+1)
    m=(warr>=mwv)&((ch!=0)|(cl!=0))
    nh[m]+=ch[m]; nl[m]+=cl[m]
    src=(warr+1>=mwv)&((ch!=0)|(cl!=0))
    idx=warr[src]+1
    curh=nh[idx]; curl=nl[idx]
    s1,e1=two_sum(curh,ch[src])
    e1=e1+curl+cl[src]
    # fold e1 into hi/lo properly
    s2,e2=two_sum(s1,e1)
    nh[idx]=s2; nl[idx]=e2
    # exact rescale: find max magnitude, divide by power of 2 (exact)
    mx=nh.max()
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)  # exact power of two
        ch=nh*fac; cl=nl*fac   # multiplication by exact power of 2 — EXACT, no rounding
        scale_exp+=e
    else:
        ch=nh; cl=nl
    if npos in (34133,35133,35187,36241):
        wb=mwv
        # normalize for reporting: prob = mass/sum — compute ratio at this snapshot
        tot=ch.sum()+cl.sum()
        report.append((npos,ch[wb]/tot,(ch[wb+50:wb+201].sum())/tot))
print(f'exact-rescale DD count DP {time.time()-t0:.0f}s')
for pos,pb,hi in report:
    print(f'  pos {pos}: boundary prob {pb:.8e}  hi-mass {hi:.3e}')
print()
print('reference — numpy standard: 35187: 0.13152294, hi 4.9e-11')
print('reference — scanner C++:     35187: 0.06476327, hi 7.1e-4')
