#!/usr/bin/env python3
"""Directed reverse-stratum shell replay with exact small-surplus floors."""
import json
from lau_density_overshoot_spacing_and_tail import suffix_envelope
from fractions import Fraction as F
from lau_density_overshoot_weighted_shell import weighted_bound
from lau_density_quadratic_record import powers, ceilcbrt, overshoot_certificate


SCALE = 4


def phase_rows(pm, rows, l, h):
    out=[]
    for g,row in rows:
        a=1<<g
        if l*a>=F(3*pm,2) or h*a<pm:
            continue
        v=F(3*pm,2*a)
        scale=min(F(1),v/l/min(F(3,2),F(3,2)*v))
        out.append((row,scale.numerator,scale.denominator))
    return out


def row_value(rows,k):
    return max(((row[k]*a+b-1)//b for row,a,b in rows),default=0)


def phase_data(recipe_mix=None,survival=None):
    limit,bins_per_cap=survival if survival is not None else (0,1)
    assert 0<=limit<=640 and 1<=bins_per_cap<=96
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
    bins=96
    WQ=1<<36
    # Closed covers; sharing the endpoints of bins can only increase the bound.
    lo=[F(2*bins+i,3*bins) for i in range(bins)]
    hi=[F(2*bins+i+1,3*bins) for i in range(bins)]
    phased=[ceilcbrt(min(record_charge(pmax),upper_w[0]))<<(36-20)]*bins
    unphased=phased[0]>>(36-20)
    table=[]
    constants=phased[0]
    changed=0
    for m in range(J):
        pm=P3[m]
        G=lo2[m]
        local=[0]*(Kmax+1)
        rows=[]
        while 4*(1<<G)<9*pm:
            row=suffix_envelope(m,G,P3,caps,lo2,Q,Kmax)
            local=list(map(max,zip(local,row)))
            rows.append((G,row))
            G+=1
        local_bins={}
        by_caps={}
        original={g:row for g,row in rows}
        def window(i):
            hs=hi[i]
            if m>=limit:
                return phase_rows(pm,rows,lo[i],hs)
            idx=i//bins_per_cap
            ch=hi[min((idx+1)*bins_per_cap,bins)-1]
            named=[]
            for g in original:
                a=1<<g
                if lo[i]*a>=F(3*pm,2) or hs*a<pm:
                    continue
                if (g,idx) not in local_bins:
                    b=ch.numerator*a
                    d=ch.denominator
                    base=tuple(min(caps[j],g-lo2[m-j]) for j in range(1,m+1))
                    cap=tuple(min(v,(b//(d*P3[m-j])).bit_length()-1)
                              for j,v in enumerate(base,1))
                    key=g,cap
                    if cap==base:
                        by_caps[key]=original[g]
                    elif key not in by_caps:
                        by_caps[key]=suffix_envelope(m,g,P3,caps,lo2,Q,Kmax,(0,)+cap)
                    local_bins[g,idx]=by_caps[key]
                named.append((g,local_bins[g,idx]))
            return phase_rows(pm,named,lo[i],hs)
        p=min((pmax,0),*((local[k]+prob[k],k) for k in range(SCALE,Kmax+1)))
        # Every recipe has form H + num/den times local(K).
        choices=[(upper_w[0],0,1,0)]
        for k in range(SCALE,Kmax+1):
            choices.append(((local[k]*W[k]+denom-1)//denom+upper_w[k],k,W[k],upper_w[k]))
        for j0 in range(Kmax+1):
            if p[1]:
                choices.append(((p[0]*W[j0]+denom-1)//denom+area[j0],p[1],W[j0],
                                (prob[p[1]]*W[j0]+denom-1)//denom+area[j0]))
            else:
                choices.append(((pmax*W[j0]+denom-1)//denom+area[j0],0,1,0))
        upper,k,num,H=min(choices)
        if recipe_mix is not None:
            # Upward rounded bin charge, evaluated on every cutoff at the
            # support of the reference law. Its role is only recipe selection.
            support=[(w,window(i))
                     for i,w in recipe_mix]
            volume=[0]*(Kmax+1)
            for s in range(SCALE,Kmax+1):
                volume[s]=sum(w*row_value(rr,s) for w,rr in support)
            Qmix=sum(w for _,w in recipe_mix)
            def pick(numer):
                return -(-numer//Qmix)
            old_recipe=(k,num,H)
            best=(min(record_charge(pmax),upper_w[0]),0,1,0)
            for s in range(SCALE,Kmax+1):
                score=pick(((volume[s]*W[s]+denom-1)//denom)+Qmix*upper_w[s])
                best=min(best,(score,s,W[s],upper_w[s]))
            _,cut=min((volume[s]+Qmix*prob[s],s) for s in range(SCALE,Kmax+1))
            for j0 in range(Kmax+1):
                H0=(prob[cut]*W[j0]+denom-1)//denom+area[j0]
                score=pick((volume[cut]*W[j0]+denom-1)//denom+Qmix*H0)
                best=min(best,(score,cut,W[j0],H0))
            upper,k,num,H=best
            changed+=(k,num,H)!=old_recipe

        T=ceilcbrt(upper)
        if recipe_mix is not None and k:
            T=max(1,T)
        unphased+=T
        if k==0:
            constants+=T<<(36-20)
            for j in range(bins):
                phased[j]+=T<<(36-20)
            continue
        if not T:
            assert upper==0
            continue
        line=[]
        common=3*T*T
        C=2*T**3
        for i,(l,h) in enumerate(zip(lo,hi)):
            best=row_value(window(i),k)
            Y=H+(num*best+denom-1)//denom
            line.append(Y)
            term=(((C+Y)<<(36-20))+common-1)//common
            phased[i]+=term
        table.append(line)
    if recipe_mix is not None:
        return table, constants, phased, unphased, lo, hi, changed
    return table, constants, phased, unphased, lo, hi


def certificate():
    _, _, phased, unphased, lo, hi=phase_data()
    WQ=1<<36
    bins=len(phased)
    val=F(max(phased),WQ)

    assert F(unphased,2**20)==F(123553687,1048576)
    assert phased.index(max(phased))==26
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S=F(53421,500)
    z=F(300963,500000)
    assert val+tail<S and 3*S**3<2**24*z**3
    L=F(19237,5000)
    w=F(2377,2500)
    c=F(125992105,10**8)
    K=F(1960459,500000)
    assert (1+1/L)**3<2 and L*z*2**8>50 and c**3>2
    a=F(53,100)*8*c*(L/4)*z
    assert a*w+F(16851,20000)*w**(-3)<K
    assert F(951,1000)*a*w+F(481,500)*w**(-3)<K and K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert F(271,10)*F(319179,10**18)**2*base>F(7837,10)
    assert F(191,10)*F(482424,10**19)**2*base>F(12618,1000)
    assert 2*33+5+87==158
    return dict(bins=bins, worst_bin=26, worst_phase_interval=[str(lo[26]),str(hi[26])],
                prior_finite_upper=str(F(unphased,2**20)), shared_finite_upper=str(val),
                weighted_sum_upper=str(S), weak_K_upper="(1960459/500000)*2^33",
                coefficient_at_first_hit_271_over_10="7837/10",
                coefficient_at_first_hit_191_over_10="6309/500", log2_addend=158)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
