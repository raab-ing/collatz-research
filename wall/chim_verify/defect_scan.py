import math, random, sys
def parity_word(n,L):
    w=[]; v=n
    for _ in range(L):
        w.append(v&1); v=v//2 if v%2==0 else (3*v+1)//2
    return w
def leadrun(w):
    a=0
    for b in w:
        if b==1:a+=1
        else:break
    return a
def decomp(n,E):
    cur=n; rem=E; levels=[]
    while True:
        cw=parity_word(cur, min(rem,2000))
        a=leadrun(cw)
        if a<2 or a>=rem-2: return cur,rem,levels
        m=(cur+1)>>a
        cur=(pow(3,a)*m-1)//2
        rem=rem-a-1
        levels.append(a)
        if rem<10 or len(levels)>20: return cur,rem,levels
def meander_E(n, cap=2000):
    v=n; s=0
    for i in range(1,cap):
        b=v&1; s+=b
        v=v//2 if b==0 else (3*v+1)//2
        if s*math.log(3)>=i*math.log(2): return i
    return cap
random.seed(12345)
N=400000
stats=[]; cnt=0
for _ in range(N):
    n=random.randrange(2,10**9)
    E=meander_E(n)
    if E<30: continue
    skel,rem,levels=decomp(n,E)
    if not levels: continue
    A=sum(levels); k=len(levels)
    Q=0; Aj=0
    for j,aj in enumerate(levels):
        Q+=(2**aj-3**aj)*2**(j+Aj)*3**(A-(Aj+aj)); Aj+=aj
    mod=3**A
    c_pred=(-Q*pow(pow(2,k+A),-1,mod))%mod
    defect=math.log2(mod/max(c_pred,1))
    stats.append((defect,A,k,E,n))
    cnt+=1
print('sampled decompositions with k>=1:',cnt)
if stats:
    ds=[s[0] for s in stats]
    ds.sort()
    print('defect: min=%.2f p50=%.2f p90=%.2f p99=%.2f max=%.2f'%(ds[0],ds[len(ds)//2],ds[int(len(ds)*0.9)],ds[int(len(ds)*0.99)],ds[-1]))
    # defect vs A
    hiA=[s for s in stats if s[1]>=10]
    if hiA:
        hd=sorted(s[0] for s in hiA)
        print('A>=10 subset (%d): defect p50=%.2f max=%.2f'%(len(hiA),hd[len(hd)//2],hd[-1]))
    # top defects
    stats.sort(reverse=True)
    for s in stats[:8]:
        print('  defect=%.2f A=%d k=%d E=%d n=%d'%s)
