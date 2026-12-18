# Generate bp4_clean_<q>_<rho>.txt files from a Q(rho) triples file.
# For each split prime q (3 roots of f mod q) and each root rho_q,
# emit b_p mod q = c0 + c1*rho_q + c2*rho_q^2 (mod q) for every p.
# Usage: python gen_clean_modq.py <triples_file> <out_prefix> [max_terms]
import sys
from fractions import Fraction as Fr
from find_minpoly_qrho import triple_to_fq, f_eval_mod

def load_triples(path):
    bs = []
    for line in open(path):
        parts = line.split()
        if len(parts) < 4:
            continue
        trip = []
        for t in parts[1:4]:
            if '/' in t:
                n, d = t.split('/')
                trip.append(Fr(int(n), int(d)))
            else:
                trip.append(Fr(int(t), 1))
        bs.append(tuple(trip))
    return bs

def isprime(n):
    if n < 2: return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0: return False
    return True

def roots_mod(q):
    return [x for x in range(q) if f_eval_mod(x, q) == 0]

def main(path, prefix, max_terms=10**9):
    bs = load_triples(path)[:max_terms]
    # same 4 primes used before (~1e6, f splits completely)
    primes = [1000039, 1000081, 1000249, 1000393]
    for q in primes:
        rts = roots_mod(q)
        assert len(rts) == 3, (q, len(rts))
        for rhoq in rts:
            out = f'{prefix}_{q}_{rhoq}.txt'
            with open(out, 'w') as f:
                for p, t in enumerate(bs):
                    f.write(f'{p} {triple_to_fq(t, rhoq, q)}\n')
            print('wrote', out, len(bs), 'terms')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'bp4_clean',
         int(sys.argv[3]) if len(sys.argv) > 3 else 10**9)
