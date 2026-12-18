#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int fl(int t){return (int)floor(log(2.0)/log(3.0)*t+1e-9);}
// STRESS TEST the size-separation at feasible scale:
// For x<2^B surviving N steps, check T^B(x) vs min DefS_{N-B}.
// We can't compute DefS min directly, but we CAN check:
//   (a) T^B(x) < 2^{N-B} always (mod trivial) for N>2B+theta*hmax
//   (b) the RANGE of T^B(x) values vs 2^{N-B}
//   (c) whether T^B(x) could plausibly be a defective survivor (it's <2^{B+theta*hmax})
// Key: verify T^B(x) bound holds for ALL survivors and measure actual max.
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):26;
    int N=argc>2?atoi(argv[2]):300;
    double gamma=log(2.0)/log(3.0), theta=log2(3.0);
    u64 lim=1ULL<<B;
    // for each x<2^B with tau>=B (prefix survivor), compute T^B(x), H_B
    // track max T^B(x) and max H_B; check T^B(x)<2^{N-B}
    double maxlogT=-1e9; u64 argx=0; int maxH=0; long long npre=0;
    for(u64 x=1;x<lim;x+=2){
        u64 v=x;int o=0,H=0,alive=1;
        for(int t=1;t<=B;t++){
            int bit=v&1;o+=bit;int E=o-fl(t);H=E;
            if(E<1){alive=0;break;} v=Tstep(v);
        }
        if(!alive)continue;
        npre++;
        double lt=log2((double)v); // v=T^B(x) (fits u64 for B=26,N-B large)
        if(lt>maxlogT){maxlogT=lt;argx=x;}
        if(H>maxH)maxH=H;
    }
    printf("B=%d N=%d prefix-survivors=%lld maxH=%d\n",B,N,npre,maxH);
    printf("max log2 T^B(x)=%.2f  bound B+theta*hmax=%.2f\n",maxlogT,B+theta*maxH);
    printf("2^{N-B}=2^%d ; need T^B(x)<2^{N-B}: %s\n",N-B,(int)(B+theta*maxH)<(N-B)?"YES":"NO");
    printf("separation needs min DefS_{%d} > 2^%.2f ; min DefS~2^{c*sqrt}~2^%.1f\n",
           N-B,B+theta*maxH,1.44*sqrt((double)(N-B)));
    return 0;
}
