# EXACT period-3 orbit — solve coefficient system in Q(rho) numerically first
import mpmath as mp
mp.mp.dps=50
# rho: negative root of 12r^3+76r^2+216r+27=0
rho=mp.findroot(lambda x:12*x**3+76*x**2+216*x+27, -0.13)
r=mp.mpf(2)/3
S2=2+r+1/r            # T2 symbol at r*
Sr2=2+rho+1/rho       # T2 symbol at rho
S1=1+r                # T1 symbol at r*
Sr1=1+rho             # T1 symbol at rho
print(f'rho={mp.nstr(rho,20)}')
print(f'S2={mp.nstr(S2,20)} Sr2={mp.nstr(Sr2,20)} S1={mp.nstr(S1,20)} Sr1={mp.nstr(Sr1,20)}')
# transport coefficient maps — profile (A + B k) r^k + C rho^k
# T2: A' = (A*S2 + B*(r - 1/r))/D ; B' = B*S2/D ; C' = C*Sr2/D
# T1: A' = (A*S1 + B*r)/D        ; B' = B*S1/D     ; C' = C*Sr1/D
def step2(c,D):
    A,B,C=c
    return ((A*S2+B*(r-1/r))/D, B*S2/D, C*Sr2/D)
def step1(c,D):
    A,B,C=c
    return ((A*S1+B*r)/D, B*S1/D, C*Sr1/D)
# unknowns: A0,B0,C0 and D1,D2,D3 — but D's determined by depth-0 rows:
# D1 = (T2 y0)[0] = 2 y0[0] + y0[1] = 2(A0+C0) + (A0+B0)r + C0 rho  — since y[0]=A+C, y[1]=(A+B)r + C rho
# careful: y0[0]=A0+C0=1 pinned, y0[1]=(A0+B0)r + C0*rho
def Dval(c,Tkind):
    A,B,C=c
    y0_=A+C          # =1 pinned
    y1_=(A+B)*r+C*rho
    if Tkind==2: return 2*y0_+y1_
    else: return y0_+y1_   # T1 row0: y[0]+y[1]
# closure: step through with computed D's, require return to same coefficients
def residuals(x):
    A0,B0,C0,D1v,D2v,D3v=x
    c=(A0,B0,C0)
    c1=step2(c,D1v); c2=step2(c1,D2v); c3=step1(c2,D3v)
    # pinning at each phase: A_i + C_i = 1
    pin1=c1[0]+c1[2]-1
    pin2=c2[0]+c2[2]-1
    # closure: c3 = c
    cl=[c3[0]-A0, c3[1]-B0, c3[2]-C0]
    # pinning phase0: A0+C0-1
    pin0=A0+C0-1
    # D consistency: D1v should equal Dval(c,2) etc
    d1c=Dval(c,2)-D1v; d2c=Dval(c1,2)-D2v; d3c=Dval(c2,1)-D3v
    return [pin0,pin1,pin2]+cl+[d1c,d2c,d3c]
# initial guess from measurement
x0=[mp.mpf('0.98528'),mp.mpf('0.90857'),mp.mpf('0.01472'),
    mp.mpf('3.26059'),mp.mpf('3.46201'),mp.mpf('2.56327')]
try:
    sol=mp.findroot(residuals,x0,tol=mp.mpf('1e-40'),maxsteps=200)
    print('SOLVED:')
    names=['A0','B0','C0','D1','D2','D3']
    for nm,v in zip(names,sol):
        print(f'  {nm} = {mp.nstr(v,30)}')
    print()
    print('verify residuals:',[mp.nstr(abs(q),5) for q in residuals(sol)])
    print()
    print('exact candidates:')
    for nm,v in zip(names,sol):
        print(f'  {nm}: rational? {mp.identify(v)}')
except Exception as e:
    print('findroot failed:',e)
    # try least-squares-ish: iterate Newton manually or use different solver
    import mpmath as mp
    f=residuals(x0)
    print('residuals at guess:',[mp.nstr(q,5) for q in f])
