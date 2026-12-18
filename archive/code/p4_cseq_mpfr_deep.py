# Deep high-precision c_p^{(j)} run for h_m algdep.  gmpy2.mpfr banded iterator.
import gmpy2, sys, time
from gmpy2 import mpfr
PMAX=int(sys.argv[1]) if len(sys.argv)>1 else 30000
N=int(sys.argv[2]) if len(sys.argv)>2 else int(1.6*PMAX)
PREC=int(sys.argv[3]) if len(sys.argv)>3 else 200
OUT=sys.argv[4] if len(sys.argv)>4 else 'p4_cseq_mpfr30k.txt'
gmpy2.get_context().precision=PREC
D=mpfr(729)/16
# banded What: bulk C(6,j) offsets -2..4, defect row0: coeff0=14 not 15
def step(v):
    n=len(v); w=[mpfr(0)]*n
    # i=0: 14*v0 +20*v1+15*v2+6*v3+1*v4
    if n>0: w[0]=14*v[0]
    if n>1: w[0]+=20*v[1]
    if n>2: w[0]+=15*v[2]
    if n>3: w[0]+=6*v[3]
    if n>4: w[0]+=v[4]
    # i=1: truncated bulk  v[-1]=0: 6v0+15v1+20v2+15v3+6v4+v5
    if n>0: w[1]+=6*v[0]
    if n>1: w[1]+=15*v[1]
    if n>2: w[1]+=20*v[2]
    if n>3: w[1]+=15*v[3]
    if n>4: w[1]+=6*v[4]
    if n>5: w[1]+=v[5]
    # bulk i>=2
    for i in range(2,n):
        s=mpfr(0)
        # offsets -2..4 -> i-2..i+4 coeffs C(6,0..6)
        lo=i-2
        for k in range(7):
            j=lo+k
            if 0<=j<n:
                s+=mpfr([1,6,15,20,15,6,1][k])*v[j]
        w[i]=s
    return w
t0=time.time()
with open(OUT,'w') as f:
    # v = e_1 (index1) start; record (What^p)_{j,1}/D^p = c_p^{(j)} for j=0..4
    v=[mpfr(0)]*N; v[1]=mpfr(1)
    f.write(' '.join(['0']*5)+'\n')  # p=0: c_0^{(j)}=delta_{j1}? handled below
    # actually record c_p^{(j)} = (What^p)_{j,1}/D^p ; (What^0)_{j,1}=delta_{j,1}
    # p=0 row: j=1 ->1
    # rewrite p=0 properly
    f.seek(0); f.truncate()
    row=['0']*5; row[1]='1'
    f.write(' '.join(row)+'\n')
    for p in range(1,PMAX+1):
        v=step(v)
        # c_p^{(j)} = v[j]/D^p for j=0..4
        Dp=D**p
        row=[gmpy2.nstr(v[j]/Dp,70) for j in range(5)]
        f.write(' '.join(row)+'\n')
        if p%1000==0:
            print(f'p={p} t={time.time()-t0:.0f}s',flush=True)
print('done',time.time()-t0)
