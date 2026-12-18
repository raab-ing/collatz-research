import mpmath as mp
mp.mp.dps=60
import numpy as np
OUT=open(r'weights_out.txt','w',buffering=1)
def log(*a):
    print(*a,file=OUT,flush=True)
def roots(z):
    cf=[z,6*z,12*z-27,8*z]
    rts=mp.polyroots(cf)
    z1=sorted(rts,key=lambda x:abs(x))[0]
    ext=[r for r in rts if abs(r)>1]
    z2=[r for r in ext if mp.re(r)>0][0]
    z3=[r for r in ext if mp.re(r)<0][0]
    return mp.re(z1),mp.re(z2),mp.re(z3)
def consts(z,z1,z2,z3):
    def Qp(ri,others):
        p=mp.mpf(1)
        for o in others: p*=(ri-o)
        return -z*p
    return 27/Qp(z1,[z2,z3]),27/Qp(z2,[z1,z3]),27/Qp(z3,[z1,z2])
def Gr(k,j,z,z1,z2,z3,cp,c2,c3):
    def gbulk(m):
        if m>=0: return cp*z1**m
        return -(c2*z2**m+c3*z3**m)
    return gbulk(k-j)-gbulk(-j)*z1**k
def BofzJ(z,jf):
    z1,z2,z3=roots(z)
    cp,c2,c3=consts(z,z1,z2,z3)
    def GG(k,j): return Gr(k,j,z,z1,z2,z3,cp,c2,c3)
    def Gw(j): return mp.mpf('1.5')*GG(1,j)+mp.mpf('0.25')*GG(2,j)
    F=Gw(jf)
    J=mp.mpf(0);Rl1=mp.mpf(0)
    jj=1
    while jj<3000:
        wj=Gw(jj);lj=(1+mp.mpf('1.5')*jj)
        J+=wj*lj
        Rl1+=GG(1,jj)*lj
        if jj>150 and abs(wj*lj)<mp.mpf('1e-40')*max(1,abs(J)): break
        jj+=1
    det=1+(4*z/27)*J
    u=F/det
    return GG(1,jf)-(4*z/27)*Rl1*u
def extract(jf,window):
    lo,hi,np_=window
    ss=np.linspace(lo,hi,np_)
    BB=[]
    for sv in ss:
        BB.append(float(BofzJ(mp.mpf(1)-mp.mpf(str(sv))**2,jf)))
    ssq=np.array(ss);BBa=np.array(BB)
    A=np.vstack([ssq**i for i in range(8)]).T
    cf=np.linalg.lstsq(A,BBa,rcond=None)[0]
    return cf
log('window stability at j=5 (exact symbolic target -50.03703067):')
for window in [(0.008,0.02,20),(0.004,0.012,20),(0.002,0.007,20),(0.001,0.004,20)]:
    v=extract(5,window)[3]
    log(f'  window {window}: b3 = {v:.6f} err {v+50.03703067:+.6f}')
log('')
b3s={}
full={}
for jf in range(1,9):
    cf=extract(jf,(0.001,0.004,20))
    b3s[jf]=cf[3]
    full[jf]=cf
    log(f'j={jf}: b3 = {cf[3]:.8f}')
log('')
ws=[b3s[j] for j in sorted(b3s)]
log('first differences:')
for i in range(len(ws)-1):
    log(f'  {ws[i+1]-ws[i]:.8f}')
from sympy import nsimplify,sqrt
log('')
log('nsimplify identifications:')
for j in sorted(b3s):
    log(f'  w({j}) ~ {nsimplify(b3s[j],[sqrt(3)])}')
sl=(ws[-1]-ws[0])/7
log(f'mean slope {sl:.8f} ~ {nsimplify(sl,[sqrt(3)])}')
log(f'intercept w1-slope: {ws[0]-sl:.8f} ~ {nsimplify(ws[0]-sl,[sqrt(3)])}')
log('DONE')
OUT.close()
