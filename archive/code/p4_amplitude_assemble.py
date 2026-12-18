# Assemble amplitude from extracted GF Puiseux coefficients h_m^{(j)}.
# B(z)=G_1(z)+z Y01 sum_j V_j G_j(z),  z=1-s^2
# [s^3]B = h3[1] + Y01 * sum_j V_j (h3[j]-h1[j])
# A0 = 3 [s^3]B / (4 sqrt(pi))   (verified transfer for b_p~A0 p^{-5/2})
# Also checks [s^1]B ~ 0 (p^{-3/2} cancellation).
import mpmath as mp
import sys

mp.mp.dps = 80
# load h_m
Hs = {}
DEG = 0
with open('p4_hPuiseux.txt') as f:
    for line in f:
        j, m, val = line.split()
        j = int(j); m = int(m)
        Hs[(j, m)] = mp.mpf(val)
        DEG = max(DEG, m)
JMAX = max(j for (j, m) in Hs)
print('loaded h_m, JMAX', JMAX, 'DEG', DEG)

def h(j, m):
    return Hs.get((j, m), mp.mpf(0))

rho = mp.mpf('-0.1058925430250177153307918784')
Y01 = 1 + mp.mpf('0.75') * rho
v = [mp.mpf(x) / 729 for x in (-224, -320, -240, -96, -16)]

# [s^m]B for m=0..5
for m in range(0, 6):
    # G_1 term: h(m)[1]
    val = h(1, m)
    # z*Y01*sum V_j G_j : coeff of s^m = Y01 sum_j V_j (h(m)[j] - h(m-2)[j])
    corr = mp.mpf(0)
    for j in range(5):
        corr += v[j] * (h(j, m) - (h(j, m - 2) if m >= 2 else mp.mpf(0)))
    val += Y01 * corr
    print(f'[s^{m}]B = {mp.nstr(val, 30)}')

K3 = h(1, 3) + Y01 * sum(v[j] * (h(j, 3) - h(j, 1)) for j in range(5))
A0 = 3 * K3 / (4 * mp.sqrt(mp.pi))
print('[s^3]B =', mp.nstr(K3, 30))
print('A0 =', mp.nstr(A0, 40))
print('true A0 = -2.7678780899761170376485')
print('diff =', mp.nstr(A0 - mp.mpf('-2.7678780899761170376485'), 5))
