"""Position-resolved memory decomposition, exact logsumexp DP."""
import numpy as np, math
ALPHA=math.log2(3.0);rho=1/ALPHA
LR=math.log(rho);L1R=math.log(1-rho);NINF=-np.inf

def amin_array(n):
    am=np.zeros(n+2,dtype=int)
    for t in range(1,n+2):
        a=int(math.floor(t/ALPHA))+1
        while 3**a<=2**t:a+=1
        while a>0 and 3**(a-1)>2**t:a-=1
        am[t]=a
    return am

def run(n,wn):
    am=amin_array(n)
    Wmax=n+2
    LF=np.full((n+1,Wmax),NINF)
    LF[0,0]=0.0
    for t in range(n):
        up=np.full(Wmax,NINF);up[1:]=LF[t,:-1]+LR
        dn=LF[t]+L1R
        nxt=np.logaddexp(up,dn)
        nxt[:am[t+1]]=NINF
        LF[t+1]=nxt
    LB=np.full((n+1,Wmax),NINF)
    if wn>=Wmax:return None
    LB[n,wn]=0.0
    for t in range(n-1,-1,-1):
        # from (t,w): up to (t+1,w+1) weight LR; down to (t+1,w) weight L1R
        up=np.full(Wmax,NINF);up[:-1]=LB[t+1,1:]+LR
        dn=LB[t+1]+L1R
        cur=np.logaddexp(up,dn)
        cur[:am[t]]=NINF
        LB[t]=cur
    # joint memory weights: up-step at time t from (t,w): LF[t,w]+LR+LB[t+1,w+1]
    mem=np.zeros(n+1)
    lgmax=NINF
    pieces=[]
    for t in range(n):
        ws=np.arange(Wmax)
        valid=(ws>=am[t])&(ws+1<Wmax)
        lg=LF[t]+LR+np.roll(LB[t+1],-1)
        lg[-1]=NINF
        lg[~valid]=NINF
        if np.max(lg)>NINF:
            pieces.append((t,lg))
            lgmax=max(lgmax,np.max(lg))
    for t,lg in pieces:
        ws=np.arange(Wmax)
        incs=np.power(2.0,-(ALPHA*ws-t))
        mem[t]=np.sum(np.exp(lg-lgmax)*np.where(np.isfinite(lg),incs,0.0))
    return mem

def main():
    print('window decomposition (fractions of total memory mean):')
    print(f"{'n':>6} {'left128':>8} {'right128':>8} {'middle':>8} {'midhalf':>8}")
    profs={}
    for n in [988,1976,3952]:
        w=1
        while 3**w<=2**n:w+=1
        mem=run(n,w)
        if mem is None:print(n,'failed');continue
        tot=mem.sum()
        T=128
        lft=mem[:T].sum()/tot;rgt=mem[n-T:].sum()/tot;mid=mem[T:n-T].sum()/tot
        midh=mem[n//4:3*n//4].sum()/tot
        print(f"{n:>6} {lft:>8.4f} {rgt:>8.4f} {mid:>8.4f} {midh:>8.4f}")
        profs[n]=(mem,tot)
        np.save(f'data/memprofile-{n}.npy',mem)
    if len(profs)>=2:
        ns=sorted(profs)
        print()
        print('middle ABSOLUTE scaling requires cross-n calibration;')
        print('but fraction scaling is exact: middle fraction ratios per doubling:')
        fr=[]
        for n in ns:
            mem,tot=profs[n]
            T=128
            fr.append(mem[T:n-T].sum()/tot)
        print('  fractions:',[round(x,5) for x in fr])
        if len(fr)>=3:
            print('  ratios:',[round(fr[i+1]/fr[i],3) for i in range(len(fr)-1)])

if __name__=='__main__':
    main()
