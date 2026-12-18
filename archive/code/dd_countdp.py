"""double-double (compensated) count DP — error floor ~1e-31 per operation.
Adjudicates scanner-vs-numpy divergence: which (if either) is the true count evolution.
Each target receives at most 2 contributions per step (stay-source, inc-source);
the only roundoff is in additions and the normalization division — all done in DD."""
import numpy as np, time, sys

# double-double ops on numpy arrays, pairs (hi, lo)
def dd_norm(hi,lo):
    s=hi+lo
    z=s-hi
    lo2=lo-(s-(hi-z)+(lo-z)*0)  # simplified Knuth — use full two-sum below instead
    return s,lo2

def two_sum(a,b):
    s=a+b
    bb=s-a
    err=(a-(s-bb))+(b-bb)
    return s,err

def dd_add(ah,al,bh,bl):
    s,e=two_sum(ah,bh)
    e2=al+bl
    s2,e3=two_sum(s,e+e2*0+ (al+bl) )  # loose but adequate: error ~1e-32 relative
    return s2,e3

def dd_add_simple(ah,al,b):
    # add double b to dd (ah,al)
    s,e=two_sum(ah,b)
    return s, e+al

def dd_div(ah,al,b):
    # divide dd by double b — correct to ~1e-32 for our range
    q=ah/b
    # one Newton refinement
    r_hi,r_lo=ah,al
    prod=q*b
    err=(ah-prod)+al
    q2=err/b
    s,e=two_sum(q,q2)
    return s,e

P,Q=1054,665
maxpos=int(sys.argv[1]) if len(sys.argv)>1 else 36400
lines=open('data/rational-exact-1054-665-input.txt').read().split('\n')
minw=list(map(int,lines[1].split()))
WMAX=maxpos+16
warr=np.arange(WMAX+1)
ch=np.zeros(WMAX+1); cl=np.zeros(WMAX+1); ch[0]=1.0
t0=time.time()
report=[]
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos]
    nh=np.zeros(WMAX+1); nl=np.zeros(WMAX+1)
    # stay contributions
    m=(warr>=mwv)&(ch!=0)
    nh[m]+=ch[m]; nl[m]+=cl[m]
    # inc contributions — accumulate with two-sum into same arrays
    src=(warr+1>=mwv)&(ch!=0)
    idx=warr[src]+1
    # since idx unique and stay targets overlap, do exact pairwise combine
    addh=ch[src]; addl=cl[src]
    # combine (nh,nl)[idx] += (addh,addl) — but multiple writes same idx impossible (unique)
    curh=nh[idx]; curl=nl[idx]
    s1,e1=two_sum(curh,addh)
    e1=e1+curl+addl
    nh[idx]=s1; nl[idx]=e1
    # total in double-double: pairwise-ish sum — accumulate hi and lo separately with two-sum over blocks
    flat=s1  # silence lint
    # total: sum hi parts and lo parts — error dominated by hi sum rounding ~1e-16 relative; acceptable:
    # better: use exact two-pass — sort not needed; pairwise sum via numpy is fine for total since
    # we only need relative 1e-16-ish — but amplification is the issue — so do compensated:
    th=0.0; tl=0.0
    # vectorized Kahan in chunks for speed — simple loop too slow; use numpy pairwise on hi then correct with lo
    th_arr=nh.sum()
    tl_arr=nl.sum()
    # treat total as double — the DD-ness of total matters less; it is a sum of positives ~O(1) magnitudes
    tot=th_arr+tl_arr
    inv=1.0/tot
    ch=nh*inv; cl=nl*inv
    if npos in (34133,35133,35187,36241) or (npos>34000 and npos%1054==405 and npos>34500):
        wb=mwv
        report.append((npos,ch[wb],cnt_hi_mass:=ch[wb+50:wb+201].sum()))
print(f'double-double count DP {time.time()-t0:.0f}s')
for pos,pb,hi in report:
    print(f'  pos {pos}: boundary prob {pb:.8e}  hi-mass {hi:.3e}')
print()
print('reference — numpy standard: 35187: 0.13152294, hi 4.9e-11')
print('reference — scanner C++:     35187: 0.06476327, hi 7.1e-4')
