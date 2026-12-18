"""Compute the full resonance assembly across strict layers from scan data.

Assembly per layer: A(k) = sum_{s=3}^{smax} (s-1) R(s) Psi(s) Phi_{k,s}
R(s) = rho^2 (1-rho)^{s-2} * ratio(s), ratio from Monte Carlo harmonic table.
"""
import numpy as np, math, csv, cmath, json
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def psi_exact(s):
    modulus=2**(s+1)
    inv27=pow(27,-1,modulus)
    total=0j
    for g2 in range(1,s):
        numerator=2**s+3*2**g2+9
        residue=(numerator*inv27)%modulus
        total+=cmath.exp(-2j*math.pi*residue/modulus)
    return total/(s-1)

def main():
    ratios=json.load(open('data/cst-harmonic-ratios-exact.json'))
    rows=list(csv.DictReader(open('data/test-moment2.csv')))
    # organize: length -> {s: (re,im)}
    data={}
    for r in rows:
        L=int(r['length']);s=int(r['gap_sum'])
        data.setdefault(L,{})[s]=complex(float(r['char_real']),float(r['char_imag']))
    # weights
    weights={}
    for s in range(3,16):
        R=rho**2*(1-rho)**(s-2)*ratios[str(s)]
        w=(s-1)*R*psi_exact(s)
        weights[s]=w
        print(f's={s}: R={R:.5f} |psi|={abs(psi_exact(s)):.5f} |weight|={abs(w):.5f} arg/pi={cmath.phase(w)/math.pi:.4f}')
    print()
    print('assembly across layers:')
    print(f"{'k':>6} {'|A|':>8} {'re':>9} {'im':>9} {'arg/pi':>7}")
    out=[]
    for L in sorted(data):
        if L<485:continue
        A=0j
        for s in range(3,16):
            if s in data[L] and s in weights:
                A+=weights[s]*data[L][s]
        out.append({'length':L,'re':A.real,'im':A.imag,'abs':abs(A),'argpi':cmath.phase(A)/math.pi})
        print(f"{L:>6} {abs(A):>8.5f} {A.real:>9.5f} {A.imag:>9.5f} {cmath.phase(A)/math.pi:>7.4f}")
    json.dump(out,open('data/cst-assembly-track.json','w'),indent=1)
    print('saved data/cst-assembly-track.json')

if __name__=='__main__':
    main()
