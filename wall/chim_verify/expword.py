# Verify: semi-map parity word <-> exponent word (U-map) correspondence
# semi-map: odd -> (3n+1)/2, even -> n/2  (visit odd and even values)
# U-map: odd -> (3n+1)/2^v2(3n+1)  (visit odd values only), exponent a_i = v2(3n_i+1)
# Claim: semi-word position i has s_i odd-bits; expanding s_i >= i*rho  <=>  exponent-prefix slope W/r <= theta=log2(3)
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
for n in [27,703,270271,1126015]:
    w=semi_word(n,80)
    # find expanding prefix
    s=0; Le=0
    for i,b in enumerate(w,1):
        s+=b
        if s>=math.floor(i*rho)+1: Le=i
        else: break
    if Le<5: continue
    ew=exp_word(n, min(Le,40))
    # check: at semi-position i, s_i = #odd bits = #U-steps done, i = total weight?
    # weight of first r exponents should equal semi-position of r-th odd bit... verify:
    # semi position of j-th '1' bit = sum of first j exponents? 
    pos=0; ok=True; checks=0
    s_cnt=0
    for i,b in enumerate(w[:Le],1):
        if b:
            s_cnt+=1
            # this odd bit is the s_cnt-th odd value; exponent ew[s_cnt-1] tells zeros after
            # cumulative weight after s_cnt letters = sum ew[:s_cnt]
            W=sum(ew[:s_cnt]) if s_cnt<=len(ew) else None
            # semi-position i should equal W (total halvings) IF each odd semi-step = 1 halving of its own + zeros of previous?
            # test alternative: i == sum_{j<=s_cnt} ew[j-1]  ?
            if W is not None and i!=W: ok=False
            checks+=1
        # expanding check in exponent form: s_i >= i*rho  <=>  r*theta >= W ?
        # r=s_cnt, W=i -> s_cnt*theta >= i ?
        if s_cnt>0 and s_cnt*theta < i-1e-9: pass
    print(f"n={n} Le={Le} ew[:12]={ew[:12]} weight={sum(ew)} i==W_at_odd_bits: {ok} checks={checks}")
