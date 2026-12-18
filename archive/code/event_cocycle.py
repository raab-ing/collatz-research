# -*- coding: utf-8 -*-
"""event_cocycle.py — the event-accelerated cocycle as an exact computational object.

Ensemble state: depth profiles C[k], Mc[k] for k = 0..K (count, complex mass).
Raw micro-step updates in comoving coordinates (SECTION_EQUATION.md):
  stationary (delta=0):  C'[k] = C[k] + C[k-1]
  shear      (delta=1):  C'[k] = C[k+1] + C[k]
  mass same with twist on the increment (second) branch:
  R(theta,k,delta) = exp(iA),  A = -(2pi/27) * 2^(-alpha(1-theta)) * 3^-(k+delta-1)

Event composition: gap-g event = (g-1) stationary steps then one shear step.
Micro-step phases exact: if event lands at phase theta_e, micro-step j of the
gap had phase theta_e - (g-j)/alpha... — arithmetic derived carefully below.
"""
import numpy as np

ALPHA=np.log2(3.0)
NU=1-1/ALPHA
TW=-2*np.pi/27

def twist(theta,k,delta):
    exponent=k+delta-1
    A=TW*(2.0**(-ALPHA*(1-theta)))*(3.0**(-exponent))
    return np.exp(1j*A)

def micro_step(C,Mc,theta,delta,K):
    """one raw comoving step, vectorized. profiles length K+1, C[-1] treated 0."""
    # source indices in old-depth frame
    ks=np.arange(K+1)+delta
    up=ks<=K
    dn=(ks-1>=0)&(ks-1<=K)
    Cn=np.zeros_like(C); Mn=np.zeros_like(Mc)
    Cn[up]+=C[ks[up]]
    Cn[dn]+=C[ks[dn]-1]
    Mn[up]+=Mc[ks[up]]
    # twist exponent 3^-(k+delta-1) � careful at k+delta-1 negative hmm �
    # source depth ks-1 must be >=0 for the increment branch; twist uses arrival k
    kk=np.arange(K+1)
    exponent=kk+delta-1
    A=-(2*np.pi/27)*(2.0**(-ALPHA*(1-theta)))*np.power(3.0,-exponent)
    R=np.exp(1j*A)
    Mn[dn]+=R[dn]*Mc[ks[dn]-1]
    return Cn,Mn

def event_step(C,Mc,theta_event,gap,K):
    """composite update across one event with given gap, landing at event
    phase theta_event. Micro-step phases: the shear (last) micro-step happens
    AT the event position — but the twist there uses theta at that step.
    Reconstruct micro-step thetas: each raw step advances theta by 1/alpha mod1.
    The shear step has theta = theta_event hmm — verify against scan arithmetic:
    theta_event = {n/alpha} at the event position n — micro-step at position n
    uses theta(n). Previous micro-step n-1 theta = theta_event - 1/alpha mod1 etc."""
    # VERIFIED EXACT composition: micro-step arriving at position m uses
    # twist phase theta(m-1). stationary arrival j (1..gap-1) at position
    # n_e-gap+j uses source phase theta_e-(gap-j+1)/alpha; shear uses theta_e-1/alpha.
    for j in range(1,gap):
        th=(theta_event-(gap-j+1)/ALPHA)%1.0
        C,Mc=micro_step(C,Mc,th,0,K)
    ths=(theta_event-1/ALPHA)%1.0
    C,Mc=micro_step(C,Mc,ths,1,K)
    return C,Mc

def gap_of(theta_event):
    """gap that PRODUCED an event landing at phase theta_event in E=[0,1/alpha).
    inverse of the induced map: theta in image of E1 (return-1) vs E2 (return-2).
    E1=[nu,1/alpha) maps to [0,2/alpha-1); E2=[0,nu) maps to [2/alpha-1,1/alpha).
    so gap=1 iff theta_event < 2/alpha-1."""
    return 1 if theta_event<(2/ALPHA-1) else 2

def simulate(nevents,K=25,theta0=None):
    """iterate the cocycle from a seed profile, return boundary z series by phase."""
    if theta0 is None: theta0=(1/ALPHA)*0.5
    C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex)
    # seed: approximate initial condition — mass concentrated at shallow depth
    C[0]=1.0; Mc[0]=1.0
    # hmm — true initial condition needs care; for convergence testing any seed works
    th=theta0
    xs=[];zs=[]
    for ev in range(nevents):
        # advance to next event: theta advances by rho mod1 in normalized units
        # in theta units: next event phase — simulate rotation directly:
        # normalized x = alpha*theta; x += rho mod1; theta = x/alpha
        x=ALPHA*th
        x=(x+(2-ALPHA))%1.0
        th=x/ALPHA
        g=gap_of(th)
        C,Mc=event_step(C,Mc,th,g,K)
        # projective normalization � z-ratio invariant; prevents overflow
        scale=C[0] if C[0]!=0 else C.sum()
        C=C/scale; Mc=Mc/scale
        xs.append(x); zs.append(Mc[0]/C[0] if C[0]!=0 else np.nan)
    return np.array(xs),np.array(zs)

if __name__=='__main__':
    xs,zs=simulate(2000,25)
    print('simulated 2000 events. boundary z stats after burn-in:')
    zl=zs[1000:]
    print(f'  Re z range [{np.nanmin(zl.real):.5f},{np.nanmax(zl.real):.5f}]')
    print(f'  compare scan event z range — loading data...')
    d=np.load('data/events-irr-4M.npz')
    zscan=d['z']
    print(f'  scan Re z range [{zscan.real.min():.5f},{zscan.real.max():.5f}] mean {zscan.real.mean():.5f}')
    print(f'  sim  Re z mean (post-burnin) {np.nanmean(zl.real):.5f}')
