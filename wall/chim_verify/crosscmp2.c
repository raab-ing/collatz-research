// CONTROL: same crossing comparison, but model first bit FORCED odd (up),
// matching real odd seeds. if the ~1.0 bit advantage vanishes, it was the
// trivial first-step artifact. also: force first TWO bits for good measure.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double rs[300],m1[300],m2[300];
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x0=base+2*((i*2654435761ULL+(unsigned long long)(xr(tid)&0xffff))%(1ULL<<28))+1;
        unsigned long long v=x0;
        int t=0,crossed=0;
        while(t<290){
            v=(v&1)?(3*v+1)/2:v/2;
            t++;
            if(v<x0){crossed=t;break;}
            if(v==1)break;
        }
        // model with first bit forced up
        double L0=29.5,L;
        int tm,c1,c2;
        L=L0+UP; tm=1; c1=0; // first step up
        while(tm<290){int b=(xr(tid)&1);L+=b?UP:-1.0;tm++;if(L<L0){c1=tm;break;}}
        L=L0+UP+UP; tm=2; c2=0; // first two up
        while(tm<290){int b=(xr(tid)&1);L+=b?UP:-1.0;tm++;if(L<L0){c2=tm;break;}}
        double lr[300]={0},l1[300]={0},l2[300]={0};
        for(int T=50;T<290;T+=40){
            if(crossed==0||crossed>T)lr[T]=1;
            if(c1==0||c1>T)l1[T]=1;
            if(c2==0||c2>T)l2[T]=1;
        }
        #pragma omp critical
        for(int T=50;T<290;T+=40){rs[T]+=lr[T];m1[T]+=l1[T];m2[T]+=l2[T];}
    }
    printf("  T      real      m(1up)    m(2up)    log2(m1/real)  log2(m2/real)\n");
    for(int T=50;T<290;T+=40){
        double pr=rs[T]/N,p1=m1[T]/N,p2=m2[T]/N;
        printf(" %3d   %.6f   %.6f   %.6f    %+.3f        %+.3f\n",
            T,pr,p1,p2,pr>0&&p1>0?log2(p1/pr):0,pr>0&&p2>0?log2(p2/pr):0);
    }
    return 0;
}
