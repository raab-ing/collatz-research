# Verify bubble recursion: word w length L, leading 1-run a.
# n = 2^a m - 1 (m odd). Tail u = w[a:] realized by v' = (3^a m - 1)/2 ?
# Check: parity word of v' equals u[1:] (u starts with 0 since v even).
import sys
def parity_word(n, L):
    w=[]
    for _ in range(L):
        w.append(n&1); n = n//2 if n%2==0 else (3*n+1)//2
    return w
def v2(x):
    c=0
    while x%2==0: x//=2; c+=1
    return c
# record n values and their E
records = [27,703,10087,35655,270271,362343,381727,626331,1027431,1126015,
           8088063,13421671,20638335,26716671,56924955,63728127,217740015,
           1200991791,1827397567,2788008987,12235060455,898696369947]
for n in records[:12]:
    # find E(n): longest expanding prefix
    w = parity_word(n, 700)
    s=0; E=0
    for i,b in enumerate(w,1):
        s+=b
        # expanding: 3^s >= 2^i  <=>  s*log3 >= i*log2 <=> s/i >= log2/log3... use logs
        import math
        if s*math.log(3) >= i*math.log(2): E=i
        else: break
    # leading 1-run a
    a=0
    for b in w:
        if b==1: a+=1
        else: break
    m = (n+1)>>a
    assert (1<<a)*m - 1 == n
    # v' = (3^a m - 1)/2 ; check parity word of v' == w[a+1:]? 
    # T^a(n) = 3^a m - 1 = 2 v' -> parity bit a+1 = 0, then v' orbit gives w[a+2:]
    v = (pow(3,a)*m - 1)
    assert v%2==0
    vp = v//2
    # parity word of vp should equal w[a+1:]  (positions a+2.. of n's word = vp's word shifted?)
    # T^{a+1}(n) = v/2 = vp. So parity bits from position a+2 onward = parity word of vp.
    wv = parity_word(vp, len(w)-a-1)
    tail = w[a+1:]  # bits a+2.. (0-indexed a+1..)
    match = sum(1 for x,y in zip(wv,tail) if x==y)
    # sizes
    import math
    print(f"n={n:>12} E={E:3d} a={a} m={m:>10} vp={(vp):>12} n/vp={n/vp:8.3f} (3/4)^a={0.75**a:.4f} tailmatch={match}/{len(tail)}")
