import sys,time
from multiprocessing import Pool
from cst import sigma,power3

def scan_layer(args):
    n,limit=args
    k=sigma(n);target=n+1;p3=[power3(i) for i in range(target+2)]
    hits=0;first=None;start=time.time()
    for seed in range(1,limit+1,2):
        v=seed;weight=0;possible=True
        for t in range(k):
            bit=v&1
            weight+=bit
            pl=t+1
            if weight>target or weight+(k-pl)<target:
                possible=False;break
            if pl<k and p3[weight] < (1<<pl):
                possible=False;break
            v = (v//2) if (v&1)==0 else ((3*v+1)//2)
        if possible and weight==target and p3[weight] < (1<<k):
            hits+=1
            if first is None:first=(seed,int(v))
    return n,limit,hits,first,time.time()-start

if __name__=='__main__':
    limit=int(sys.argv[1]);layers=[int(x) for x in sys.argv[2:]]
    with Pool(min(len(layers),5)) as pool:
        for row in pool.map(scan_layer,[(n,limit) for n in layers]):
            print(row,flush=True)
