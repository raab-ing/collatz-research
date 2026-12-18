# Full bubble decomposition of record words:
# w leading 1-run a -> n=2^a m-1, vp=(3^a m-1)/2 realizes tail u'=parity(vp)
# iterate on vp: its leading 1-run a2, etc. Track (a_j) and final skeleton.
def parity_word(n,L):
    w=[]
    for _ in range(L):
        w.append(n&1); n=n//2 if n%2==0 else (3*n+1)//2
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
for n in records:
    # get enough parity bits (E(n)+slack)
    import math
    # first compute E(n) quickly with big-int-free loop using float margin? use exact: track s,i and compare s*ln3 vs i*ln2
    w=[]; v=n; s=0; E=0
    for i in range(1,700):
        b=v&1; w.append(b); s+=b
        v=v//2 if b==0 else (3*v+1)//2
        if s*math.log(3)>=i*math.log(2): E=i
        else: break
    # decompose: current realizer cur=n, remaining word = w (E bits); strip bubbles
    cur=n; rem=E; levels=[]; skel=None
    while True:
        # parity word of cur, take rem bits
        cw=parity_word(cur, min(rem,700))
        a=leadrun(cw)
        if a<2 or a>=rem-2: skel=(cur,rem,a); break
        m=(cur+1)>>a
        assert (1<<a)*m-1==cur
        cur=(pow(3,a)*m-1)//2  # vp
        rem=rem-a-1
        levels.append(a)
        if rem<10 or len(levels)>20: skel=(cur,rem,None); break
    Asum=sum(levels)
    print(f"n={n:>12} E={E:3d} bubbles={levels} A={Asum} skel_n={skel[0]:>12} skel_len={skel[1]}")
