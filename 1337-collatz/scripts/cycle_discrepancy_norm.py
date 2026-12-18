"""Replay the valuation-lift norm and its exact denominator checks."""
from math import gcd


def bareiss(a):
    p, sign = 1, 1
    n = len(a)
    for k in range(n-1):
        if a[k][k] == 0:
            i = next((i for i in range(k+1,n) if a[i][k]), None)
            if i is None:
                return 0
            a[i], a[k] = a[k], a[i]
            sign = -sign
        q = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j] = (a[i][j]*q-a[i][k]*a[k][j])//p
            a[i][k] = 0
        p = q
    return sign*a[-1][-1]


def run(r,s,intervals,mean_square_cap,determinant):
    d = s-r
    floor = [j*s//r for j in range(r+1)]
    u = [r*floor[j]-s*j+r-1 for j in range(r+1)]
    K = [x+int(any(lo<=y<hi for lo,hi in intervals)) for x,y in zip(floor,u)]
    a = [K[j+1]-K[j] for j in range(r)]
    edits = sum(a[j] != floor[j+1]-floor[j] for j in range(r))
    if min(a)<1 or K[0]!=0 or K[-1]!=s or gcd(r,s)!=1 or any(hi>d for lo,hi in intervals):
        raise ArithmeticError("inadmissible lift")
    D = 2**s-3**r
    N = sum(3**(r-1-j)*2**K[j] for j in range(r))
    v = -pow(s,-1,r) % r
    uu = (1+s*v)//r
    x = pow(2,uu,D)*pow(3,-v,D)%D
    terms = [(0,1)] + [(j,c) for lo,hi in intervals for j,c in ((lo,-1),(hi,1))]
    T = sum(c*pow(x,h,D) for h,c in terms) % D
    unit = pow(3,r-1,D)*pow(x,1-r,D)%D
    if pow(x,r,D)!=2 or pow(x,s,D)!=3 or N*(x-1)%D != unit*T%D:
        raise ArithmeticError("Bézout evaluation differs from the raw numerator")
    g = gcd(N,D)
    if (mean_square_cap is not None and D*D <= mean_square_cap**r) or g!=gcd(D,T) or g==D:
        raise ArithmeticError("norm bound did not certify nonintegrality")
    norm = "not expanded"
    if determinant:
        matrix = [[0]*r for _ in range(r)]
        for j in range(r):
            for h,c in terms:
                q,i = divmod(j+h,r)
                matrix[i][j] += c*2**q
        norm = abs(bareiss(matrix))
        if norm % g or (mean_square_cap is not None and norm*norm >= mean_square_cap**r):
            raise ArithmeticError("exact norm did not match the theorem")
    if mean_square_cap is None and not norm >= D > gcd(norm,D):
        raise ArithmeticError("size-failure control did not have the specified scope")
    spread = max(r*K[j]-s*j for j in range(r))-min(r*K[j]-s*j for j in range(r))
    print(r,s,intervals,edits,a.count(3),f"{spread}/{r}",D.bit_length(),g,norm)


print("r s raised_intervals changed_labels valuation_threes span raw_D_bits cancellation exact_norm")
run(5,8,((2,3),),None,True)
run(41,65,((8,20),),5,True)
run(41,65,((3,6),(8,10)),7,True)
run(306,485,((61,153),),5,False)
