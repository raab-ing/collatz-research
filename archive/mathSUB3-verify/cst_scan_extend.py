"""Reproducible extended scan + assembly + exponent analysis pipeline.

Steps:
  1. generate scan input for upper records up to max_length
  2. run the memory-family scanner binary (-Og build; -O2 is broken, see note)
  3. compute the resonance assembly track
  4. local-exponent analysis of the increments

Artifacts: data/memory-family-input-ext.txt, data/cst-memory-family-scan-ext.csv,
data/cst-assembly-track-ext.json

NOTE: the apparent -O2 segfault was diagnosed 2026-12-12 as a mingw DLL
shadowing mismatch (NOT a code bug); static -O2 builds reproduce the validated
scan exactly (0/616 row mismatches). See AGENTS.md.
"""
import math, csv, cmath, json, subprocess, sys
import numpy as np

ALPHA = math.log2(3.0)
rho = 1 / ALPHA

def upper_records(max_weight, max_length):
    rows=[];best=None
    for weight in range(1, max_weight+1):
        length=math.ceil(weight*ALPHA)
        if length<=weight*ALPHA: length+=1
        eps=length-weight*ALPHA
        if best is None or eps<best:
            best=eps
            rows.append({"weight":weight,"length":length})
    return [r for r in rows if r["length"]<=max_length]

def write_input(path, records):
    max_len=max(r["length"] for r in records)+2
    max_weight=max(r["weight"] for r in records)+2
    min_weight=[math.floor(n/ALPHA)+1 for n in range(max_len+2)]
    with open(path,"w") as f:
        f.write(f"{max_len} {max_weight}\n")
        f.write(" ".join(map(str,min_weight))+"\n")
        f.write(f"{len(records)}\n")
        for row in records:
            f.write(f"{row['length']} {row['weight']}\n")
    return max_len, max_weight

def psi_exact(s):
    modulus=2**(s+1);inv27=pow(27,-1,modulus);total=0j
    for g2 in range(1,s):
        residue=((2**s+3*2**g2+9)*inv27)%modulus
        total+=cmath.exp(-2j*math.pi*residue/modulus)
    return total/(s-1)

def assembly(scan_csv, out_json):
    ratios=json.load(open('data/cst-harmonic-ratios-exact.json'))
    rows=list(csv.DictReader(open(scan_csv)))
    data={}
    for r in rows:
        try:
            L=int(r['length']);s=int(r['gap_sum'])
            data.setdefault(L,{})[s]=complex(float(r['char_real']),float(r['char_imag']))
        except (ValueError,KeyError): continue
    weights={}
    for s in range(3,16):
        R=rho**2*(1-rho)**(s-2)*ratios[str(s)]
        weights[s]=(s-1)*R*psi_exact(s)
    out=[]
    for L in sorted(data):
        if L<485:continue
        A=0j
        for s in range(3,16):
            if s in data[L] and s in weights: A+=weights[s]*data[L][s]
        out.append({'length':L,'re':A.real,'im':A.imag,'abs':abs(A)})
    json.dump(out,open(out_json,'w'),indent=1)
    return out

def exponent_analysis(out):
    incs=[]
    for i in range(len(out)-1):
        dr=out[i+1]['re']-out[i]['re'];di=out[i+1]['im']-out[i]['im']
        incs.append((out[i]['length'],out[i+1]['length'],math.hypot(dr,di)))
    vals=[x[2] for x in incs]
    exps=[]
    for i in range(len(vals)-1):
        ka=(incs[i][0]+incs[i][1])/2;kb=(incs[i+1][0]+incs[i+1][1])/2
        exps.append((incs[i+1][0],math.log(vals[i]/vals[i+1])/math.log(kb/ka)))
    return incs, exps

def main():
    max_weight=int(sys.argv[1]) if len(sys.argv)>1 else 33000
    max_length=int(sys.argv[2]) if len(sys.argv)>2 else 52000
    recs=upper_records(max_weight,max_length)
    print('record rows:',len(recs),'max length:',max(r["length"] for r in recs))
    ml,mw=write_input('data/memory-family-input-ext.txt',recs)
    subprocess.run(['g++','-Og','-o','cst_memory_family_scan_ext.exe','cst_memory_family_scan.cpp'],check=True)
    subprocess.run(['./cst_memory_family_scan_ext.exe','data/memory-family-input-ext.txt','data/cst-memory-family-scan-ext.csv'],check=True)
    out=assembly('data/cst-memory-family-scan-ext.csv','data/cst-assembly-track-ext.json')
    incs,exps=exponent_analysis(out)
    print('layers:',len(out))
    print('exponent floor:',round(min(q for _,q in exps),4))
    print('final exponents:',[round(q,3) for _,q in exps[-6:]])
    mono=sum(1 for i in range(len(exps)-1,0,-1) if exps[i][1]>=exps[i-1][1]-1e-9)
    print('trailing monotone run length:',mono)

if __name__=='__main__':
    main()
