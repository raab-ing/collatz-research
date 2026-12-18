# STAGE C: Green's functions, feedback sums, determinant, per-depth exact weights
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
def pp(p):
    a,b=p
    if b==0: return str(a)
    if a==0: return f'{b}r3'
    return f'{a}{"+" if b>=0 else ""}{b}r3'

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
def Lsub(A,B,N): return Ladd(A,Lscale(B,F(-1)),N)
def Ldiv(A,B,N):
    va,Ca=A; vb,Cb=B
    p=0
    while p<len(Cb) and Cb[p]==ZERO: p+=1
    vb2=vb+p; Cb2=Cb[p:]
    vout=va-vb2
    n=N+1
    out=[ZERO]*n
    rem=list(Ca)+[ZERO]*(n+len(Cb2)+2)
    b0inv=inv_pair(Cb2[0])
    for k in range(n):
        rk=rem[k] if k<len(rem) else ZERO
        ck=mul_pair(rk,b0inv)
        out[k]=ck
        if ck!=ZERO:
            for j in range(len(Cb2)):
                if k+j>=len(rem): break
                rem[k+j]=sub_pair(rem[k+j],mul_pair(ck,Cb2[j]))
    return (vout,out)
def Lpow_int(A,k,N):
    out=(0,[ONE])
    for _ in range(k):
        out=Lmul(out,A,N)
    return out
def Lval(A,sv):
    v,C=A
    acc=0.0
    for i,c in enumerate(C):
        acc+=(float(c[0])+float(c[1])*1.7320508075688772)*sv**(v+i)
    return acc
def coeff(A,ordr):
    v,C=A
    i=ordr-v
    if 0<=i<len(C): return C[i]
    return ZERO

with open('stageB_state.pkl','rb') as fh:
    st=pickle.load(fh)
z1,z2,z3,cp,c2,c3,zser,N=st['z1'],st['z2'],st['z3'],st['cp'],st['c2'],st['c3'],st['zser'],st['N']

# inverses
one=(0,[ONE])
inv2=Ldiv(one,z2,N)
inv3=Ldiv(one,z3,N)

def zk(zz,k):
    return Lpow_int(zz,k,N)
def invz_pow(inv,k):
    return Lpow_int(inv,k,N)

# A2f(k) = -c2 (z2^k - z1^k); A3f(k) = -c3 (z3^k - z1^k)
def A2f(k):
    return Lmul(Lscale(c2,F(-1)),Lsub(zk(z2,k),zk(z1,k),N),N)
def A3f(k):
    return Lmul(Lscale(c3,F(-1)),Lsub(zk(z3,k),zk(z1,k),N),N)

# geometric sums — inv is valuation-0 series with leading 1 hmm — careful: at s=0 inv2 -> 1/1=1 hmm
# sumx(x) = x/(1-x); sumjx(x) = x/(1-x)^2 ; sumw = sumx + 3/2 sumjx
def sumw(x):
    xinv=x
    oneMinusX=Lsub((0,[ONE]),xinv,N)
    num=sumx_num=xinv
    sx=Ldiv(xinv,oneMinusX,N)
    sq=Lmul(oneMinusX,oneMinusX,N)
    sjx=Ldiv(xinv,sq,N)
    return Ladd(sx,Lscale(sjx,F(3,2)),N)

W2=Ladd(Lscale(A2f(1),F(3,2)),Lscale(A2f(2),F(1,4)),N)
W3=Ladd(Lscale(A3f(1),F(3,2)),Lscale(A3f(2),F(1,4)),N)
print('assembling J...')
Jser=Ladd(Lmul(W2,sumw(inv2),N),Lmul(W3,sumw(inv3),N),N)
# delta correction: (1/4)(Gpos(2,1)-Gneg(2,1)) * (5/2)
# Gneg(k,j) = -c2(z2^k - z1^k) z2^{-j} - c3(z3^k - z1^k) z3^{-j}
# Gpos(k,j) = cp z1^{k-j} + (c2 z2^{-j} + c3 z3^{-j}) z1^k
def zpow_signed(zz,m):
    # integer power, possibly negative — via division for negative
    if m>=0: return Lpow_int(zz,m,N)
    return Ldiv((0,[ONE]),Lpow_int(zz,-m,N),N)
def Gneg(k,j):
    t1=Lmul(Lscale(c2,F(-1)),Lmul(Lsub(zpow_signed(z2,k),zpow_signed(z1,k),N),zpow_signed(z2,-j),N),N)
    t2=Lmul(Lscale(c3,F(-1)),Lmul(Lsub(zpow_signed(z3,k),zpow_signed(z1,k),N),zpow_signed(z3,-j),N),N)
    return Ladd(t1,t2,N)
def Gpos(k,j):
    t1=Lmul(cp,zpow_signed(z1,k-j),N)
    sc=Ladd(Lmul(c2,zpow_signed(z2,-j),N),Lmul(c3,zpow_signed(z3,-j),N),N)
    t2=Lmul(sc,zpow_signed(z1,k),N)
    return Ladd(t1,t2,N)
delta=Lscale(Lsub(Gpos(2,1),Gneg(2,1),N),F(1,4)*F(5,2))
Jser=Ladd(Jser,delta,N)
print('assembling Rl1...')
R2=A2f(1);R3=A3f(1)
Rl1=Ladd(Lmul(R2,sumw(inv2),N),Lmul(R3,sumw(inv3),N),N)
print('determinant and inverse...')
det=Ladd((0,[ONE]),Lmul(Lscale(zser,F(4))/1 if False else Lscale(Lmul(zser,(0,[scale_pair(ONE,F(4))]),N),F(1,27)),N) if False else (0,[ONE]),N)
# cleaner: det = 1 + (4z/27) Jser
fz=Lscale(zser,F(4,27))
det=Ladd((0,[ONE]),Lmul(fz,Jser,N),N)
uden=Ldiv((0,[ONE]),det,N)
print('per-depth extraction:')
results={}
for jf in range(1,7):
    Fser=Ladd(Lscale(Gneg(1,jf),F(3,2)),Lscale(Gneg(2,jf),F(1,4)),N)
    G15=Gneg(1,jf)
    user=Lmul(Fser,uden,N)
    term=Lmul(Lmul(fz,Rl1,N),user,N)
    B=Lsub(G15,term,N)
    results[jf]=B
    v,C=B
    row=[]
    for o in range(v,min(v+7,N+1)):
        row.append((o,coeff(B,o)))
    print(f'  j={jf}: valuation {v}')
    for o,c in row:
        if c!=ZERO: print(f'     s^{o}: {pp(c)}')
print()
print('EXACT WEIGHTS — coefficient of s^3 per depth (tilted frame):')
w={}
for jf in results:
    c=coeff(results[jf],3)
    w[jf]=c
    print(f'  w({jf}) = {pp(c)}   = {float(c[0])+float(c[1])*1.7320508:.6f}')
print()
print('first differences:')
prev=None
for jf in sorted(w):
    if prev is not None:
        dd=sub_pair(w[jf],w[prev])
        print(f'  w{jf}-w{prev} = {pp(dd)}')
    prev=jf
with open('exact_weights.pkl','wb') as fh:
    pickle.dump({'w':w,'results':results},fh)
print()
print('numeric validation at s=0.05 vs mpmath pipeline:')
sv=0.05
for jf in [1,5]:
    print(f'  j={jf}: laurent {Lval(results[jf],sv):.8f}')
