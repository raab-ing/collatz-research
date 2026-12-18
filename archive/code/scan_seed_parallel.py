import sys,time
from multiprocessing import Pool
from cst import sigma,power3

# Segment arguments are (n, first_odd, last_odd_inclusive, target, length, bitlengths).
def scan_segment(args):
    n,lo,hi,target,k,bl=args
    hits=0;first=None
    for seed in range(lo,hi+1,2):
        v=seed;weight=0;possible=True
        for t in range(k):
            bit=v&1
            weight+=bit
            pl=t+1
            if weight>target or weight+(k-pl)<target or (pl<k and bl[weight] <= pl):
                possible=False;break
            v=(v//2) if bit==0 else ((3*v+1)//2)
        if possible and weight==target and bl[weight] <= k:
            hits+=1
            if first is None:first=(seed,int(v))
    return lo,hits,first

def scan_layer_parallel(n,limit,processes=48):
    target=n+1;k=sigma(n);p3=[power3(i) for i in range(target+2)]
    bl=[x.bit_length() for x in p3]
    # contiguous odd blocks, four per process for load balancing
    odd_count=(limit+1)//2
    blocks=max(1,processes*4)
    per=(odd_count+blocks-1)//blocks
    jobs=[]
    for b in range(blocks):
        idx0=b*per
        idx1=min(odd_count,(b+1)*per)-1
        if idx0>idx1:break
        lo=2*idx0+1;hi=2*idx1+1
        jobs.append((n,lo,hi,target,k,bl))
    start=time.time()
    with Pool(processes) as pool:
        rows=pool.map(scan_segment,jobs,chunksize=1)
    rows.sort()
    hits=sum(r[1] for r in rows)
    first=next((r[2] for r in rows if r[2] is not None),None)
    return n,limit,hits,first,time.time()-start

if __name__=='__main__':
    limit=int(sys.argv[1]);layers=[int(x) for x in sys.argv[2:]]
    for n in layers:
        print(scan_layer_parallel(n,limit),flush=True)
