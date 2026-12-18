"""Replay a recovered cubic cut and full equal-multiplier cut obstructions."""
from math import gcd


def affine(word):
    s = c = 0
    for a in word:
        c = 3*c + 2**s
        s += a
    return 2**s, 3**len(word), c


def recovered_control():
    r, k = 17, 5
    u = [1+2*((j+1)*k//r-j*k//r) for j in range(r)]
    j = next(j for j in range(r-1) if u[j:j+2] == [1, 3])
    tail = u[:]
    tail[j:j+2] = [3, 1]
    w = u*8+tail
    i = next(i for i in range(len(w)) if w[i] == w[(i+1)%len(w)] == 1)
    w = w[i:]+w[:i]
    p = 19
    translation, slopes = 0, []
    for part in (w[:1], w[1:2], w[2:]):
        A, B, C = affine(part)
        inv = pow(A, -1, p)
        slope = B*inv % p
        slopes.append(slope)
        translation = (slope*translation + C*inv) % p
    A, B, C = affine(w)
    if slopes != [11]*3 or translation == 0 or (A-B) % p or translation != C*pow(A,-1,p)%p:
        raise ArithmeticError("cubic cut did not detect the surviving factor")
    print(f"Recovered 19-control: part lengths (1, 1, {len(w)-2}); slopes {slopes}; "
          f"translation {translation}")


def multiplicity(n):
    e = 0
    while n % 11 == 0:
        n //= 11
        e += 1
    return e


def replay(n, e):
    target = (3**(3*n)).bit_length()
    least = (target-4*n+9)//10
    modulus = 11**e
    k = next(k for k in range(least, least+11**(e-1))
             if pow(2,4*n+10*k,modulus) == pow(3,3*n,modulus))
    if not 0 < k < n or gcd(n,k) != 1 or n%11 == 0:
        raise ArithmeticError("inputs do not distinguish a primitive word")
    w = []
    for j in range(n):
        w.extend((1, 1, 2+10*((j+1)*k//n-j*k//n)))
    A, B, F = affine(w)
    D = A-B
    if D <= 0 or D%modulus or F%11 == 0:
        raise ArithmeticError("required surviving prime power missing")
    current = 1
    residues = set()
    x = lo = F
    for a in w:
        residues.add(current)
        current = current*3*pow(2,-a,11)%11
        x, rem = divmod(3*x+D, 2**a)
        if rem or x%2 == 0:
            raise ArithmeticError("incorrect odd valuation")
        lo = min(lo,x)
    if current != 1 or x != F:
        raise ArithmeticError("failed closure")
    for mult in range(2,11):
        powers = {pow(mult,i,11) for i in range(10)}
        if any({a*b%11 for b in powers} <= residues for a in residues):
            raise ArithmeticError("a root cut was not ruled out")
    b = D//gcd(D,F)
    print(n,k,e,len(w),multiplicity(D),multiplicity(b),lo//D,sorted(residues))


recovered_control()
print("n k requested_e least_odd_period v11_D v11_b floor_minimum prefix_residues")
for params in ((1073,1),(9869,2),(5418,3)):
    replay(*params)
