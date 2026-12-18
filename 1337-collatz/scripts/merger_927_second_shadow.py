#!/usr/bin/env python3
"""Exact second reference points at the end of the first ladder shadows."""
import json

from merger_927_asynchronous_ladder import T


def main():
    n=10573308525478815
    x=n
    for _ in range(12):
        x=T(x)
    D0=418
    rows=[]
    groups={}
    for k in range(1,15):
        a=(x+1)//2**(2*k-1)-1
        lifted=a+3**14*2**(D0-11-2*k)
        L=D0-(11+2*k)
        odds=0
        for _ in range(L):
            odds+=a%2
            a=T(a)
            lifted=T(lifted)
        if a not in (1,2):
            raise ArithmeticError("reference did not enter the cycle")
        J=14+odds
        seed=a+3**J
        if lifted!=seed or seed<=2:
            raise ArithmeticError("bad next reference")
        y=seed
        p=0
        for b in range(20001):
            if y==1:
                break
            p+=y%2
            y=T(y)
        else:
            raise ArithmeticError(("next reference did not reach one",k))
        groups.setdefault((a,J),[]).append(k)
        rows.append({"k":k,"L":L,"phase":a,"exponent":J,"seed":seed,
                     "first_one":b,"second_odds":p,"discounted_exponent":J+p-b//2})
    print(json.dumps({"base_precision":D0,
                      "second_minimum_precision":max(row["first_one"] for row in rows),
                      "arms":rows,
                      "groups":[[r,J,ks] for (r,J),ks in groups.items()]},indent=2))


if __name__=="__main__":
    main()
