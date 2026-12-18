import math, numpy as np
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E
for k,d in [(149,94),(233,147),(317,200),(401,253),(485,306),(5755,3631),(7863,4961)]:
    s=3;L=k-1-s;m=d-2
    E=E_list(k,d,L,m);f={0:1.0};ls=0.0
    for v in range(1,m):
        gv=E[v]-E[v-1]
        maxs=max(f);arr=np.zeros(maxs+gv+2)
        for ss,c in f.items():arr[ss]=c
        suff=np.zeros(len(arr)+1)
        for i in range(len(arr)-1,-1,-1):suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]>0:nf[sp]=suff[lo]
        f=nf;mx=max(f.values())
        if mx>1e200:f={ss:c/mx for ss,c in f.items()};ls+=math.log(mx)
    ms=max(f); tot=sum(f.values())
    tail=sum(c for ss,c in f.items() if ss>50)/tot
    tail30=sum(c for ss,c in f.items() if ss>30)/tot
    print(f'k={k:5d} m={m:5d}: logC={ls+math.log(tot):8.1f} sigma_max={ms:4d} P(sig>30)={tail30:.2e} P(sig>50)={tail:.2e}')
