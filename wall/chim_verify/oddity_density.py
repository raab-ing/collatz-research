# ODDITY TEST A: do champion orbits actually maintain density > gamma?
# the confined cone REQUIRES W_t > gamma*t at every prefix.
# if champion parity density hovers near 1/2, real survival != cone confinement
gam = 0.6309297535714574
for seed in [27, 703, 270271, 898696369947]:
    x = seed
    W = 0
    violations = 0
    worst_margin = 1e9
    margins = []
    t = 0
    while x != 1 and t < 1200:
        t += 1
        b = x & 1
        W += b
        import math
        margin = W - gam*t
        margins.append((t, W/t, margin))
        if margin < worst_margin:
            worst_margin = margin
        if W < math.floor(gam*t) + 1:
            violations += 1
        x = (3*x+1)//2 if b else x//2
    dens = W/t
    # density in windows
    print(f"seed {seed}: lifetime {t}, overall odd-density {dens:.4f} vs gamma {gam:.4f}")
    print(f"  cone violations (W_t < floor(gt)+1): {violations}, worst margin W-gt: {worst_margin:.2f}")
    # windowed densities
    ws = [margins[i:i+40] for i in range(0, min(len(margins),400), 40)]
    wd = [sum(w[1] for w in win)/len(win) for win in ws if win]
    print(f"  windowed densities (40-step): {[f'{v:.3f}' for v in wd[:8]]}")
