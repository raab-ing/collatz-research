#!/usr/bin/env python3
"""Apply the exact odd-run caps to the reference with a known mixed visitor."""
import json
from merger_927_bounded_odd_runs import screen, T

def main():
    n,m=180500631575004063,178071159596635807
    a,b=n,m
    word=""
    for _ in range(10):
        a=T(a)
    for _ in range(29):
        word+="O" if b%2 else "E"
        b=T(b)
    if b!=a or not 0<m<n:
        raise ArithmeticError("the known visitor failed")
    rows=[]
    for R in range(1,6):
        row=screen(n,111,R)
        rows.append(row)
        if row["first"] is not None:
            break
    print(json.dumps({"known_visitor":[n,m,10,29,a,word],
                      "known_odd_runs":sum(c=="O" and (j==0 or word[j-1]=="E")
                                           for j,c in enumerate(word)),
                      "screens":rows},indent=2))
if __name__=="__main__":
    main()
