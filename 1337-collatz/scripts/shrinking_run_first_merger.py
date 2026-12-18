#!/usr/bin/env python3
"""Replay the last pre-descent target of two protected shrinking-run lifts."""
import json
from fractions import Fraction

K = 12
FLOOR = 2**71


def binary_lift(blocks, final_must_be_odd=True):
    u_mod = 2**(2*blocks+1+final_must_be_odd)
    return 2**K*u_mod, 2**K*(3*pow(3**K,-1,u_mod) % u_mod)-1


def lift(binary, r, digits, ternary_residue):
    ternary = 3**digits
    width = binary*ternary
    n = r + binary*((ternary_residue-r)*pow(binary,-1,ternary) % ternary)
    return n+width*((FLOOR-n+width-1)//width)


def orbit_prefix(n, clock):
    q = offset = 0
    for j in range(clock):
        if n&1:
            q += 1
            offset = 3*offset+2**j
            n = 3*n+1
        n //= 2
    return n,q,offset


def normalized_gap(q_target, budget):
    best = Fraction(1)
    radius = max(q_target,budget)
    for d in range(-radius,radius+1):
        if d >= 0:
            t=3**d
            ratio=Fraction(t, 2**t.bit_length())
        else:
            t=3**(-d)
            ratio=Fraction(2**(t.bit_length()-1), t)
        best=min(best,1-ratio)
    return best


def search(n, target, clock, p, budget):
    horizon = clock + (3**budget).bit_length()-1
    qmax = p+budget
    height_cut = [(n+1)*3**r for r in range(qmax+1)]
    stack = [(target,0,0)]
    popped = pruned = 0
    visitor = None
    while stack:
        x,b,q = stack.pop()
        popped += 1
        if x<n:
            visitor = [x,b,q]
            break
        if x%3==0 or q==qmax or b==horizon:
            continue
        # Any smaller visitor reached after a final stretch of inverse
        # doublings was already smaller before that stretch.
        e0 = 0 if x%3==2 else 1
        for e in range(e0,horizon-b,2):
            m = (2**(e+1)*x-1)//3
            new_clock = b+e+1
            if m<n:
                visitor = [m,new_clock,q+1]
                break
            remaining = min(qmax-q-1,horizon-new_clock)
            if ((m+1)<<remaining) >= height_cut[remaining]:
                pruned += 1
                break
            stack.append((m,new_clock,q+1))
        if visitor is not None:
            break
    return {'incoming_clock_cap':horizon,'odd_jump_nodes':popped,
            'pruned_even_run_tails':pruned,'first_visitor_found':visitor}


def main():
    ref = lift(*binary_lift(14),7,1)
    # To fix x_14 == 3 (mod 16), solve
    # 3**14 * (3**12*u-3) == 2**30 (mod 2**33).
    modulus_u = 2**33
    u = (3+2**30*pow(3**14,-1,modulus_u))*pow(3**K,-1,modulus_u)
    sibling = (2**K*modulus_u,2**K*(u%modulus_u)-1)
    result = {'reference_for_deep_ternary_lift':ref,'minimum_start':FLOOR,'cases':[]}
    for (binary,residue), clock in ((binary_lift(15,False),42),(sibling,44)):
        for budget in (7,29):
            rz = ref % 3**budget
            n = lift(binary,residue,budget,rz)
            target,p,_ = orbit_prefix(n,clock)
            y,p_after,B_after = orbit_prefix(n,clock+1)
            gap = normalized_gap(p,budget)
            result['cases'].append({'binary_modulus':binary,'binary_residue':residue,
                                    'ternary_modulus':3**budget,'ternary_residue':rz,
                                    'budget':budget,'representative':n,
                                    'target_clock':clock,'target':target,'target_odds':p,
                                    'normalized_gap':str(gap),
                                    'gap_times_floor_exceeds_offset_bound':
                                        FLOOR*gap > Fraction(3,2)**(p+budget)-1,
                                    'endpoint_at_next_clock':y,'odds_at_next_clock':p_after,
                                    'offset_numerator_at_next_clock':B_after,
                                    **search(n,target,clock,p,budget)})
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
