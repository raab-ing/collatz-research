"""E[T] = sum_q E[2^{-H_q}] position-marginal profile; edge localization check.
m_q := E[2^{-H_q}] = (1/C) sum_w F[q][w] B[q][w] * 2^q/3^w   for q=0..L-1.
Also compare E[T] increments to E[Y] increments (expect ratio 4/3)."""
from fractions import Fraction
from exact_dp import minw_list, forward, backward

def marginals(L,w0):
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    B=backward(L,w0,mw)
    C=F[L][w0]
    S=w0+1
    m=[Fraction(0) for _ in range(L)]
    for q in range(0,L):
        acc=Fraction(0)
        Fq=F[q];Bq=B[q]
        for w in range(0,w0+1):
            if Fq[w] and Bq[w]:
                # 2^{-H_q} = 2^q/3^w ; scaled by 3^S
                acc+=Fq[w]*Bq[w]*((1<<q)*(3**(S-w)))
        m[q]=Fraction(acc,(3**S)*C)
    return m,C

if __name__=='__main__':
    for (L,w0) in [(229,145),(481,304)]:
        m,C=marginals(L,w0)
        ET=sum(m)
        print(f'L={L} w0={w0}: E[T]={float(ET):.6f}')
        # profile: print m_q at selected positions
        for q in [0,1,2,3,5,10,20,50,100,150,200,250,300,350,400,450,470,475,478,479,480]:
            if q<L:
                print(f'  q={q:3d} (frac {q/L:.2f}): m={float(m[q]):.6f}')
        # edge concentration: sum first/last 50 vs total
        first=sum(m[:50]);last=sum(m[L-50:]);mid=sum(m[50:L-50])
        print(f'  first50={float(first):.3f} last50={float(last):.3f} mid={float(mid):.3f}')
