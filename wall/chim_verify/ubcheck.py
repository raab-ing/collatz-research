import math
def exp_word(n, r):
    a=[]; x=n
    for _ in range(r):
        assert x&1
        y=3*x+1; v=0
        while y%2==0: y//=2; v+=1
        a.append(v); x=y
    return a
theta=math.log(3)/math.log(2)
# For each record: get exponent word covering Le weight, check EVERY block slope <= theta (U upper rule)
# and lower rule: blocks h<=12 sum >= floor(h*theta)
records=[(27,58),(703,80),(270271,163),(1126015,223),(898696369947,549),(1827397567,432)]
for n,Le in records:
    # need r letters with weight >= Le; weight per letter ~1.585 -> r ~ Le/1.585*1.2
    r = int(Le/theta)+10
    ew = exp_word(n, r)
    W=sum(ew)
    # check all blocks: max block sum for length h vs ceil(h*theta)
    maxviol=0; worst=None
    # prefix sums P
    P=[0]
    for a in ew: P.append(P[-1]+a)
    rlen=len(ew)
    # every block [i,j): sum = P[j]-P[i], len h=j-i; U-rule: sum <= ceil(h*theta) for all blocks
    # also need sum >= floor(h*theta) for h<=12
    upper_ok=True; lower_bad=None
    for i in range(rlen):
        for h in range(1, min(13,rlen-i)+1):
            s=P[i+h]-P[i]
            if s > math.ceil(h*theta)-1e-9 and s > h*theta:  # sum <= ceil(h theta) means s <= ceil(h*theta)
                if s > math.ceil(h*theta): upper_ok=False; worst=(i,h,s,h*theta)
            if h<=12 and s < math.floor(h*theta):
                if lower_bad is None: lower_bad=(i,h,s,h*theta)
    # full upper rule for ALL block lengths (not just <=12): check max over all
    allupper=True; allworst=None
    for i in range(rlen):
        for j in range(i+1,rlen+1):
            h=j-i; s=P[j]-P[i]
            if s > math.ceil(h*theta)+1e-9:
                allupper=False; allworst=(i,j,h,s,round(h*theta,3)); break
        if not allupper: break
    print(f"n={n} r={rlen} W={W} shortblock_upper_ok={upper_ok} lower12_bad={lower_bad} ALLblocks_upper={allupper} worst={allworst}")
