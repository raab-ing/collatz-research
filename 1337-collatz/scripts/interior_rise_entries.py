#!/usr/bin/env python3
"""Replay two explicit interior-rise visitors, not an orbit census."""
import json

def path(start, clock):
    x, q, lo_t, lo_q = start, 0, 0, 0
    vals, word = [x], []
    for t in range(1, clock+1):
        odd = x % 2
        q += odd
        word.append("O" if odd else "E")
        x = (3*x+1)//2 if odd else x//2
        vals.append(x)
        if t == 1 or (3**q << lo_t) < (3**lo_q << t):
            lo_t, lo_q = t, q
    return vals, "".join(word), q, [lo_t,lo_q]

rows=[]
for n,a,m,b in [(149094111,4,130744319,26),
                (9083530735,7,7080509439,32),
                (7567010247686673919,16,5172452090500349951,63)]:
    x,w,q1,p1 = path(n,a)
    v,z,q2,p2 = path(m,b)
    rows.append(dict(original=n, original_clock=a, original_word=w, original_odds=q1,
                     visitor=m, incoming_clock=b, incoming_word=z, incoming_odds=q2,
                     original_endpoint=x[-1], incoming_endpoint=v[-1],
                     earlier_original_sites_on_visitor=sorted(set(x[:-1]) & set(v)),
                     minimum_incoming_positive_prefix=p2))
print(json.dumps(dict(replays=rows, shadow_size_at_extra_odds_123_below_2_power_71=
                      (3**123 < 2**195)), indent=2))
