#!/usr/bin/env python3
"""Exact phase-locked pairs with prescribed late first meetings."""
import json

from merger_deficit_two_sieve import offset, trace


def record(K, D, P, Q, v, W, N, minus_orig, minus_alt):
    k = K  # the incoming prefix is a single E in both displayed families
    gap = K-1
    if (trace(-minus_orig-1,P)[-1] != -minus_orig-1 or
            trace(-minus_alt-1,Q)[-1] != -minus_alt-1 or
            len(P) != len(Q) or P.count("O") != Q.count("O")):
        raise ArithmeticError(("wrong negative phase",P,Q))
    delta = minus_alt-minus_orig//3**k
    if (minus_orig % 3**k or D != 2*delta+1 or
            W.count("O") != v.count("O")+k or
            offset(W)-offset(v) != delta*3**W.count("O")):
        raise ArithmeticError(("wrong phase / terminal offset",delta))
    g, surplus = k,[]
    for a,b in zip(P,Q):
        g += (a=="O")-(b=="O")
        surplus.append(g)
    if min(surplus) < 1 or g != k:
        raise ArithmeticError(("period is not separated",surplus))
    g, terminal = k,[]
    for a,b in zip(v,W):
        g += (a=="O")-(b=="O")
        terminal.append(g)
    if min(terminal[:-1]) < 1 or g:
        raise ArithmeticError(("terminal clock is not strict",terminal))

    word = P*N+v
    M = 2**len(word)
    u0 = (-offset(word)*pow(3**(K+word.count("O")),-1,M)) % M
    first = "O"*K+word
    other = "E"+Q*N+W
    p = 0
    for t,c in enumerate(first,1):
        p += c=="O"
        if 3**p < 2**t:
            raise ArithmeticError(("prefix coefficient contraction",K,N,t))
    # Each pair of distinct clocks on one arm has distinct affine slopes.
    # Hence there are finitely many exceptional u; choose very large and check.
    u = u0+M*(2**len(first))
    n = 2**K*u-1
    m = (n+1)//2**gap-D-1
    X,Y = trace(n,first),trace(m,other)
    common = set(X) & set(Y)
    if (not 0 < m < n or min(X)<n or X[-1]!=Y[-1] or len(set(X))!=len(X)
            or len(set(Y))!=len(Y) or common!={X[-1]}):
        raise ArithmeticError(("first meeting replay failed",K,N,n,m))
    return dict(K=K,N=N,period=P,partner_period=Q,terminal=v,
                partner_terminal=W,u_residue=u0,u=u,n=n,visitor=m,
                target=X[-1],clocks=[len(first),len(other)],shift=gap,delta=delta,
                period_gap=surplus,terminal_gap=terminal)


def main():
    groups = [(2,7,"EOO","OOE","EEEEEE","OEEEEO",9,4,(29,70)),
              (4,31,"EOOOEEEOOOO","OOOOEOOOEEE","EEOEEEEEEEE","OEEEEOEOOEO",
               81,16,(75,105))]
    rows = []
    for K,D,P,Q,v,W,B,C,ns in groups:
        for N in ns:
            rows.append(record(K,D,P,Q,v,W,N,B,C))
    print(json.dumps(rows,separators=(",",":")))


if __name__ == "__main__":
    main()
