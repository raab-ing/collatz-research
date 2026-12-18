#!/usr/bin/env python3
"""Count late-height residue exclusions using finite mergers of bounded odd excess."""
import hashlib
import json
from collections import defaultdict
from pathlib import Path

BINARY = 2**12
EXCESS = 7
TARGET_CLOCK = 12
SOURCE_CLOCK = TARGET_CLOCK + (3**EXCESS).bit_length() - 1
TERNARY = 3**EXCESS
HEIGHT = 2**71
ROOT = Path(__file__).resolve().parents[1]


def prefix(n, steps):
    """Return odd count, affine numerator offset, endpoint, and input bits."""
    q = offset = 0
    bits = []
    for j in range(steps):
        e = n & 1
        bits.append(str(e))
        if e:
            q += 1
            offset = 3*offset + 2**j
            n = 3*n+1
        n //= 2
    return q, offset, n, ''.join(bits)


def representative(rx, rz):
    mod = BINARY*TERNARY
    n = rx + BINARY*((rz-rx)*pow(BINARY,-1,TERNARY) % TERNARY)
    return n + mod*((HEIGHT-n+mod-1)//mod)


def direct_audit(n):
    """Independently follow legal inverse steps from actual target values."""
    rows = []
    for a in range(TARGET_CLOCK+1):
        p, _, y, _ = prefix(n,a)
        stack = [(y,0,0)]
        examined = 0
        smallest_clock = None
        while stack:
            m,b,q = stack.pop()
            examined += 1
            if m < n and (smallest_clock is None or b < smallest_clock):
                smallest_clock = b
            if b < SOURCE_CLOCK:
                stack.append((2*m,b+1,q))
                if m % 3 == 2 and q < p+EXCESS:
                    stack.append(((2*m-1)//3,b+1,q+1))
        rows.append({'target_clock':a,'nodes_examined':examined,
                     'smallest_visitor_clock':smallest_clock})
    return rows


def main():
    baseline = json.loads((ROOT / 'results/merger-depth-12.json').read_text())
    old = baseline['binary_residues_without_these_prefix_mergers']
    signatures = {r: [(a, *prefix(r, a)[:2]) for a in range(TARGET_CLOCK+1)] for r in old}
    targets = defaultdict(set)
    for sigs in signatures.values():
        for a, p, v in sigs:
            targets[a, p].add(v)
    p3 = [3**k for k in range(SOURCE_CLOCK+1)]
    witnesses = defaultdict(dict)

    # Keep only odd counts that can reach an eligible terminal shape.
    eligible = {}
    need = [set() for _ in range(SOURCE_CLOCK+1)]
    for b in range(SOURCE_CLOCK+1):
        for q in range(b+1):
            rows = []
            for a,p in targets:
                d = q-p
                if d > EXCESS:
                    continue
                cmp = p3[q]*2**a - p3[p]*2**b
                if cmp >= 0:
                    rows.append((a,p,d,cmp))
            if rows:
                eligible[b,q] = rows
                need[b].add(q)
    for b in range(SOURCE_CLOCK,0,-1):
        for q in need[b]:
            if q < b:
                need[b-1].add(q)
            if q > 0:
                need[b-1].add(q-1)

    # Last even bit leaves B unchanged; last odd bit maps B to 3B+2**b.
    words = [[0]]
    for b in range(SOURCE_CLOCK+1):
        two_b = 2**b
        for q, offsets in enumerate(words):
            if (b,q) not in eligible:
                continue
            cache = {}
            for a, p, d, cmp in eligible[b,q]:
                small = p3[min(p,q)]
                if small not in cache:
                    inv = pow(two_b, -1, p3[q])
                    buckets = defaultdict(dict)
                    for B in offsets:
                        J = B*inv % p3[q]
                        group = buckets[J % small]
                        if B > group.get(J, -1):
                            group[J] = B
                    cache[small] = buckets
                inv_a = pow(2**a, -1, small)
                for v in targets[a,p]:
                    bucket = cache[small].get(v*inv_a % small, {})
                    table = witnesses[a,p,v]
                    for J, B in bucket.items():
                        if cmp == 0 and B <= v:
                            continue
                        residue = ((2**a*J-v)//p3[p]) % p3[d] if d > 0 else 0
                        table.setdefault((p3[max(0,d)],residue), (b,q,B))
        if b < SOURCE_CLOCK:
            nxt = [[] for _ in range(b+2)]
            for q, offsets in enumerate(words):
                if q in need[b+1]:
                    nxt[q].extend(offsets)
                if q+1 in need[b+1]:
                    nxt[q+1].extend(3*B+two_b for B in offsets)
            words = nxt

    totals = [0]*(TARGET_CLOCK+1)
    whole = [0]*(TARGET_CLOCK+1)
    examples = {}
    counts = {}
    digest = hashlib.sha256()
    residual_sample = None
    for rx in old:
        flags = bytearray(TERNARY)
        for a, p, v in signatures[rx]:
            for (mod,rz), (b,q,B) in witnesses[a,p,v].items():
                if a not in examples and a > 0:
                    first = next((s for s in range(rz,TERNARY,mod) if not flags[s]), None)
                    if first is not None:
                        n = representative(rx,first)
                        y = prefix(n,a)[2]
                        m = (2**b*y-B)//p3[q]
                        qq, BB, yy, word = prefix(m,b)
                        examples[a] = {'binary_residue':rx,'ternary_residue':first,
                                       'visitor_ternary_class':[rz,mod],
                                       'target_start':n,'smaller_start':m,'target_clock':a,
                                       'visitor_clock':b,'visitor_input_bits':word,
                                       'visitor_odds':qq,'visitor_offset':BB,
                                       'target_endpoint':y,'visitor_endpoint':yy}
                flags[rz::mod] = b'\1'*((TERNARY-1-rz)//mod+1)
            left = TERNARY-sum(flags)
            totals[a] += left
            whole[a] += left == 0
        counts[rx] = TERNARY-sum(flags)
        digest.update(flags)
        if rx == 4095:
            rz = next(s for s in range(TERNARY) if s%3 and not flags[s])
            n = representative(rx,rz)
            residual_sample = {'binary_residue':rx,'ternary_residue':rz,'target_start':n,
                               'direct_inverse':direct_audit(n)}
    data = {
        'binary_modulus':BINARY,'ternary_modulus':TERNARY,
        'target_clock_cap':TARGET_CLOCK,'maximum_incoming_odd_excess':EXCESS,
        'derived_incoming_clock_cap':SOURCE_CLOCK,
        'height_floor':HEIGHT,'binary_classes_input':len(old),
        'surviving_classes_by_target_clock_cap':totals,
        'fully_excluded_binary_classes_by_target_clock_cap':whole,
        'survivor_count_by_binary_residue':counts,
        'exclusion_bitmap_sha256_in_input_order':digest.hexdigest(),
        'representative_checks_by_first_target_clock':examples,
        'direct_inverse_on_selected_residual':residual_sample,
    }
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
