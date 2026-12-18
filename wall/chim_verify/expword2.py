import math
def semi_word(n, L):
    w=[]; x=n
    for _ in range(L):
        b=x&1; w.append(b)
        x=(3*x+1)//2 if b else x//2
    return w
def exp_word(n, r):
    a=[]; x=n
    for _ in range(r):
        assert x&1, (n,x)
        y=3*x+1; v=0
        while y%2==0: y//=2; v+=1
        a.append(v); x=y
    return a
rho=math.log(2)/math.log(3); theta=math.log(3)/math.log(2)
for n in [27,703,270271,1126015,898696369947]:
    w=semi_word(n,400)
    s=0; Le=0
    for i,b in enumerate(w,1):
        s+=b
        if s>=math.floor(i*rho)+1: Le=i
        else: break
    if Le<10: continue
    ew=exp_word(n,60)
    # reconstruct semi-word from exponents: block i = '1'+'0'*(a_i-1)
    recon=''.join('1'+'0'*(a-1) for a in ew)
    match = recon[:Le]==''.join(map(str,w[:Le]))
    # expanding <=> every prefix slope W_r/r <= theta ?
    W=0; slope_ok=True; firstbad=None
    for r,a in enumerate(ew,1):
        W+=a
        if W > r*theta + 1e-9:
            slope_ok=False; firstbad=(r,W,r*theta); break
    # Le should equal W at first slope violation (or Le=len region)
    print(f"n={n} Le={Le} recon_match={match} exps={ew[:10]} slope<=theta all60: {slope_ok} firstbad={firstbad} W_at_bad={firstbad[1] if firstbad else '-'}")
