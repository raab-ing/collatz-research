# Do skeletons contain internal 1-runs (alternative decomposition)?
# And: is the skeleton's standalone word "almost expanding" (first violation
# near the end)?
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
    cur=n;rem=E;levels=[];consumed=0
    while True:
        cw=parity_bits(cur,min(rem,700));a=leadrun(cw)
        if a<2 or a>=rem-2:break
        m=(cur+1)>>a;cur=(pow(3,a)*m-1)//2
        rem-=a+1;levels.append(a);consumed+=a+1
    sk=w[consumed:consumed+rem]
    # internal 1-runs in skeleton
    runs=[];i=0
    while i<len(sk):
        if sk[i]==1:
            j=i
            while j<len(sk) and sk[j]==1:j+=1
            runs.append(j-i);i=j
        else:i+=1
    maxrun=max(runs) if runs else 0
    # skeleton standalone: first position where s_k < k*rho (pure expanding violation)
    ss=0;firstviol=None
    for k,b in enumerate(sk,1):
        ss+=b
        if ss<k*rho-1e-12 and firstviol is None:firstviol=k
    print(f"n={n:>12} E={E:3d} skellen={rem:3d} maxinternalrun={maxrun:2d} nruns={len(runs):2d} skel_firstviol={firstviol} (of {rem})")
