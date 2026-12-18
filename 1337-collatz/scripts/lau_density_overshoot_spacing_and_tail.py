#!/usr/bin/env python3
"""Directed reverse-stratum shell replay with exact small-surplus floors."""
import json
from math import lcm
from fractions import Fraction as F
from lau_density_overshoot_weighted_shell import weighted_bound
from lau_density_quadratic_record import powers, ceilcbrt, overshoot_certificate


SCALE = 4


def suffix_envelope(m,G,P3,caps,lo2,Q,Kmax,live_cap=None):
    stop=min(6,max(0,m-1))
    cap=[0]+[min(caps[i],G-lo2[m-i]) for i in range(1,m+1)]
    if live_cap is not None:
        cap=[min(a,b) for a,b in zip(cap,live_cap)]
    last=min(cap[m],G-1) if m else 0
    if last<m:
        return [0]*(Kmax+1)
    plain=[int(d>=m) for d in range(last+1)]
    weighted=[(1<<(G-d)) if d>=m else 0 for d in range(last+1)]
    lanes=min(4,G-m)
    bits=G+1
    mask=(1<<bits)-1
    packed=[1<<(bits*(G-d-1)) if 1<=G-d<=lanes else 0
            for d in range(last+1)]
    def previous(row,limit):
        # Sum at every current h over h'>h, within the next-row cap.
        out=[0]*(limit+1)
        acc=0
        for h in range(len(row)-2,-1,-1):
            acc+=row[h+1]
            if h<=limit:
                out[h]=acc
        return out
    for i in range(m-1,stop-1,-1):
        if cap[i]<0:
            return [0]*(Kmax+1)
        plain=previous(plain,cap[i])
        weighted=previous(weighted,cap[i])
        packed=previous(packed,cap[i])

    pm=P3[m]
    ratio=F(3*pm,2**(G+1))
    f=F(3*pm,4**(G+1))*min(F(3,2),F(3,2)*ratio)
    # Store separately rounded slopes and signed intercepts on a finer grid.
    Qfine=Q<<20
    const=[0]*(Kmax+1)
    slope=[0]*(Kmax+1)
    floor_counts=[0]*(Kmax+1)
    def up(x):
        return -((-x.numerator)//x.denominator)
    def strata(i,h,seen):
        if i<stop:
            term=seen+F(2**h,3**i)
            for hh in range(h+1,cap[i+1]+1):
                strata(i+1,hh,term)
            return
        if h>=len(plain) or not plain[h]:
            return
        if m:
            kappa=F(1,3)+F(2,9)*(seen+F(2**h,3**i)*3*(1-F(2,3)**(m-i)))
        else:
            kappa=F(1,3)
        K0=up(SCALE*kappa)
        if K0<=Kmax:
            pc,wc=plain[h],weighted[h]
            word=packed[h]
            for dlt in range(1,lanes+1):
                count=word&mask
                word >>= bits
                if not count:
                    continue
                pc-=count
                wc-=count<<dlt
                scale=ratio*(1<<dlt)
                first=F(2,3)+scale*(F(K0,SCALE)-kappa)
                step=scale/SCALE
                den=lcm(first.denominator,step.denominator)
                q,rem=divmod(first.numerator*(den//first.denominator),den)
                dq,dr=divmod(step.numerator*(den//step.denominator),den)
                for k in range(K0,Kmax+1):
                    floor_counts[k]+=count*q
                    q+=dq
                    rem+=dr
                    if rem>=den:
                        q+=1
                        rem-=den
            b=f*ratio*wc
            a=f*F(2,3)*pc-b*kappa
            const[K0]+=up(a*Qfine)
            slope[K0]+=up(b*Qfine/SCALE)
    strata(0,0,F(0))
    acc=inc=0
    out=[]
    for k in range(Kmax+1):
        acc+=const[k]
        inc+=slope[k]
        out.append((acc+inc*k+up(f*Qfine*floor_counts[k])+(1<<20)-1)>>20)
    return out


def certificate():
    beta, cut_count, maximum=overshoot_certificate()
    Q,J,Kmax=2**60,640,128*SCALE
    pmax=(71*Q+49)//50
    prob=[pmax]*(Kmax+1)
    direct=[100*Q]*(Kmax+1)
    area=[100*Q]*(Kmax+1)
    for t0 in range(5,136):
        t=F(t0,100)
        exp_low=sum((t/SCALE)**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        z=weighted_bound(t,beta)
        if z is None:
            continue
        for k,v in enumerate(e):
            p=z*v
            a=p*((F(2*k,SCALE)+F(1,3))/t+2/t**2)
            prob[k]=min(prob[k],-(-p.numerator//p.denominator))
            if k>=SCALE:
                v0=F(k,SCALE)
                w=v0*v0+v0/3+F(1,9)
                if t*w>=2*v0+F(1,3):
                    dw=w*p
                    direct[k]=min(direct[k],-(-dw.numerator//dw.denominator))
            area[k]=min(area[k],-(-a.numerator//a.denominator))
    upper_w=[100*Q]*(Kmax+1)
    for a0 in range(4,135):
        a=F(a0,100)
        exp_low=sum((a/SCALE)**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        for t0 in range(max(a0+1,15),136):
            t=F(t0,100)
            dz=t-a
            moment=weighted_bound(t,beta)
            if moment is None:
                continue
            z=(F(1,9)+1/(8*dz)+(F(3,4)/dz)**2)*moment
            num,den=z.numerator,z.denominator
            for k,v in enumerate(e):
                upper_w[k]=min(upper_w[k],(num*v+den-1)//den)
    upper_w=list(map(min,zip(upper_w,direct)))
    assert max(area) < 100*Q and max(upper_w) < 100*Q
    denom=9*SCALE**2
    W=[9*k*k+3*SCALE*k+SCALE**2 for k in range(Kmax+1)]
    def record_charge(p):
        return min((p*W[k]+denom-1)//denom+area[k]
                   for k in range(Kmax+1))
    P3=[3**i for i in range(J+1)]
    caps=[(3*p-1).bit_length()-2 for p in P3]
    lo2=[p.bit_length() for p in P3]
    total=ceilcbrt(min(record_charge(pmax),upper_w[0]))
    for m in range(J):
        pm=P3[m]
        G=lo2[m]
        local=[0]*(Kmax+1)
        while 4*(1<<G)<9*pm:
            local=list(map(max,zip(local,suffix_envelope(m,G,P3,caps,lo2,Q,Kmax))))
            G+=1
        p=pmax
        split=upper_w[0]
        for k in range(SCALE,Kmax+1):
            loc=local[k]
            p=min(p,loc+prob[k])
            split=min(split,(loc*W[k]+denom-1)//denom+upper_w[k])
        total+=ceilcbrt(min(split,record_charge(p)))
    finite=F(total,2**20)
    g=F(60,61)
    old_tail=g**641*(F(651)/(1-g)+g/(1-g)**2)





    S=F(119229,1000)
    z=F(671711,10**6)
    tail=F(1144715,10**6)*F(9,8)*old_tail
    assert finite+tail<S and 3*S**3<2**24*z**3
    assert F(1144715,10**6)**3>F(3,2) and F(9,8)**3>F(4,3)
    L=F(19237,5000)
    assert (1+1/L)**3<2 and L*z*2**8>50
    eta=F(16851,20000)
    w=F(92508,100000)
    c=F(125992105,10**8)
    K=F(212857,50000)
    assert c**3>2
    A=F(53,100)*8*c*(L/4)*z
    assert A*w+eta*w**(-3)<K
    assert F(951,1000)*A*w+F(481,500)*w**(-3)<K
    assert K*w**3>1
    pref=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert F(417,10)*F(654223,10**21)**2*pref>F(4297,1000000)
    assert F(67,2)*F(334287,10**17)**2*pref>90143
    assert F(339,10)*F(316734,10**20)**2*pref>F(8189,100000)
    assert 2*33+5+87==158
    return dict(reverse_retained_exponents=6, exact_floor_surpluses=[1,2,3,4],
                finite_upper=str(finite), weighted_sum_upper=str(S),
                weak_K_upper="(212857/50000)*2^33",
                annular_coefficient_at_first_hit_417_over_10="4297/1000000",
                annular_coefficient_at_first_hit_67_over_2=90143,
                annular_coefficient_at_first_hit_339_over_10="8189/100000",
                log2_addend=158)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
