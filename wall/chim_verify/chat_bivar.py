import cmath, math, sys, random
from collections import defaultdict
theta=math.log2(3.0)
def run(L,m,nts=40):
    # word weight L; observe X = letter-series S mod 2^L split: low m bits (realizer side)
    # and high L-m bits (spill). Joint char: exp(2pi i (t1*low/2^m + t2*high/2^{L-m}))
    # Per-letter term T_r = 2^{W_{r-1}} * 3^{-r} mod 2^L  (unsigned series; sign immaterial)
    # low = T mod 2^m, high = (T >> m) mod 2^{L-m}  -- but sums: low/high of SUM not sum of parts!
    # The series sum S = sum T_r mod 2^L -- low m bits = S mod 2^m, high = S>>m.
    # Joint phase needs S mod 2^L fully -- DP must track S mod 2^L -> state too big!
    # INSTEAD: track pair (S mod 2^m, carry into high) -- carry is unbounded -> can't.
    # Alternative: phase = t1*(S mod 2^m)/2^m + t2*(S div 2^m)/2^{L-m}
    # = (t1*S mod 2^m)/2^m + t2*(S - S mod 2^m)/2^L  -- the second term needs S mod 2^L.
    # Since 2^{L-m} | (S - S mod 2^m)?? NO. Write S = low + 2^m*high, high in [0,2^{L-m})
    # phase2 = t2*high/2^{L-m} = t2*(S-low)/2^L = t2*S/2^L - t2*low/2^L
    # total phase = t1*low/2^m + t2*S/2^L - t2*low/2^L
    # = low*(t1/2^m - t2/2^L) + S*t2/2^L
    # = low * (t1*2^{L-m}-t2)/2^L + S*t2/2^L
    # => joint char = exp(2pi i [ t2*S + (t1*2^{L-m}-t2)*low ] / 2^L )
    # where low = S mod 2^m. Both S mod 2^L and low = S mod 2^m are functions of S mod 2^L --
    # so char = f(S mod 2^L) -- a SINGLE character-like function of S! DP needs S mod 2^L -- too big.
    # BUT: f(S) = exp(2pi i [t2*S + c*low(S)]/2^L) -- not a group character (low is nonlinear).
    # However per-letter: S = sum T_r -> f is NOT multiplicative. Dead end for exact DP?
    # Workaround: approximate -- the joint distribution's Fourier at (t1,t2) can be gotten
    # by tracking S mod 2^L for SMALL L only. For L<=30, 2^L too big for state.
    # ALTERNATIVE: sample words, compute (low,spill) pairs, estimate correlation directly.
    print('analysis: joint char needs S mod 2^L -- using sampling instead')
    return
# sampling approach: generate random PSC words weight L, compute S mod 2^L,
# split low/high, measure correlation between low-small indicator and spill uniformity
def sample_words(L,n):
    # DP counts for weighted sampling: C(W,r) completions
    C=[[0]*(L+3) for _ in range(L+3)]
    for W in range(L,-1,-1):
        for r in range(0,min(W,L)+1):
            if W==L: C[W][r]=1; continue
            tot=0
            for a in range(1,L-W+1):
                W2=W+a; r2=r+1
                if W2>=r2*theta-1e-12: break
                if r2<=L: tot+=C[W2][r2]
            C[W][r]=tot
    out=[]
    for _ in range(n):
        W=0;r=0;letters=[]
        while W<L:
            # choose letter proportional to completions
            opts=[]
            for a in range(1,L-W+1):
                W2=W+a;r2=r+1
                if W2>=r2*theta-1e-12: break
                if r2<=L: opts.append((a,C[W2][r2]))
            tot=sum(c for _,c in opts)
            x=random.random()*tot; acc=0
            for a,c in opts:
                acc+=c
                if x<=acc: letters.append(a);W+=a;r+=1;break
        out.append(letters)
    return out
def seriesS(letters,L):
    mod=1<<L;W=0;r=0;s=0
    for a in letters:
        r+=1
        if W<L: s=(s+(1<<W)*pow(3,-r,mod))%mod
        W+=a
    return s
L=30;m=15;B=8
ws=sample_words(L,30000)
# X = S mod 2^L ; low = X mod 2^m (~ -r_w mod 2^m), spill = X>>m
# measure: P(low < 2^B) and spill distribution conditioned on low<2^B vs not
lows=[];spills=[]
for w in ws:
    S=seriesS(w,L); lows.append(S%(1<<m)); spills.append((S>>m)%(1<<(L-m)))
import statistics
small_idx=[i for i,x in enumerate(lows) if x<(1<<B)]
print(f'L={L} m={m}: n={len(ws)} P(low<2^{B})={len(small_idx)/len(ws):.4f} (uniform {2**(B-m):.4f})')
# spill uniformity conditioned: coarse chi2 mod 2^8
for name,idx in [('small',small_idx),('rest',[i for i in range(len(ws)) if i not in set(small_idx)])]:
    if len(idx)<50: print(name,len(idx),'skip');continue
    coarse=defaultdict(int)
    for i in idx: coarse[spills[i]%(1<<8)]+=1
    n=len(idx);chi=sum((coarse.get(j,0)-n/256)**2/(n/256) for j in range(256))
    print(f'  {name}: n={n} spill chi2(256)={chi:.0f} df=255')
