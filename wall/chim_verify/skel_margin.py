# For each record: decompose bubbles, then measure the SKELETON's margin
# profile: min_k (s''_k - k*rho) over the skeleton word (defective meander).
# The bubble budget sum(0.369a-0.631) should cover |min margin|.
import math
def parity_bits(n,L):
    w=[];v=n
    for _ in range(L):
        b=v&1;w.append(b);v=v//2 if b==0 else (3*v+1)//2
    return w
def leadrun(w):
    a=0
    for b in w:
        if b==1:a+=1
        else:break
    return a
records=[27,703,10087,35655,270271,362343,381727,626331,1027431,1126015,
         8088063,13421671,20638335,26716671,56924955,63728127,217740015,
         1200991791,1827397567,2788008987,12235060455,898696369947]
rho=math.log(2)/math.log(3)
for n in records:
    w=parity_bits(n,700);s=0;E=0
    for i,b in enumerate(w,1):
        s+=b
        if s>=i*rho-1e-12:E=i
        else:break
    # decompose to skeleton: track consumed positions
    cur=n; rem=E; levels=[]; consumed=0
    while True:
        cw=parity_bits(cur,min(rem,700))
        a=leadrun(cw)
        if a<2 or a>=rem-2: break
        m=(cur+1)>>a
        cur=(pow(3,a)*m-1)//2
        rem=rem-a-1; levels.append(a); consumed+=a+1
    # skeleton word = w[consumed:consumed+rem] realized by cur
    sk=w[consumed:consumed+rem]
    # margin profile of skeleton: s_k - k*rho_eff ... the skeleton's OWN
    # expanding-relevant margin is s_k - (k+offset)*rho; use raw s_k - k*rho
    ss=0;minm=1e9;argmin=0
    for k,b in enumerate(sk,1):
        ss+=b; m_=ss-k*rho
        if m_<minm:minm=m_;argmin=k
    budget=sum(0.36907*a-0.631 for a in levels)
    print(f"n={n:>12} E={E:3d} levels={levels} skel_len={rem:3d} skel_minmargin={minm:7.3f}@{argmin} budget={budget:6.3f} cover={budget>=-minm}")
