import sys, random
sys.setrecursionlimit(1000000)
random.seed(12345)

def reqs_upto(K):
    p2=[1]*(K+1); p3=[1]*(K+2)
    for i in range(1,K+1): p2[i]=p2[i-1]*2
    for i in range(1,K+2): p3[i]=p3[i-1]*3
    reqs=[0]*(K+1)
    for t in range(K+1):
        w=0
        while p3[w]<p2[t]: w+=1
        reqs[t]=w
    return reqs,p2,p3

K=80
reqs,p2,p3=reqs_upto(K)

def rand_fc_word(k):
    # random valid first-crossing word length k via randomized DFS with backtracking
    # constraint: w_t>=reqs[t] for t<=k-1, final w<=reqs[k]-1
    bits=[0]*k
    # forward pass: at each pos choose bit; must keep feasibility
    # feasibility: ones_so_far + remaining >= reqs[k]-1? no - final just <= reqs[k]-1 and prefixes >= reqs
    # we need w_{k-1} in [reqs[k-1], reqs[k]-1] and last bit 0
    # simple: random restart DFS
    def dfs(pos,w):
        if pos==k:
            return w<=reqs[k]-1
        L=pos+1
        opts=[]
        for b in (0,1):
            w2=w+b
            if w2>reqs[k]-1: continue
            if L<=k-1 and w2<reqs[L]: continue
            # must be able to satisfy remaining prefix constraints: max future ones = k-1-pos... 
            # remaining positions pos+1..k-1 (count k-1-pos) plus this bit already counted in w2
            # need for each future L'>L: w2 + (ones we can still add) >= reqs[L'] -- max add = k-L... 
            # cheap check: w2 + (k-L) >= reqs[k-1] (need enough ones left to meet last proper prefix)
            if w2 + (k-L) < reqs[k-1]: continue
            opts.append(b)
        if not opts: return False
        b=random.choice(opts)
        bits[pos]=b
        return dfs(pos+1,w+b)
    if dfs(0,0):
        return bits
    return None

def analyze(bits):
    k=len(bits); d=sum(bits)
    ones=[i for i,b in enumerate(bits) if b==1]
    q=sum(3**(d-i)*2**a for i,a in enumerate(ones,1))
    D=2**k-3**d
    mod=2**k
    inv=pow(pow(3,d,mod),-1,mod)
    r=(-q*inv)%mod
    if r==0: r=mod
    return q,D,r

# sample many words per k, track min ratio r/(q/D)
import fractions
worst={}
for k in range(10,61,2):
    best=None;bestw=None;cnt=0
    for _ in range(3000):
        w=rand_fc_word(k)
        if w is None: continue
        cnt+=1
        q,D,r=analyze(w)
        thr=fractions.Fraction(q,D)
        ratio=fractions.Fraction(r,1)/thr
        if best is None or ratio<best:
            best=ratio;bestw=''.join(map(str,w))
    print('k=%d sampled=%d min_ratio=%s word=%s'%(k,cnt,best,bestw),flush=True)
