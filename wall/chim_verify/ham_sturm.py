import math, sys
gam = math.log(2)/math.log(3)
def mech_word(N, rho=0.0):
    # lower mechanical word slope gamma: b_t = floor((t+1)g + rho) - floor(t*g + rho)
    return [int(math.floor((t+1)*gam+rho+1e-9))-int(math.floor(t*gam+rho+1e-9)) for t in range(N)]
def sturm_factors(N):
    # all length-N factors of mechanical word = N cyclic shifts approx (Sturmian has N+1 factors)
    # generate long mechanical word, take all windows
    L = 4*N+100
    bw = mech_word(L)
    return set(tuple(bw[i:i+N]) for i in range(L-N+1))
def ham(a,b): return sum(x!=y for x,y in zip(a,b))
def min_ham_to_sturm(word):
    N=len(word); best=N
    # nearest factor among windows of long mechanical word
    L=4*N+100; bw=mech_word(L)
    w=tuple(word)
    for i in range(L-N+1):
        d=ham(w,bw[i:i+N])
        if d<best: best=d
        if best==0: break
    return best
# test words: argmin words at various H from N=36 output
tests = {
 36: {'H1':'011011010110110110101101101011011011',
      'H4':'111011011100101111011101101011111011',
      'H8':'001111110111011110111111011111111011',
      'H14':'111111111111111111111111111111111111'},
 24: {'H1':'110110101101101011011011',
      'H4':'011110111011010111110111'},
}
for N,d in tests.items():
    for h,w in d.items():
        bits=[int(c) for c in w]
        mh=min_ham_to_sturm(bits)
        print(f'N={N} {h}: len={len(bits)} minHamming_to_sturm={mh}  ratio={mh/len(bits):.3f}')
