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
        assert x&1
        y=3*x+1; v=0
        while y%2==0: y//=2; v+=1
        a.append(v); x=y
    return a
rho=math.log(2)/math.log(3); theta=math.log(3)/math.log(2)
for n in [270271,1126015,898696369947,1827397567]:
    w=semi_word(n,600)
    s=0; Le=0
    for i,b in enumerate(w,1):
        s+=b
        if s>=math.floor(i*rho)+1: Le=i
        else: break
    if Le<10: print(n,"Le<10"); continue
    r_needed = Le  # letters <= positions
    ew=exp_word(n, r_needed+5)
    recon=''.join('1'+'0'*(a-1) for a in ew)
    match = recon[:Le]==''.join(map(str,w[:Le]))
    # find first r with W_r >= r*theta (violation) -> predicted Le
    W=0; pred=None
    for r,a in enumerate(ew,1):
        W+=a
        if W >= r*theta:  # strict: W > r*theta since never equal; >= catches float edge
            # violation first at i = ceil(r*theta) within block? positions W_{r-1}+1..W_r have s=r
            # need smallest i in block with i >= r*theta -> i0 = floor(r*theta)+1? s>=floor(i rho)+1 form:
            # violation at first i with s_i < floor(i*rho)+1 i.e. r <= floor(i*rho) i.e. i*rho >= r i.e. i >= r*theta
            i0 = math.ceil(r*theta - 1e-12)
            # but i0 must be > W_{r-1} (inside this block) and <= W_r
            pred = i0-1
            break
    print(f"n={n} Le={Le} pred_Le={pred} match={recon[:min(Le,len(recon))]==''.join(map(str,w[:min(Le,len(recon))])) and len(recon)>=Le} r_at_end={sum(1 for _ in ew)}")
