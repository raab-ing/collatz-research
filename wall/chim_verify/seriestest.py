# verify the one-series dichotomy on real champion orbits:
# compute X_s along the orbit, the series S_t = sum 3^{-X_s} over odd positions,
# and noise at floor times — check sandwich + convergence behavior
def orbit_series(m, T=2000):
    gam = 0.6309297535714574
    x = m
    W = 0  # odd count
    S = 0.0  # series
    noise = 0.0
    rows = []
    floorS = []
    for t in range(1, T+1):
        b = x & 1
        W += b
        noise = (3*noise+1)/2 if b else noise/2
        import math
        fl = int(math.floor(gam*t + 1e-12))
        X = W - fl
        if X < 1:
            break  # word leaves the cone — orbit no longer meandering
        if b:
            S += 3.0**(-X)
        if X == 1:
            # floor time: compare noise with sandwich
            floorS.append((t, noise, S, noise/ max(S,1e-300)))
        x = (3*x+1)//2 if b else x//2
        if x == 1:
            break
    return floorS, S, t

import math
for seed in [27, 703, 270271]:
    floorS, Sfinal, tmax = orbit_series(seed)
    print(f"seed {seed}: cone-exit/death at t={tmax}, series S(final)={Sfinal:.4f}")
    if floorS:
        # check sandwich: noise/(S) should be in (0.5, 4.5)
        ratios = [r[3] for r in floorS]
        print(f"  floor events: {len(floorS)}, noise/S ratio range [{min(ratios):.3f},{max(ratios):.3f}] (sandwich says in (0.5,4.5))")
        print(f"  noise at floor times: max={max(r[1] for r in floorS):.3f}, series-at-floor max={max(r[2] for r in floorS):.4f}")
        # is the series growing at the end? compare S at last floor vs total span
        ts = [r[0] for r in floorS]
        print(f"  last floor t={ts[-1]}, series increments between floors: ", end="")
        incs = [floorS[i+1][2]-floorS[i][2] for i in range(len(floorS)-1)]
        print([f"{v:.3f}" for v in incs[-8:]])
