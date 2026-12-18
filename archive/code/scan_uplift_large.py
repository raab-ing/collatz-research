import json
from cst_uplift_first_parallel import scan_parallel

if __name__=='__main__':
 scales=[(168,106,10000000),(187,118,10000000),(206,130,10000000),(252,159,10000000)]
 out=[]
 for L,W,lim in scales:
  r=scan_parallel(L,W,lim,32)
  out.append(r)
  print(r,flush=True)
 open('data/cst-uplift-first-realizer-scan-large.json','w').write(json.dumps(out,indent=2))
