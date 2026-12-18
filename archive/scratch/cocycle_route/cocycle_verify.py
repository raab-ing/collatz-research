"""Verify cocycle/Markov factorization for E[Y]:
  sum_{p<=m} prof[p]  ==  sum_x P(x) * M(m,x),   P(x)=C(m,x)B(m,x)/C(L,w0)
This is the 'prefix memory' part of the cocycle split Y(uv)=Y(u)+2^{-H(u)}Y(v).
Also compute the suffix contribution E[2^{-H_x} Y(v)] and compare to tail prof sum.
"""
from fractions import Fraction
from exact_dp import minw_list, forward, backward, profile

def full(L,w0):
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    C=F[L][w0]
    B=backward(L,w0,mw)
    Pnum,den,_=profile(L,w0,mw,F,B)
    prof=[Fraction(Pnum[p],den) for p in range(L+1)]
    return F,G,B,C,prof,den,mw

def check(L,w0,m):
    F,G,B,C,prof,den,mw=full(L,w0)
    S=w0+1
    # prefix memory: sum_{p<=m} prof[p]
    pref_mem=sum(prof[1:m+1])
    # sum_x P(x) M(m,x):  P(x)=F[m][x]B[m][x]/C ; M(m,x)=G[m][x]/(3^S F[m][x])
    # => term = B[m][x]*G[m][x]/(3^S*C)
    alt=Fraction(0)
    xs=[]
    for x in range(0,w0+1):
        if F[m][x] and B[m][x]:
            Px=Fraction(F[m][x]*B[m][x],C)
            Mx=Fraction(G[m][x],(3**S)*F[m][x])
            alt+=Px*Mx
            xs.append((x,float(Px),float(Mx)))
    # suffix: sum_{p>m} prof[p] should equal E[2^{-H_x}Y(v)] (cocycle)
    suff_mem=sum(prof[m+1:L+1])
    print(f'L={L} w0={w0} m={m}: pref_mem={float(pref_mem):.6f} alt={float(alt):.6f} diff={float(pref_mem-alt):.3e}')
    print(f'   suff_mem={float(suff_mem):.6f}  M={float(sum(prof[1:])):.6f}')
    # distribution of x
    top=sorted(xs,key=lambda t:-t[1])[:8]
    print('   top x by P(x):',[(x,round(px,4),round(mx,3)) for x,px,mx in top])
    return pref_mem,alt,suff_mem

if __name__=='__main__':
    check(481,304,397)
    check(481,304,240)   # midpoint
    check(229,145,145)
