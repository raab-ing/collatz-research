"""Right-edge memory law: the backward process is the reflected walk
(increments +1 w.p. 1-rho, -beta w.p. rho, zero-mean), started at endpoint
height y, conditioned positive forever. Memory increments 2^{-H'} on backward
down-steps (-beta), where H' is the backward height AFTER the step.

Harmonic table for the reflected walk in (a,b) lattice coords:
backward up-step +1 in height means (a,b)->(a,b+1)?? derive: height x=alpha a - b.
backward +1 step (forward was a zero/down step): weight unchanged, time +1 backward...
We parametrize backward steps directly in height space on the same lattice:
backward up +1 : a unchanged? no - lattice coordinates must track weight/time
of the BACKWARD process itself. Define backward walk with its own weight/time:
bit' = reversed bits. weight' increments by 1 on backward down-steps (-beta in
height, i.e. forward ones). Simplest exact approach: mirror the forward table.
Height x' = alpha a' - b' where a' = backward weight, b' = backward time.
backward bit 1 (prob rho in forward measure -> backward increment -beta): (a'+1,b'+1)
backward bit 0 (prob 1-rho -> backward increment +1): (a',b'+1)
Same lattice geometry, same positivity condition x'>0, but roles of steps swapped:
step (1,1) has height +beta still?! Wait: height of backward state x'=alpha a'-b'.
backward increment for bit 1: (a'+1,b'+1) -> height change alpha*1-1 = +beta. Hmm.
Actually the backward height increment for a backward bit-1 is -beta (it's the negative
of forward). But the lattice coord change is the same (+1,+1). Contradiction means
backward state height is NOT alpha a'-b'. Resolution: backward height x'_s = y - (alpha a' - b')
reflected lattice. We track x' directly in units: starting x'=y, steps +1 (bit0) or
-beta (bit1), positivity x'>0, zero mean. Implement via fine lattice: since steps are
integer combinations: x' = y + Z where Z in lattice alpha*Z - Z. Use same (a,b) coords
with x' = y - (alpha a' - b')?? messy - instead track height numerically with exact
lattice key (da,db) offset from start: x' = y - alpha*da + db where (da,db) cumulative
backward (weight,time). Survival recursion: enumerate lattice offsets in box, backward
recursion on survival as before but with step probs: bit1 (+1 in a, +1 in b) prob rho;
bit0 (+0,+1) prob 1-rho -- IDENTICAL recursion to forward! Because backward lattice
coords evolve the same way; only the height MAP differs: x' = y - alpha da + db... 
wait that's wrong sign: forward height x = alpha a - b increases with a. backward height
x' must DECREASE when backward weight increases (backward down-step -beta corresponds to
backward weight +1). So x' = y - (alpha da - db) = y - alpha da + db. Positivity x'>0
means alpha da - db < y, i.e. backward states live BELOW the critical line - the
positive cone is inverted. Survival recursion on that inverted cone, same transition
structure. Implement directly.
"""
import numpy as np, math, time, json
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def build(T=800):
    t0=time.time()
    N=2*T+4
    # lattice coords (a,b), backward height offset h(a,b) = -alpha a + b (relative)
    # positivity: y + h > 0. y ~ O(1). Start state (0,0).
    # survival recursion: survive means never violate positivity along backward path.
    # transitions: bit1 prob rho -> (a+1,b+1); bit0 prob 1-rho -> (a,b+1). same as forward.
    # cone: h > -y, i.e., -alpha a + b > -y  <=>  b > alpha a - y.
    # Compute exact positivity via integer arithmetic: alpha a - b < y
    #  <=> log2(3^a / 2^b) < y <=> 3^a < 2^(b+y) -- y irrational-ish height; but endpoint
    # heights in strict layers are themselves alpha d0 - k0 for integers, so x' values are
    # alpha(a+d0)-(b+k0) exact lattice points. Hence positivity test exact: 3^(a+d0) vs 2^(b+k0).
    # Parametrize y = alpha dy - ky with integers (dy,ky). Then backward state height is
    # alpha(a+dy)-(b+ky) and positivity is 3^(a+dy) > 2^(b+ky) -- SAME cone as forward,
    # just shifted. So the reflected meander on this lattice is the same survival table
    # restricted to a shifted cone, but the TRANSITION probabilities differ in their effect:
    # bit1 (prob rho) now moves (a+1,b+1) deeper INTO negativity? No - same geometry:
    # the height map x'=alpha(a+dy)-(b+ky) increases with bit1 (+beta) and decreases with
    # bit0 (-1). Hmm wait that contradicts backward steps.
    #
    # Careful redo: backward bit1 (forward one): backward height change -beta.
    # backward bit0 (forward zero): backward height change +1.
    # In backward lattice coords: bit1 -> (a+1,b+1), bit0 -> (a,b+1).
    # height along backward path starting y: x' = y - beta*(#bit1) + 1*(#bit0).
    # with a=#bit1, b=#steps: #bit0=b-a, so x' = y - beta a + (b-a) = y - alpha a + b.
    # Positivity x'>0 <=> alpha a - b < y <=> with y=alpha dy - ky exact:
    # alpha(a+dy)-(b+ky) hmm sign: alpha a - b < alpha dy - ky <=> alpha(a-dy)-(b-ky)<0
    # <=> 3^(a-dy) < 2^(b-ky). The allowed cone is BELOW the critical line (inverted).
    # Steps: bit1 moves up-right (toward the line and beyond -> death), bit0 moves right.
    # Survival recursion same structure but cone inverted:
    print('framework ready')
    return T,N

# Direct implementation: survival recursion in (a,b) with inverted cone.
def compute_survival(dy,ky,T=700):
    """y = alpha*dy - ky exact lattice height. Returns table of survival probs."""
    N=2*T+4
    # positive states: 3^(a-dy) < 2^(b-ky)  i.e. backward height positive
    pos=np.zeros((N,N),dtype=bool)
    for a in range(N):
        for b in range(N):
            da,db=a-dy,b-ky
            # need exact compare 3^da < 2^db with possibly negative ints
            # use float height for precompute, exactness checked separately
            x=ALPHA*a-b-(ALPHA*dy-ky)
            # x' = y - alpha a + b > 0  <=> alpha a - b < y
            if (ALPHA*a-b) < (ALPHA*dy-ky) - 1e-12 or abs((ALPHA*a-b)-(ALPHA*dy-ky))<1e-12 and False:
                pass
            xprime=(ALPHA*dy-ky)-(ALPHA*a-b)
            if xprime>1e-11:
                pos[a,b]=True
    # recursion
    S=np.ones((N,N))
    for rem in range(1,T+1):
        newS=np.zeros_like(S)
        up=np.zeros_like(S);up[:-1,:-1]=S[1:,1:]   # bit1 (a+1,b+1) prob rho
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]      # bit0 (a,b+1) prob 1-rho
        newS=rho*up+(1-rho)*dn
        S=np.where(pos,newS,0.0)
    return S,pos

if __name__=='__main__':
    t0=time.time()
    # endpoint height for (k,d)=(4701,2966): y = alpha*2966 - 4701
    dy,ky=2966,4701
    y=ALPHA*dy-ky
    print('endpoint height y','%.6f'%y)
    S,pos=compute_survival(dy,ky,T=700)
    print('time','%.1f'%(time.time()-t0))
    print('S at start (0,0):','%.6e'%S[0,0],'pos',pos[0,0])
    np.savez_compressed('data/cst-harmonic-backward.npz',S=S,pos=pos,dy=dy,ky=ky)
    print('saved')
