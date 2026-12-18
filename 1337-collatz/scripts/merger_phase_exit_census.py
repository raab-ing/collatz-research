#!/usr/bin/env python3
"""Count affine synchronized meetings at an exact negative-five exit."""
import json


def census(H, N=None, phase=1):
    p3 = [3**i for i in range(2*H+10)]
    g0,d0 = [(3,53),(1,8),(0,11)][phase]
    cur = {(g0,d0,0):1}
    absorbed = rejected = 0
    rows = []
    if N is not None:
        # Outgoing clock at the exit: 2+3N, before phase+1 forced steps.
        alpha, beta = 3**(2+2*N+int(phase!=1)),2**(3+3*N+phase)
        if alpha < beta:
            raise ValueError("forced exit steps already permit descent")
        need = [2**j*beta for j in range(H+1)]
    for h in range(1,H+1):
        absorbed *= 2
        rejected *= 2
        nxt = {}
        for (g,d,p),mass in cur.items():
            for y in (0,1):
                x = y ^ (d & 1)
                gap = g+x-y
                i, j = max(0,-gap),max(0,gap)
                c = (p3[i+x-max(0,-g)]*d+p3[i]*x-p3[j]*y)//2
                q = p+x if N is not None else 0
                if N is not None and alpha*p3[q] < need[h]:
                    rejected += mass
                elif (gap,c)==(0,0):
                    absorbed += mass
                else:
                    key = (gap,c,q)
                    nxt[key]=nxt.get(key,0)+mass
        cur=nxt
        if absorbed+rejected+sum(cur.values()) != 2**h:
            raise ArithmeticError(("mass loss",h,N))
        if h in (4,8,12,16,20,24):
            rows.append(dict(h=h,covered=absorbed,cut_off=rejected,states=len(cur)))
    return rows


def literal(H, phase):
    # For each parameter cylinder use two distinct lifts to identify affine equality.
    count=0
    for j0 in range(2**H):
        jlist = [j0+2**H,j0+2**(H+1)]
        xs=[9*2**phase*(2*j+1)-10 for j in jlist]
        ys=[2**phase*(2*j+1)-5 for j in jlist]
        for t in range(H+phase+1):
            xs=[(3*x+1)//2 if x%2 else x//2 for x in xs]
            ys=[(3*y+1)//2 if y%2 else y//2 for y in ys]
            if t >= phase and xs==ys:
                count+=1
                break
    return count


if __name__ == "__main__":
    H=24
    phases=[]
    for phase in range(3):
        depth=H if phase==1 else 20
        uniform=census(depth,phase=phase)
        if uniform[1]["covered"]!=literal(8,phase):
            raise ArithmeticError(("literal parity lift disagrees",phase))
        phases.append(dict(phase=phase,fresh_depth=depth,unrestricted_within_depth=uniform,
                           safe=[dict(N=n,rows=census(depth,n,phase)) for n in (29,70,148)]))
    print(json.dumps(dict(phases=phases),
                     separators=(",",":")))
