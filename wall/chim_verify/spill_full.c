#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
static double gamma; static int fl[8192];
#define EHI 200
// count, for each B-survivor RB, whether the unique spill-0 extension survives H for s steps
// spill bit u = b_u XOR v_u; spill==0 => b_u = v_u = T^{B+u}(R_{B+u}) mod 2 with R determined
// recursively. But since spill bits are 0, R_{B+u} mod 2^{B+u+1} = RB + 2^B*0 = RB -> v_u =
// T^{B+u}(RB) mod 2 -- wait NO: R_{B+u} = RB + 2^B * W_u where W_u = spill bits 0..u-1 = 0,
// BUT W_u mod 2^{u+1} includes bit u which is being set... For spill==0 all bits 0 => W_u=0
// => R_{B+u} ≡ RB (mod 2^{B+u+1})?? R_{B+u} mod 2^{B+u+1} = RB + 2^B*(W_u mod 2^{u+1});
// W_u has bits 0..u-1 all zero and bit u not yet included => W_u mod 2^{u+1}=0 => R=RB.
// So v_u = T^{B+u}(RB) mod 2 EXACTLY, and b_u = v_u. The extension is the natural orbit
// continuation of RB. Then H evolution uses those b_u. Survival = does x=RB's orbit satisfy
// PSC through position m? That's just tau_PSC(RB)>=m -- circular but let's verify count.
int main(int argc,char**argv){
    int B=atoi(argv[1]), m=atoi(argv[2]);
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int s=m-B;
    // direct: count x<2^B odd with tau_PSC(x)>=m  == SB(m,B)
    u64 lim=1ULL<<B; long long cnt=0;
    for(u64 x=1;x<lim;x+=2){
        u64 v=x;int o=0,alive=1;
        for(int i=0;i<m;i++){int bit=v&1;o+=bit; if(o<fl[i+1]+1){alive=0;break;} v=Tstep(v);}
        if(alive)cnt++;
    }
    printf("SB(%d,%d) direct = %lld\n",m,B,cnt);
    // spill-DP count: for each B-survivor RB, check if natural continuation survives s steps
    // natural continuation bits b_u = T^{B+u}(RB) mod 2 = parities of orbit of RB -- i.e. just
    // continue simulating x=RB for m steps and check PSC -- same thing. Instead verify the
    // spill-0 uniqueness claim via the DP at Bp=s for SMALL s: enumerate all 2^s extensions,
    // compute spill, confirm at most one gives 0.
    if(s<=16){
        int vmod=1<<s, uniq=0, tot0=0;
        for(u64 RB=1;RB<(1ULL<<B);RB+=2){
            // check RB is B-survivor
            u64 v=RB;int o=0,al=1;
            for(int i=0;i<B;i++){o+=v&1; if(o<fl[i+1]+1){al=0;break;} v=Tstep(v);}
            if(!al)continue;
            // enumerate extensions, compute spill mod 2^s and check H survival to m
            int found=0;
            for(u64 e=0;e<(1ULL<<s);e++){
                // simulate: H at B from RB; extension bits e; spill accumulate; check PSC to m
                // need v_u for spill: v_u = T^{B+u}(R_{B+u}) mod 2, R_{B+u}=RB+2^B*W_u
                // W_u = spill so far mod 2^u -- compute iteratively
                u64 vv=RB;int oo=0; // recompute o_B
                for(int i=0;i<B;i++){oo+=vv&1;vv=Tstep(vv);}
                int H=oo-fl[B]; if(H<1)continue;
                u64 W=0; int ok=1;
                for(int u=0;u<s;u++){
                    int q=B+u; int b=(e>>u)&1; int de=fl[q+1]-fl[q];
                    // v_u: R_{B+u} mod 2^{B+u+1} = RB + 2^B*(W mod 2^{u+1}); W has bits 0..u-1
                    int sh=u+1; u64 Wpart=W&((1ULL<<sh)-1);
                    u64 Rq=(RB+(Wpart<<B))&((1ULL<<(q+1))-1);
                    int vp=vpar(Rq,q);
                    int spillbit=(b+vp)&1;
                    W |= (u64)spillbit<<u;
                    int H2=H+b-de; if(H2<1){ok=0;break;} H=H2;
                }
                if(ok && W==0){found++;}
            }
            if(found>1){printf("RB=%llu: %d spill-0 extensions (UNIQ VIOLATION)\n",(unsigned long long)RB,found);}
            if(found==1)uniq++;
            tot0+=found;
        }
        printf("spill-0 extensions total=%lld, RBs with exactly 1=%d\n",tot0,uniq);
    }
    return 0;
}
