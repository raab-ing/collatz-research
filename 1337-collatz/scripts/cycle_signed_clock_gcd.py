"""Replay alternating lifts and the published paired-resultant counterexamples."""
from math import gcd


def cycle(r, s, L, q):
    if gcd(r,s) != 1 or (q-1)*L > s-r or q%2 != 1:
        raise ArithmeticError("invalid scaling")
    D = 2**s-3**r
    N, previous = 0, 0
    for j in range(r):
        k = j*s//r
        rank = r*k-s*j+r-1
        i = rank//L
        k += int(1 <= i < q and i%2 == 1)
        if j and k <= previous:
            raise ArithmeticError("the lift is not a positive valuation word")
        N = 3*N+2**k
        previous = k
    if not s > previous:
        raise ArithmeticError("invalid last valuation")
    v = -pow(s,-1,r)%r
    x = pow(2,(1+s*v)//r,D)*pow(3,-v,D)%D
    y = pow(x,L,D)
    T = 0
    for _ in range(q):
        T = (1-y*T)%D
    g = gcd(D,N)
    if g != gcd(D,T):
        raise ArithmeticError("endpoint cancellation mismatch")
    def H(j):
        return gcd(D,pow(2,j*L,D)-(-1)**r,pow(3,j*L,D)-(-1)**s)
    if H(q) != gcd(D,pow(y,q,D)+1) or H(1)!=gcd(D,y+1):
        raise ArithmeticError("signed common-root gcd mismatch")
    if H(q)%g or (gcd(q,D)==1 and H(q)//H(1)!=g):
        raise ArithmeticError("cancellation does not agree with the sign tests")
    if q==3 and r%L==0:
        predicted = 7 if D%7==0 and L%2==1 and r//L%6 in (2,4) else 1
        if g != predicted:
            raise ArithmeticError("sixth-root classification mismatch")
    h = gcd(r,q*L)
    bound = 2**(q*L//h)-(-1)**(r//h)
    if bound%g:
        raise ArithmeticError("2-power restriction mismatch")
    print(r,s,L,q,D.bit_length(),g,H(q),H(1),bound.bit_length())


def poly_gcd(a, b, p):
    def trim(a):
        while a and a[-1] == 0:
            a.pop()
        return a
    a, b = [trim([x%p for x in w]) for w in (a,b)]
    while b:
        inv = pow(b[-1],-1,p)
        while len(a)>=len(b):
            d = len(a)-len(b)
            c = a[-1]*inv%p
            for i,x in enumerate(b):
                a[d+i] = (a[d+i]-c*x)%p
            trim(a)
        a,b = b,a
    inv = pow(a[-1],-1,p)
    return [x*inv%p for x in a]


def published_control(r,s,p,profile,expected):
    K = [j*s//r-d for j,d in enumerate(profile)]
    N = sum(3**(r-1-j)*2**k for j,k in enumerate(K))
    if K[0] != 0 or not all(a < b for a,b in zip(K,K[1:]+[s])) or gcd(r,s) != 1:
        raise ArithmeticError("nonprimitive or illegal prior-art word")
    exponents = [s*j-r*k for j,k in enumerate(K)]
    A = [int(i in exponents) for i in range(max(exponents)+1)]
    F2 = [-1]+[0]*(r-1)+[2]
    F3 = [-2]+[0]*(s-r-1)+[3]
    h, c2, c3 = poly_gcd(F2,F3,p),poly_gcd(A,F2,p),poly_gcd(A,F3,p)
    root = -h[0]%p
    v = sum(pow(root,i,p) for i in exponents)%p
    if len(h)!=2 or len(c2)<=1 or len(c3)<=1 or poly_gcd(A,h,p)!=[1]:
        raise ArithmeticError("paired scalar failure was not reproduced")
    if v != expected or v != N*pow(3,1-r,p)%p:
        raise ArithmeticError("the published endpoint does not match")
    print(r,s,p,N,root,v)


print("r s L q raw_D_bits cancellation H_q H_1 signed_power_bits")
for t in ((8,13,2,3),(20,37,5,3),(25,41,5,3),(11,20,2,3),
          (11,21,2,5),(306,485,1,179)):
    cycle(*t)
print("Published resultants: r s p numerator common_root endpoint")
published_control(10,19,17,[0,0,0,1,2,3,4,5,3,1],11)
published_control(11,21,5,[0,0,0,0,0,1,0,1,1,2,1],4)
