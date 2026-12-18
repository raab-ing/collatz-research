#!/usr/bin/env python3
"""Replay two one-step visitors on neighboring shrinking-run branches."""
import json
from fractions import Fraction
from shrinking_run_first_merger import FLOOR, lift, normalized_gap, orbit_prefix, search


def main():
    budget = 7
    cases = []
    for binary_bits,residue,clock,descent in (
        (69,1114646423685771263,67,69),
        (53,40700283662335,46,53),
    ):
        binary = 2**binary_bits
        n = lift(binary,residue,budget,1)
        y,p,_ = orbit_prefix(n,clock)
        gap = normalized_gap(p,budget)
        visit_clock=clock+1
        t,c,B = orbit_prefix(n,visit_clock)
        visitor=(2*t-1)//3
        end,c_end,B_end = orbit_prefix(n,descent)
        cases.append({'binary_modulus':binary,'binary_residue':residue,
                      'ternary_modulus':3**budget,'ternary_residue':1,'representative':n,
                      'odd_excess_budget':budget,'x14_mod_16':orbit_prefix(n,41)[0]%16,
                      'compared_target_clock':clock,'compared_target':y,'compared_target_odds':p,
                      'normalized_gap':str(gap),'gap_times_floor_exceeds_offset_bound':
                          FLOOR*gap > Fraction(3,2)**(p+budget)-1,
                      'reverse_search':search(n,y,clock,p,budget),
                      'visitor_target_clock':visit_clock,'visitor_target':t,'visitor':visitor,
                      'visitor_endpoint':orbit_prefix(visitor,1)[0],
                      'visitor_target_numerator_offset':B,
                      'visitor_below_start_at_floor':
                          (3*2**visit_clock-2*3**c)*FLOOR > 2*B,
                      'descent_clock':descent,'descent_endpoint':end,'descent_offset':B_end,
                      'strictly_expanding_nonempty_prefixes_before_descent':
                          all(3**orbit_prefix(n,j)[1]>2**j for j in range(1,descent)),
                      'descent_at_floor':(2**descent-3**c_end)*FLOOR>B_end})
    print(json.dumps({'cases':cases},indent=2))


if __name__=='__main__':
    main()
