"""Exact harmonic/renewal functions for assembly validation.
V(x) = -E[S_tau_x] for walk started at x killed at <=0 (Tarasov normalization).
For forward walk (skip-free down): V(x) = x exactly.
For reflected walk {-2 wp 1/3, +1 wp 2/3}: undershoot in {0,1}, compute exactly
via Markov chain / DP rather than truncation."""
import numpy as np
from fractions import Fraction as Fr

# reflected walk increments: -2 wp 1/3, +1 wp 2/3. positions y + S*.
# undershoot u = -(y + S*_tau) >= 0 when first <= 0. Since down-jump is -2,
# undershoot u in {0,1}. E[u] solves exact linear system in residues.
# States: starting height y >= 1. The undershoot depends only on the height mod structure.
# Solve exactly: let f(h) = E[undershoot | current height h >= 1] — satisfies harmonic-ish
# recurrence f(h) = (2/3) f(h+1) + (1/3) f(h-2) for h >= 3 hmm — boundary h in {1,2}:
# at h=1: +1 -> h=2 (wp 2/3); -2 -> h=-1 undershoot 1 (wp 1/3) hmm wait position h-2:
# h=1 -> -1: undershoot = -(position) hmm undershoot defined as -final_position since <=0:
# final position -1 -> undershoot 1. h=2 -> 0: undershoot 0.
# f(h) = (2/3) f(h+1) + (1/3) f(h-2) for h>=3; f(1) = (2/3)f(2)+(1/3)*1; f(2)=(2/3)f(3)+(1/3)*0
# seek solution f(h) -> periodic constant at infinity? bounded harmonic-ish.
# Try f(h) = A + B r^h for root r of (2/3)r^3 - r^2 + 1/3 = 0 hmm:
# characteristic: f(h+2) relation — solve numerically instead: iterate DP.
import numpy as np
# solve linear system numerically on truncated domain h=1..H with boundary f(H+1)=f(H+2)=guess
H=200
A=np.zeros((H,H)); rhs=np.zeros(H)
for h in range(1,H+1):
    i=h-1
    A[i,i]=1.0
    if h==1:
        A[i,1]-=2/3  # f(2)
        rhs[i]=1/3*1
    elif h==2:
        A[i,2]-=2/3
        rhs[i]=1/3*0
    else:
        if h+1<=H: A[i,h]-=2/3  # f(h+1) index h
        else: rhs[i]+=2/3*0.5   # boundary guess large h converges 0.5?
        idx=h-3
        A[i,idx]-=1/3  # f(h-2)
f=np.linalg.solve(A,rhs)
print('E[undershoot] for reflected walk at heights 1..10:', np.round(f[:10],5))
print('tail values:', np.round(f[-5:],6))
print()
print('V*(y) = y + E[undershoot]:')
for y in range(1,9):
    print(f'  V*({y}) = {y + f[y-1]:.5f}')
print()
print('ratios V*(y)/V*(1):', np.round([(y+f[y-1])/(1+f[0]) for y in range(1,9)],5))
print('compare measured factorization V+ profile (normalized): 1, 1.5, 2.25, 2.875, 3.5625, 4.2186, 4.8904')
