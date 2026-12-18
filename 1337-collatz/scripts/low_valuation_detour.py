#!/usr/bin/env python3
"""Replay affine closures, boundary shadows, and a sharp detour witness."""
from fractions import Fraction
import json

TRACE = 'EE' + 'EEoEoEddoEoEdEdodddododod'


def odd_move(A, B):
    if (2*A+B)%3 == 2:
        return A, Fraction(A+2*B-1,3), 'o'
    if (A+B)%3 == 2:
        return Fraction(A,2), Fraction(Fraction(A,2)+2*B-1,3), 'd'
    return None


def closures():
    layers = {}
    seeds = {(4,0)}
    for e in range(2,9):
        layer = set(seeds)
        stack = sorted(layer)
        while stack:
            A,B = stack.pop()
            t = odd_move(A,B)
            if t is None:
                continue
            c,d,_ = t
            if c<1 or d<0 or c.denominator!=1 or d.denominator!=1:
                raise ArithmeticError((e,A,B,c,d))
            nxt = (int(c),int(d))
            if nxt not in layer:
                layer.add(nxt)
                stack.append(nxt)
        layers[e] = layer
        seeds = {(2*A,2*B) for A,B in layer}
    return layers


def boundary(layers):
    roots = [(0,1,0)] + [(e,A,B) for e,S in layers.items() for A,B in sorted(S)]
    nodes = maximum_q = 0
    minimum_slope = None
    for e,A,B in roots:
        stack = [(A+B,0,0)]
        while stack:
            z,f,q = stack.pop()
            nodes += 1
            maximum_q = max(maximum_q,q)
            slope = Fraction(A*2**(f+q),3**q)
            minimum_slope = slope if minimum_slope is None else min(minimum_slope,slope)
            if e+f<8:
                stack.append((2*z,f+1,q))
            if z%3==2:
                stack.append(((2*z-1)//3,f,q+1))
    return {'root_count':len(roots),'path_nodes':nodes,'max_odd_inverses':maximum_q,
            'minimum_slope':str(minimum_slope)}


def binary_residue(word):
    r=x=q=0
    for j,c in enumerate(word):
        e = int(c=='O')
        if x%2!=e:
            r += 2**j
            x += 3**q
        if e:
            x = 3*x+1
            q += 1
        x //= 2
    return r


def follow(n,word):
    values = [n]
    for c in word:
        if (n%2==1)!=(c=='O'):
            raise ArithmeticError((n,c))
        n = (3*n+1)//2 if c=='O' else n//2
        values.append(n)
    return values


def prefix_coefficients(word):
    q=0
    seq=[]
    for j,c in enumerate(word,1):
        q+=c=='O'
        seq.append(Fraction(3**q,2**j))
    return seq


def sharp_witness():
    A,B = 4,0
    core = []
    for c in TRACE[2:]:
        if c=='E':
            A,B=2*A,2*B
        else:
            A,B,mark=odd_move(A,B)
            if mark!=c:
                raise ArithmeticError((c,mark))
            core.append('O' if c=='o' else 'OE')
    core=''.join(reversed(core))
    guard='OOE'*18+'OE'*5
    word=guard+core+'E'
    M=2**len(word)
    r=binary_residue(word)
    Q=3**9
    n=r+M*((1-r)*pow(M,-1,Q)%Q)
    n+=M*Q*((2**71-n+M*Q-1)//(M*Q))
    x=follow(n,word)
    m=x[-2]
    for c in TRACE:
        if c=='E':
            m*=2
        else:
            if m%3!=2:
                raise ArithmeticError((m,c))
            m=(2*m-1)//3
    cmin=min(prefix_coefficients(core))
    return {'reverse_trace':TRACE,'detour_affine_slope':str(A),'detour_offset':str(B),
            'core_word':core,'core_minimum_coefficient':str(cmin),
            'guard_coefficient':str(Fraction(3**41,2**64)),
            'binary_modulus':M,'binary_residue':r,'ternary_modulus':Q,'ternary_residue':1,
            'representative':n,'visitor':m,'visitor_clock':len(TRACE),
            'detour_even_inverses':TRACE.count('E'),'target_clock':len(word)-1,
            'common_target':x[-2],'after_forced_halving':x[-1],
            'minimum_original_prefix_coefficient':str(min(prefix_coefficients(word))),
            'visitor_matches_affine_formula':m==A*x[len(guard)]+B,
            'all_original_prefixes_above_start':min(x[1:])>n,'visitor_below_start':m<n}


def main():
    layers=closures()
    d={'interior_layers':{e:{'count':len(S),'max_A':max(a for a,b in S),
                             'max_B':max(b for a,b in S)} for e,S in layers.items()},
       'boundary':boundary(layers),'sharp_witness':sharp_witness()}
    print(json.dumps(d,indent=2))


if __name__=='__main__':
    main()
