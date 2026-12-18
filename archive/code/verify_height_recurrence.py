# -*- coding: utf-8 -*-
"""verify_height_recurrence.py — machine-check W1: the height recurrence.
Runs exact deformed DP tracking counts by HEIGHT (not lane), then verifies:
    G_n(H) = a(H-7) G_{n-1}(H-7) + G_{n-1}(H+12)   for all valid H, n
where a(H) = omega^{2^{-H/12}} twist on up-steps, positivity H>=1 enforced.
Height steps: +7 up, -12 down. Start: height 7 after first step? — check init.
This is the exact finite-n version of the generating-function recurrence of
Step 3.1 — verifying it is verifying the recurrence derivation itself."""
from mpmath import mp, mpf, mpc, pi, exp, power
mp.dps=50

def run(nmax=30):
    omega=mpc(1)
    def a(H):
        return exp(mpc(0,-2*pi*power(mpf(2),mpf(-H)/mpf(12))/27))
    # state: dict height -> (count, zsum); step +7 up (twisted), -12 down
    # initial walk: starts at height 0, first step must be up to height 7
    # positivity: heights >= 1 required after each step (height 0 only at start)
    # here use height coordinate directly: at each step height += 7 (up) or -= 12 (down)
    G=[{}]
    G[0]={0:(1,mpc(1))}
    hist=[G[0]]
    for n in range(1,nmax+1):
        cur={}
        for h,(c,zv) in hist[-1].items():
            if h==0:
                # first step must be up
                hn=h+7
                if hn>=1:
                    oc,oz=cur.get(hn,(0,mpc(0)))
                    cur[hn]=(oc+c,oz+zv*a(hn))
            else:
                # down step: allowed if stays positive
                hd=h-12
                if hd>=1:
                    oc,oz=cur.get(hd,(0,mpc(0)))
                    cur[hd]=(oc+c,oz+zv)
                # up step always allowed
                hu=h+7
                oc,oz=cur.get(hu,(0,mpc(0)))
                cur[hu]=(oc+c,oz+zv*a(hu))
        hist.append(cur)
    # verify recurrence: for n>=2, G_n(H) = a(H-7)G_{n-1}(H-7) + G_{n-1}(H+12)
    # where the up-term twist applies at the ARRIVAL height hmm — careful:
    # in the DP the twist applies at arrival height hu on the up-step.
    # recurrence form: contribution from up-step into H comes from H-7 with twist a(H)
    # NOTE — the doc writes a(H-7): need to determine the correct convention empirically.
    print('verifying recurrence identities (both twist conventions):')
    maxresA=maxresB=mpf(0)
    cntA=cntB=0
    for n in range(2,len(hist)):
        for H,(c,zv) in hist[n].items():
            # convention A: twist at arrival height H
            src_up=hist[n-1].get(H-7,(0,mpc(0)))
            src_dn=hist[n-1].get(H+12,(0,mpc(0)))
            predA=src_up[1]*a(H)+src_dn[1]
            predB=src_up[1]*a(H-7)+src_dn[1]
            rA=abs(predA-zv); rB=abs(predB-zv)
            if rA>maxresA: maxresA=rA
            if rB>maxresB: maxresB=rB
            cntA+=1; cntB+=1
    print(f'  convention A (twist at arrival height H): max residual {mp.nstr(maxresA,4)} over {cntA} checks')
    print(f'  convention B (twist at departure height H-7): max residual {mp.nstr(maxresB,4)} over {cntB} checks')
    # also verify lane-DP height agreement: H = 19w - 12(pos-1)? hmm — here heights are direct
    print()
    print('terminal heights distribution at n=23 (=4+19*1):')
    n=23
    for h in sorted(hist[n]):
        c,zv=hist[n][h]
        print(f'  H={h}: count {c} |zsum| {mp.nstr(abs(zv),6)}')

if __name__=='__main__':
    run()
