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
records=[(27,58),(703,80),(270271,163),(1126015,223),(898696369947,549),(1827397567,432)]
for n,Le in records:
    r = int(Le/theta)+15
    ew = exp_word(n, r)
    # keep only letters fully inside meander: cumulative weight <= Le
    W=0; m=0
    for a in ew:
        if W+a<=Le: W+=a; m+=1
        else: break
    seg=ew[:m]
    P=[0]
    for a in seg: P.append(P[-1]+a)
    rl=len(seg)
    # every-block upper rule within meander: sum <= ceil(h*theta)
    allupper=True; worst=None
    for i in range(rl):
        for j in range(i+1,rl+1):
            h=j-i; s=P[j]-P[i]
            if s > math.ceil(h*theta)+1e-9:
                allupper=False; worst=(i,j,h,s,round(h*theta,3)); break
        if not allupper: break
    # prefix rule (ours): all prefixes slope < theta -- should hold by construction
    pok=all(P[r_] < r_*theta+1e-9 for r_ in range(1,rl+1))
    print(f"n={n} Le={Le} meander_letters={rl} meander_weight={P[rl]} prefix_ok={pok} everyblock_upper={allupper} worst={worst}")
