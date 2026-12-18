#!/usr/bin/env python3
"""Classify first reverse departures before the newly found clock-38 witness."""
import json


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def main():
    n = 334431135
    y, p = n, 0
    cap = 20
    all_rows = []
    mergers = []
    parity = ""
    for a in range(1,41):
        prev,y=y,T(y)
        p+=prev%2
        parity += "O" if prev%2 else "E"
        if (y<n) != (3**p<2**a):
            raise ArithmeticError("height and slope disagree")
        if a == 12:
            x0 = y
        if a == 18:
            crest = y
        if a == 20:
            restart = y
        if a == 38:
            m = (2*y-1)//3
            if y%3 != 2 or prev%2 != 0 or not 0 < m < n or T(m)!=y:
                raise ArithmeticError("bad competing predecessor")
            mergers.append([a, m, y, p])
        if y<n:
            break
        if a>=38:
            continue
        if y%3 != 2:
            continue
        stack = [((2*y-1)//3,0,1,"O")] if prev%2==0 else [(4*y,2,0,"EE")]
        count, precision, maxq = 0, 0, 0
        smaller, eventually = [], []
        while stack:
            x,e,q,w = stack.pop()
            count += 1
            maxq = max(maxq,q)
            # Enough ternary digits to detect even a failed odd test.
            precision = max(precision,q+1-p)
            if x<n:
                smaller.append([x,e,q,w])
                continue
            if 3**p*2**(q+e) < 3**q*2**a:
                eventually.append([x,e,q,w])
            if x%3==0:
                continue
            if e<cap:
                stack.append((2*x,e+1,q,w+"E"))
            if x%3==2:
                stack.append(((2*x-1)//3,e,q+1,w+"O"))
        all_rows.append(dict(clock=a,target=y,even_cap=cap,max_inverse_odds=maxq,
                             ternary_precision=precision,nodes=count,
                             smaller=sorted(smaller,key=lambda r:(r[1],r[2],r[0])),
                             eventual_only=eventually))
    h = ((x0+1)&-(x0+1)).bit_length()-1
    b = (crest&-crest).bit_length()-1
    ladder = []
    for k in range(1,h//2+1):
        w = ((crest+1)//3**(2*k-1)-1)//4
        z,s,delta,meet = w,restart,0,[]
        for j in range(1,17):
            delta += z%2-s%2
            z,s=T(z),T(s)
            if z==s and delta==2*k:
                meet.append(j)
        ladder.append([k,w,meet])
    print(json.dumps(dict(reference=n, tail_length=h, crest_halvings=b, ladder=ladder,
                          first_descent_clock=a, first_descent_value=y,
                          parity_to_descent=parity, fresh_merge=mergers,
                          nodes=sum(r["nodes"] for r in all_rows),
                          maximum_ternary_precision=max(r["ternary_precision"] for r in all_rows),
                          rows=all_rows),indent=2))


if __name__=="__main__":
    main()
