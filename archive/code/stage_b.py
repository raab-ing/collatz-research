# STAGE B: full exact pipeline in Laurent-series arithmetic over Q(sqrt3)
# representation: (v, coeffs) = s^v * sum coeffs[i] s^i, coeffs exact Q(sqrt3) pairs
import pickle
from fractions import Fraction as F

ZERO=(F(0),F(0)); ONE=(F(1),F(0))
def add_pair(p,q): return (p[0]+q[0], p[1]+q[1])
def sub_pair(p,q): return (p[0]-q[0], p[1]-q[1])
def mul_pair(p,q):
    a,b=p; c,d=q
    return (a*c+3*b*d, a*d+b*c)
def scale_pair(p,f): return (p[0]*f, p[1]*f)
def inv_pair(p):
    a,b=p
    den=a*a-3*b*b
    return (a/den,-b/den)
def neg(p): return (-p[0],-p[1])
def pp(p):
    a,b=p
    if b==0: return str(a)
    return f'{a}{"+" if b>=0 else ""}{b}r3'

# Laurent series: L = (v, C) with C list, C[0] != 0 conventionally
def Lmul(A,B,N):
    va,Ca=A; vb,Cb=B
    out=[ZERO]*(N+1)
    for i,a in enumerate(Ca):
        if i>N: break
        if a==ZERO: continue
        for j,b in enumerate(Cb):
            if i+j>N: break
            if b==ZERO: continue
            out[i+j]=add_pair(out[i+j],mul_pair(a,b))
    return (va+vb,out)
def Lscale(A,f):
    v,C=A
    return (v,[scale_pair(c,f) for c in C])
def Ladd(A,B,N):
    va,Ca=A; vb,Cb=B
    v=min(va,vb)
    out=[ZERO]*(N+1)
    for i in range(N+1):
        ia=i-(va-v); ib=i-(vb-v)
        c=ZERO
        if 0<=ia<len(Ca): c=add_pair(c,Ca[ia])
        if 0<=ib<len(Cb): c=add_pair(c,Cb[ib])
        out[i]=c
    return (v,out)
def Lsub(A,B,N):
    return Ladd(A,Lscale(B,F(-1)),N)
def Ldiv(A,B,N):
    # A/B: valuations subtract; denominator leading must be nonzero
    va,Ca=A; vb,Cb=B
    # find first nonzero in Cb
    p=0
    while p<len(Cb) and Cb[p]==ZERO: p+=1
    if p>=len(Cb): raise ValueError('division by zero series')
    vb2=vb+p; Cb2=Cb[p:]
    # rebase numerator relative order — result valuation va-vb2
    vout=va-vb2
    # numerator coeffs as-is; standard long division in coefficients
    n=N+1
    out=[ZERO]*n
    rem=list(Ca)+[ZERO]*(n)
    b0inv=inv_pair(Cb2[0])
    for k in range(n):
        rk=rem[k] if k<len(rem) else ZERO
        ck=mul_pair(rk,b0inv)
        out[k]=ck
        if ck!=ZERO:
            for j in range(len(Cb2)):
                if k+j>=n: break
                rem[k+j]=sub_pair(rem[k+j],mul_pair(ck,Cb2[j]))
    return (vout,out)
def Lconst(c):
    return (0,[c])
def Lpow_int(A,k,N):
    # integer power k>=0 of laurent series
    v,C=A
    out=(0,[ONE])
    for _ in range(k):
        out=Lmul(out,A,N)
    return out

def show(A,name,nterms=6):
    v,C=A
    print(f'{name} (valuation {v}):')
    for i,c in enumerate(C[:nterms]):
        print(f'   s^{v+i}: {pp(c)}')

with open('root_series.pkl','rb') as fh:
    d=pickle.load(fh)
u1=d['u1']; u2=d['u2']
N=10  # working truncation — order budget: divisions shift down up to 4, need s^5 reliable in B
# zeta1 = 1 + u1 — as laurent series (valuation 0)
z1=(0,[ONE]+u1[1:])
z2=(0,[ONE]+u2[1:])
zz=z1  # alias
# zeta3 = -8/(zeta1 zeta2)
prod=Lmul(z1,z2,N)
neg8=(0,[scale_pair(ONE,F(-8))])
z3=Ldiv(neg8,prod,N)
show(z3,'zeta3',4)
# validate: expect leading -8 - 8/3 s^2 ...
# constants: z = 1 - s^2 as series
zser=(0,[ONE,ZERO,scale_pair(ONE,F(-1))])
# q1 = -z(zeta1-zeta2)(zeta1-zeta3); cp = 27/q1 — NOTE need zeta1-zeta2 etc
def Ldiff(A,B,N):
    return Lsub(A,B,N)
d12=Lsub(z1,z2,N)
d13=Lsub(z1,z3,N)
d23=Lsub(z2,z3,N)
q1v=Lmul(d12,d13,N)
q2v=Lmul(Lsub(z2,z1,N),d23,N)
q3v=Lmul(Lsub(z3,z1,N),Lsub(z3,z2,N),N)
# q has factor -z hmm — incorporate
q1v=Lmul(q1v,Lscale(zser,F(-1)),N)
q2v=Lmul(q2v,Lscale(zser,F(-1)),N)
q3v=Lmul(q3v,Lscale(zser,F(-1)),N)
c27=(0,[scale_pair(ONE,F(27))])
cp=Ldiv(c27,q1v,N)
c2=Ldiv(c27,q2v,N)
c3=Ldiv(c27,q3v,N)
show(cp,'cp',4)
print()
print('checkpoint: constants assembled. saving state.')
with open('stageB_state.pkl','wb') as fh:
    pickle.dump({'z1':z1,'z2':z2,'z3':z3,'cp':cp,'c2':c2,'c3':c3,'zser':zser,'N':N},fh)
print('VALIDATION — numeric compare at s=0.1 vs mpmath pipeline values:')
def Lval(A,sv):
    v,C=A
    acc=0.0
    for i,c in enumerate(C):
        acc+=(float(c[0])+float(c[1])*1.7320508075688772)*sv**(v+i)
    return acc
sv=0.1
print(f'  zeta1 num {Lval(z1,sv):.6f}  zeta2 {Lval(z2,sv):.6f}  zeta3 {Lval(z3,sv):.6f}')
print('  (compare: roots of z(z+2)^3=27z at z=0.99)')
import numpy as np
zz_=0.99
rts=np.roots([zz_,6*zz_,12*zz_-27,8*zz_])
print('  numeric roots sorted by modulus:',sorted(rts,key=lambda x:abs(x)))
