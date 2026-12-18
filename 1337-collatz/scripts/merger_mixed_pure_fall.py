#!/usr/bin/env python3
"""Mixed-offset fall/rebound trichotomy and a 256-to-1 visitor."""
import json

from merger_deficit_two_sieve import trace, offset


def rational_entry(delta, k):
    z, p, h = 1-(delta+1)*3**k, k, 0
    while p:
        if z % 2:
            p -= 1
            z = (z+3**p)//2
        else:
            z //= 2
        h += 1
    return h, z


def decode(n, den, length):
    w = []
    for _ in range(length):
        if n % 2:
            w.append("E")
            n = (n-den)//2
        else:
            w.append("O")
            n = 3*n//2
    return n, "".join(w)


def agrees(delta,k,h,r,entry_h,entry_x):
    den = 3**k
    z,W = decode(delta*den+2**h-1,den,h+r)
    actual = z == 0 and W.count("O") == k+r
    predicted = False
    if h >= entry_h and entry_x >= 0:
        x,s = entry_x,0
        for _ in range(h-entry_h):
            s += x % 2
            x = (3*x+1)//2 if x % 2 else x//2
        if s <= r:
            res,V = decode(3**s-1-x,1,r)
            predicted = res == 0 and V.count("E") == s
    if actual != predicted:
        raise ArithmeticError(("mixed decoder disagreement",delta,k,h,r))
    return actual


def example():
    delta,k,repeats = 4,51,43
    h, n0 = rational_entry(delta,k)
    if (h,n0) != (80,0):
        raise ArithmeticError(("wrong rational zero",h,n0))
    K = 2*repeats+k
    gap = K-3*repeats
    u = pow(3**K,-1,2**h)
    n = 2**K*u-1
    m = ((n+1)>>gap)-5
    res,W = decode(delta*3**k+2**h-1,3**k,h)
    a = trace(n,"O"*K+"E"*h)
    b = trace(m,"OOE"*repeats+W)
    if (res or W.count("O") != k or offset(W) != 2**h-1+delta*3**k
            or not 0 < m < n or a[-1] != b[-1] or a[-1] < n
            or 3**K <= 2**(K+h)):
        raise ArithmeticError("wrong positive pair")
    return dict(K=K,h=h,k=k,shift=gap,delta=delta,u=u,n=n,visitor=m,
                target=a[-1],original_clock=K+h,incoming_clock=len(b)-1,W=W)


def main():
    deltas = [0,4,6,16]
    counts = []
    for delta in deltas:
        stats = [0,0,0,0]
        for k in range(1,41):
            tau,N = rational_entry(delta,k)
            stats[(N>0)-(N<0)+1] += 1
            for h in range(1,81):
                for r in range(5):
                    stats[3] += agrees(delta,k,h,r,tau,N)
        counts.append([delta,stats])
    print(json.dumps(dict(sample=dict(deltas=deltas,maximum_k=40,maximum_h=80,
                                     maximum_rebound=4,counts=counts),
                          example=example()),separators=(",",":")))


if __name__ == "__main__":
    main()
