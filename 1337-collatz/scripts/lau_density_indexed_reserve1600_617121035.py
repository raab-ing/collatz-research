#!/usr/bin/env python3
"""Transfer the 320-bit indexed census and reserve-1600 seed to nominal 035."""
from fractions import Fraction as F
from math import factorial, floor, isqrt
import hashlib
import inspect
import json
from pathlib import Path
import lau_density_direct_indexed_617121036 as width

U=2**80
S=2**1920
Q=2**320
K,J,L,D=159292288111,496059197,617121035,225708122570
MASS=F(2510539999,10**25)

def directed_prices(counts,first,delta,ln_hi,v_old):
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    hi=lo+F(8,3*361*2**361)
    u=width.indexed.ceil(hi*Q)
    x=delta*lo
    r0=F(3**67,4900000000*2**74)
    v=F(width.indexed.ceil(Q/(r0*sum(x**j/factorial(j) for j in range(25)))),Q)
    assert v<=v_old
    def price_exp(y):
        t=width.indexed.ceil(F(y*u,U))
        assert 0<=t<=7*Q
        term=total=Q
        for j in range(1,194):
            term=-(-term*t//(j*Q))
            total+=term if j<=192 else 2*term
        return F(total,Q)
    def new(y):
        return 1+v*price_exp(y)
    z = [(n, new(y)) for y, n in counts]
    z = [(n, C, floor(2**192/C)) for n, C in z]
    B = sum(n*w for n,C,w in z)
    T = sum(n*C*w*w for n,C,w in z)
    cap = (1-v-F(1,2**1600))*2**649*S*S/T
    H = isqrt(floor(cap))
    H -= int(H*H==cap)
    assert H*H<cap<=(H+1)**2
    assert H*max(w for _,_,w in z)<2**320*S
    assert H*min(w for _,_,w in z)*2**600>=2**324*S
    X = F(H*B,2**324*S)
    m = K-5
    gain = 2*(X-F(m*141418981647,2**64))
    saving = floor(gain)-1
    assert saving>0 and (gain-saving)*2**600>4*m+1600
    x=K-2-X
    x_pool=K-2-F(m*141418981647,2**64)
    assert F(K-2,2)<x<=x_pool
    old0=read("lau-density-uniform-dominates-lifts-617121036.json")
    old1=read("lau-density-reserve1600-scalar.json")
    Xold=F((old0["H800"]+old1["increment"])*old0["weighted_sum"],2**1284)
    xold=159292666047-2-Xold
    eps=F(1,2**500)
    low=floor(10**20*(x-eps)/(3*(xold+eps)))
    high=floor(10**20*(x+eps)/(3*(xold-eps)))+1
    assert 3*high<10**20
    return dict(width=L-64,k=K,projection=J,prices=len(z),weighted_sum=B,
                H1600=H,seed=seed(),saving_over_pooled_M_gt=saving,
                log_ratio_against_538_low_1e20=low,log_ratio_against_538_high_1e20=high)

def read(name):
    return json.loads((Path(__file__).resolve().parents[1]/"results"/name).read_bytes())

def seed():
    Qn=(K-2)*(L-64)-K-206
    f=155805952714848550023
    R=K-50+f
    assert R==155805952874140838084 and R>1600-48+128
    l2,u2=width.indexed.log(F(2))
    l32,u32=width.indexed.log(F(3,2))
    lo=Qn*l32-(f-Qn)*u2
    hi=Qn*u32-(f-Qn)*l2
    assert 0<lo<hi<l2
    assert floor(K*(1+l32/u2))==floor(K*(1+u32/l2))==252472303310
    grid=2**256
    a=floor(grid*lo)
    e=t=grid
    for j in range(1,65):
        t=t*a//(grid*j)
        e+=t
    mantissa=e//2**176
    r0=F(3**67,4900000000*2**74)
    xi=F(3,2)*F(mantissa,2**80)*r0**2
    prop=85*sum(F(1,32**i) for i in range(32))*2**87*F(9,28)*MASS**2/F(3665609,10**6)**2
    beta=prop*(xi-F(1,2**128))*2**21
    b=floor(beta*10**12)
    assert 1<b//10**12<128 and F(b,10**12)<beta
    assert F(21998946,10**9)<F(b,10**12)*2**27
    return dict(Q=Qn,f=f,R=R,mantissa_numerator_2pow80=mantissa,
                beta_numerator_1e12_times_2pow_minus1573=b)

def replay(payload):
    p,s = payload["propagation"], payload["seed"]
    assert (int(p["d0"]),int(p["D0"]),int(s["k"]),s["projection"],s["short_window"],s["credit"])==(D,200929497000,K,J,L-64,417763800)
    assert p["Jc"]==1431 and p["B_bits"]<=139
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>MASS
    assert F(p["fix_4_5_C_acc_ub"])<=F("169.8074")
    assert F(p["fix_4_5_C_ord_ub"])<=F("438.9456")
    assert F(p["prop_7_1_linear_excess_ub"])<F(1,10**12)
    assert F(int(s["low_shell_surplus_units"]),U)>36
    code=inspect.getsource(width.indexed.replay)
    marker="    prices=["
    assert code.count(marker)==1
    old_delta="31198983008580727003,2**79"
    assert code.count(old_delta)==1
    code=code.replace(old_delta,"5759883295548084033,2**79")
    code=code[:code.index(marker)]+"    return directed_prices(counts,first,delta,ln_hi,v)\n"
    ns=dict(vars(width.indexed),K=K,J=J,L=L,D=D,directed_prices=directed_prices)
    exec(code,ns)
    return ns["replay"](s)

if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121035-neighbor.json"
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="6adb5bab4f0a572cd642ef7ea5e36a5daeef483b2fb06284bf832f507a873788"
    print(json.dumps(replay(json.loads(raw)),indent=2))
