import json,sys,time
from multiprocessing import Pool
from cst_small_seed_verify import scan_small_seeds_pruned


def verify_layer(n):
    hits,bound=scan_small_seeds_pruned(n)
    bad=[w for w in hits if not w.descends]
    return {
        'n':n,
        'bound':float(bound),
        'hits':len(hits),
        'hit_pairs':[(w.seed,w.endpoint) for w in hits],
        'bad':[(w.seed,w.endpoint) for w in bad],
    }


def verify_range(start,stop,processes=32):
    t0=time.time()
    with Pool(processes) as pool:
        rows=pool.map(verify_layer,range(start,stop+1),chunksize=4)
    return {'start':start,'stop':stop,'elapsed_seconds':time.time()-t0,'layers':rows}


if __name__=='__main__':
    start=int(sys.argv[1]);stop=int(sys.argv[2]);out=sys.argv[3]
    data=verify_range(start,stop)
    data['bad_total']=sum(len(row['bad']) for row in data['layers'])
    data['hit_total']=sum(row['hits'] for row in data['layers'])
    data['max_bound']=max(row['bound'] for row in data['layers'])
    data['max_bound_layer']=max(data['layers'],key=lambda row:row['bound'])['n']
    open(out,'w').write(json.dumps(data,indent=1))
    print({k:data[k] for k in ['start','stop','elapsed_seconds','bad_total','hit_total','max_bound','max_bound_layer']})
