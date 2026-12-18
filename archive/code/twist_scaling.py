# -*- coding: utf-8 -*-
"""twist_scaling.py — exact extraction of interference lattice constants via
epsilon-scaling of all twist angles. dev(eps) = kappa eps^2 + O(eps^4) extraction."""
import numpy as np

ALPHA=np.log2(3.0)
RHO=2-ALPHA
TW=-2*np.pi/27

def micro_step_eps(C,Mc,theta,delta,K,eps):
    ks=np.arange(K+1)+delta
    up=ks<=K
    dn=(ks-1>=0)&(ks-1<=K)
    Cn=np.zeros_like(C); Mn=np.zeros_like(Mc)
    Cn[up]+=C[ks[up]]
    Cn[dn]+=C[ks[dn]-1]
    Mn[up]+=Mc[ks[up]]
    kk=np.arange(K+1)
    exponent=kk+delta-1
    A=eps*(-(2*np.pi/27))*(2.0**(-ALPHA*(1-theta)))*np.power(3.0,-exponent)
    R=np.exp(1j*A)
    Mn[dn]+=R[dn]*Mc[ks[dn]-1]
    return Cn,Mn

def event_step_eps(C,Mc,theta_event,gap,K,eps):
    for j in range(1,gap):
        th=(theta_event-(gap-j+1)/ALPHA)%1.0
        C,Mc=micro_step_eps(C,Mc,th,0,K,eps)
    ths=(theta_event-1/ALPHA)%1.0
    C,Mc=micro_step_eps(C,Mc,ths,1,K,eps)
    return C,Mc

def gap_of(theta_event):
    return 1 if theta_event<(2/ALPHA-1) else 2

def orbit_events(th0,nev):
    seq=[];thx=th0
    for i in range(nev):
        x=ALPHA*thx;x=(x+RHO)%1.0;thx=x/ALPHA
        g=gap_of(thx)
        seq.append((g,thx))
    return seq

def extract_diag_phases_eps(gseq,K,eps):
    n=K+1
    Bc=np.zeros((n,n),dtype=complex);Bm=np.zeros((n,n),dtype=complex)
    for j in range(12):
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex);Cc[j]=1.0
        for g,thstep in gseq: Cc,Mcc=event_step_eps(Cc,Mcc,thstep,g,K,eps)
        Bc[:,j]=Cc
        Cc=np.zeros(n);Mcc=np.zeros(n,dtype=complex);Mcc[j]=1.0+0j
        for g,thstep in gseq: Cc,Mcc=event_step_eps(Cc,Mcc,thstep,g,K,eps)
        Bm[:,j]=Mcc
    return np.array([np.angle(Bm[k,k]/Bc[k,k]) if abs(Bc[k,k])>1e-14 else np.nan for k in range(9)])

def r01_ladder(gseq,K,epsladder):
    """deviations 3-r01 over eps ladder"""
    out=[]
    for eps in epsladder:
        ph=extract_diag_phases_eps(gseq,K,eps)
        out.append((eps,3-ph[0]/ph[1],ph))
    return out
