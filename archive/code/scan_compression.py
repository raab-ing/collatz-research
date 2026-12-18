"""Parallel scan of CRT compression versus correction criticality."""
import multiprocessing as mp
import math
from cst_placement import affine_orbit_values,first_term_gaps,first_floor_product_ceiling,reciprocal_product,non_descent_threshold

def step(x):return x//2 if x%2==0 else (3*x+1)//2

def crossing(x,limit=300):
 v=x;bits=[];d=0
 for k in range(1,limit+1):
  b=v&1;bits.append(b);d+=b;v=step(v)
  if 3**d<2**k:return x,tuple(bits),d,k,v
 return None

def worker(args):
 lo,hi,depth=args
 out=[]
 for x in range(lo,hi,2):
  z=crossing(x)
  if not z:continue
  x,bits,d,k,end=z
  vals=affine_orbit_values(x,k)
  Q=reciprocal_product(bits,vals)
  ratio=float(Q/non_descent_threshold(k,d))
  gs=first_term_gaps(bits,vals,depth,x)
  lifts=[(g.actual_increment-g.crt_distance)//g.stride for g in gs]
  ceiling=first_floor_product_ceiling(bits,depth,x)
  loss=math.log(float(ceiling/Q))
  ceilratio=float(ceiling/non_descent_threshold(k,d))
  out.append((ratio,loss,ceilratio,sum(lifts),sum(z==0 for z in lifts),len(lifts),x,k,d,x-end))
 return out

def scan(bound=200001,depth=8,procs=28):
 chunks=[]
 width=(bound//2+procs-1)//procs
 start=3
 while start<bound:
  chunks.append((start,min(start+2*width,bound),depth));start+=2*width
 with mp.Pool(min(procs,len(chunks))) as pool:
  rows=[z for part in pool.map(worker,chunks) for z in part]
 rows.sort(reverse=True)
 return rows

if __name__=='__main__':
 rows=scan()
 print('scanned',len(rows),'coefficient-crossing odd seeds')
 print('top: ratio loss ceilratio totallift zerolift runs x k d margin')
 for r in rows[:30]:print(*r)
 print('compression stats among top 1% critical')
 top=rows[:max(1,len(rows)//100)]
 print('loss min/max/mean',min(r[1] for r in top),max(r[1] for r in top),sum(r[1] for r in top)/len(top),'allscan mean loss',sum(r[1] for r in rows)/len(rows))
