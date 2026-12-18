# -*- coding: utf-8 -*-
"""series_prop.py — exact eps-series propagation of the mass cocycle to order 3.
mass element = M0 + i eps M1 + eps^2 M2 + i eps^3 M3  (real arrays throughout).
series arithmetic exact: no truncation beyond order 3, coefficients machine-exact."""
import numpy as np
ALPHA=np.log2(3.0)

def micro_series(C0,S,theta,delta,K):
    """S = tuple (M0,M1,M2,M3) real arrays. count C0 real.
    twist series: exp(i eps A) = 1 + i eps A - eps^2 A^2/2 - i eps^3 A^3/6."""
    M0,M1,M2,M3=S
    ks=np.arange(K+1)+delta
    up=ks<=K
    dn=(ks-1>=0)&(ks-1<=K)
    Cn=np.zeros_like(C0)
    o=[np.zeros_like(M0) for _ in range(4)]
    Cn[up]+=C0[ks[up]]
    Cn[dn]+=C0[ks[dn]-1]
    # untwisted branch
    for c in range(4):
        o[c][up]+=S[c][ks[up]]
    # twisted branch: multiply mass series by twist series T=(1,A,-A^2/2,-A^3/6)
    kk=np.arange(K+1)
    exponent=kk+delta-1
    A=-(2*np.pi/27)*(2.0**(-ALPHA*(1-theta)))*np.power(3.0,-exponent)
    src=ks[dn]-1
    # convolution truncated at order 3: result_c = sum_{i+j=c} T_i M_j
    # T0=1,T1=A,T2=-A^2/2,T3=-A^3/6 (with understanding odd orders carry i)
    Ad=A[dn]
    T=[np.ones_like(Ad),Ad,-Ad**2/2,-Ad**3/6]
    m=[S[c][src] for c in range(4)]
    conv=[np.zeros_like(Ad) for _ in range(4)]
    for c in range(4):
        for i in range(c+1):
            conv[c]+=T[i]*m[c-i]
    for c in range(4):
        o[c][dn]+=conv[c]
    return Cn,tuple(o)

def event_series(C0,S,theta_event,gap,K):
    for j in range(1,gap):
        th=(theta_event-(gap-j+1)/ALPHA)%1.0
        C0,S=micro_series(C0,S,th,0,K)
    ths=(theta_event-1/ALPHA)%1.0
    C0,S=micro_series(C0,S,ths,1,K)
    return C0,S

def extract_series_ops(gseq,K):
    """returns per-column series coefficients of mass operator (diagonal focus).
    inputs: unit real mass at depth j (M0=e_j, M1=M2=M3=0)."""
    n=K+1
    P=[np.zeros((n,12)) for _ in range(4)]
    P0c=np.zeros((n,12))
    for j in range(12):
        C0=np.zeros(n)
        S=(np.zeros(n),np.zeros(n),np.zeros(n),np.zeros(n))
        C0[j]=1.0;S[0][j]=1.0
        for g,thstep in gseq:
            C0,S=event_series(C0,S,thstep,g,K)
        for c in range(4): P[c][:,j]=S[c]
    # count skeleton separate
    for j in range(12):
        C0=np.zeros(n)
        S=(np.zeros(n),np.zeros(n),np.zeros(n),np.zeros(n))
        C0[j]=1.0
        for g,thstep in gseq:
            C0,S=event_series(C0,S,thstep,g,K)
        P0c[:,j]=C0
    return P0c,P

def phase_series(P0c,P,k):
    """extract phase series coefficients phi1,phi3 of diagonal element (k,k).
    mass/count ratio z = 1 + i a e - b' e^2 + i c e^3 hmm — derive via log series.
    z = u0 + u1 e + u2 e^2 + u3 e^3 with u0=P0/Pc etc — then phi = Im(log z) series."""
    Pc=P0c[k,k]
    u=[P[c][k,k]/Pc for c in range(4)]
    # log z: z = 1 + w, w = w1 e + w2 e^2 + w3 e^3 (u0 should be ~1 hmm — careful — u0 is exactly 1 only if mass=count at eps0 — YES at eps=0 mass operator = count operator exactly so u0=1 exactly)
    w1,w2,w3=u[1],u[2],u[3]
    # log(1+w) = w - w^2/2 + w^3/3
    l1=w1
    l2=w2-w1**2/2
    l3=w3-w1*w2+w1**3/3
    # phi = Im(log z): odd orders are imaginary: phi1 = l1, phi3 = l3 (real numbers; the i is implicit)
    return l1,l3,u
