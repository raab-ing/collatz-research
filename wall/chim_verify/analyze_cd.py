import sys, math, re
# parse delta_scan output: sections "== a=k ==" then lines "L best log2"
fn = sys.argv[1] if len(sys.argv)>1 else "d40_1e10.txt"
data={}
cur=None
for line in open(fn):
    line=line.strip()
    m=re.match(r'== a=(\d+) ==',line)
    if m: cur=int(m.group(1)); data[cur]={}; continue
    m=re.match(r'^(\d+) (\d+) ([\d.]+)$',line)
    if m and cur is not None:
        L,best,lg=int(m.group(1)),int(m.group(2)),float(m.group(3))
        data[cur][L]=(best,lg)
# for each a: deepest L, c = log2(best)/sqrt(L); D = 0.369*a... use exact 1-rho=0.36907
gam=1-math.log(2)/math.log(3)  # 1-rho = 0.36907
rows=[]
for a in sorted(data):
    if not data[a]: continue
    L=max(data[a]); best,lg=data[a][L]
    c=lg/math.sqrt(L)
    rows.append((a,gam*a,L,best,c))
print(f"{'a':>3} {'D=%.3fa'%gam if False else 'D':>6} {'Lmax':>5} {'log2m':>8} {'c=log2m/sqrtL':>14}")
for a,D,L,best,c in rows:
    print(f"{a:>3} {D:>6.2f} {L:>5} {math.log2(best):>8.2f} {c:>14.4f}")
