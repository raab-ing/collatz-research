import sys
# parse checkpoint output and extrapolate mean at infinity via 1/sqrt(t) linear fit
def analyze(chk):
    # chk: list of (t, mean)
    import math
    pts=[(1/math.sqrt(t),m) for t,m in chk]
    # linear fit on last half of points (largest t)
    pts=pts[:len(pts)//2]  # smallest 1/sqrt(t) = largest t
    n=len(pts)
    sx=sum(p[0] for p in pts);sy=sum(p[1] for p in pts)
    sxx=sum(p[0]**2 for p in pts);sxy=sum(p[0]*p[1] for p in pts)
    den=n*sxx-sx*sx
    if abs(den)<1e-12:return None
    slope=(n*sxy-sx*sy)/den
    intercept=(sy-slope*sx)/n
    return intercept,slope
print('ready')
