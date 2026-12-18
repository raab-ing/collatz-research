#!/usr/bin/env python3
"""Replay a seven-extra-odd obstruction after a rise and eight shrinking blocks."""
import json


def main():
    k, blocks, excess = 12, 8, 7
    u_mod = 2**(2*blocks+2)
    binary = 2**k*u_mod
    ternary = 3**excess
    rx = 2**k*(3*pow(3**k,-1,u_mod) % u_mod)-1
    modulus = binary*ternary
    n = rx + binary*((1-rx)*pow(binary,-1,ternary) % ternary)
    n += modulus*((2**71-n+modulus-1)//modulus)
    stop = k+1+2*blocks
    rows = []
    x,p = n,0
    bits = []
    for a in range(stop+1):
        if a > k:
            horizon = a+ternary.bit_length()-1
            stack = [(x,0,0)]
            nodes = 0
            smallest = None
            while stack:
                m,b,q = stack.pop()
                nodes += 1
                if m < n and (smallest is None or b < smallest):
                    smallest = b
                if b < horizon:
                    stack.append((2*m,b+1,q))
                    if m%3==2 and q<p+excess:
                        stack.append(((2*m-1)//3,b+1,q+1))
            rows.append({'target_clock':a,'target':x,'target_odds':p,
                         'incoming_clock_cap':horizon,'inverse_nodes':nodes,
                         'first_smaller_visitor_clock':smallest})
        if a < stop:
            e=x&1
            bits.append(str(e))
            p+=e
            x=(3*x+1)//2 if e else x//2
    print(json.dumps({'start':n,'binary_modulus':binary,'binary_residue':rx,
                      'ternary_modulus':ternary,'ternary_residue':1,
                      'target_input_word':''.join(bits),'rows':rows}, indent=2))


if __name__ == '__main__':
    main()
