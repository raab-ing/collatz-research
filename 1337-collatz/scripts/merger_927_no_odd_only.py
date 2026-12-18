#!/usr/bin/env python3
"""Exclude all-even-budget-zero visitors on the known mixed 927 seed."""
import json


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def orbit(x,k):
    odds=0
    for _ in range(k):
        odds+=x%2
        x=T(x)
    return x,odds


def main():
    n,m=180500631575004063,178071159596635807
    y,p,words=n,0,[]
    nodes, required_precision = 0, 0
    # Targeted fixed seed: check precisely the 111 states before descent.
    for a in range(111):
        if y<n or 3**p<2**a:
            raise ArithmeticError("unexpected earlier descent")
        x,q=y,0
        while True:
            if x<n or 3**p*2**q<3**q*2**a:
                raise ArithmeticError(("odd-only smaller source or slope",a,q,x))
            if x%3!=2:
                break
            x=(2*x-1)//3
            q+=1
        words.append([a,p,q])
        prev,y=y,T(y)
        p+=prev%2
        if a+1==111 or y%3!=2:
            continue
        root=((2*y-1)//3,0,1) if not prev%2 else (4*y,2,0)
        stack=[root]
        while stack:
            x,e,q=stack.pop()
            nodes+=1
            required_precision=max(required_precision,q+1-p)
            if x<n or 3**p*2**(q+e)<3**q*2**(a+1):
                raise ArithmeticError(("smaller source or slope with nine evens",a+1,x,e,q))
            if x%3==0:
                continue
            if x%3==2:
                stack.append(((2*x-1)//3,e,q+1))
            if e<9:
                stack.append((2*x,e+1,q))
    if not (y<n and 3**p<2**111):
        raise ArithmeticError("no descent at the stated clock")
    ya,pa=orbit(n,10)
    yb,pb=orbit(m,29)
    if ya!=yb or (pa,pb)!=(7,19):
        raise ArithmeticError("trimmed ten-even witness failed")
    yn,pn=orbit(n,42)
    ym,pm=orbit(m,61)
    if not (yn==ym and 0<m<n):
        raise ArithmeticError("mixed witness failed")
    print(json.dumps(dict(n=n,m=m,preceding_nodes=len(words),
                          ternary_precision=max(q+1-p for a,p,q in words),
                          maximum_inverse_odds=max(q for a,p,q in words),
                          first_descent=[111,y,p],mixed_merge=[42,61,yn,pn,pm],
                          cap9_nodes=nodes,cap9_ternary_precision=required_precision,
                          trimmed_merge=[10,29,ya,pa,pb]),indent=2))


if __name__=="__main__":
    main()
