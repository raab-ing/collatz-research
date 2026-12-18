// NULL CONTROL: same regression table on iid-bit orbits with same death rule.
// any positive correlation here is pure survival-selection artifact.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 130
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double nxt[3][11], nn[3][11];
    long long N=4000000;
    double UP=log2(1.5);
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        double L=29.5;
        unsigned char bits[MAXT]; int len=0;
        while(L>0 && len<MAXT){
            int b=(xr(tid)&1);
            bits[len++]=b;
            L += b?UP:-1.0;
        }
        double ln[3][11]={{0}}, lnn[3][11]={{0}};
        for(int band=0;band<3;band++){
            int a=band==0?1:band==1?21:51;
            for(int start=a;start+19<a+40 && start+19<len;start++){
                int c=0; for(int j=0;j<10;j++)c+=bits[start-1+j];
                int c2=0; for(int j=10;j<20;j++)c2+=bits[start-1+j];
                ln[band][c]+=c2; lnn[band][c]++;
            }
        }
        #pragma omp critical
        for(int band=0;band<3;band++)for(int c=0;c<=10;c++){nxt[band][c]+=ln[band][c];nn[band][c]+=lnn[band][c];}
    }
    printf("IID-NULL: window odd-count -> mean next-10 odd count (selection artifact baseline)\n");
    printf(" c   shallow   mid     deep\n");
    for(int c=0;c<=10;c++){
        printf("%3d  ",c);
        for(int band=0;band<3;band++){
            if(nn[band][c]>100)printf(" %.3f   ",nxt[band][c]/nn[band][c]);
            else printf("  ---   ");
        }
        printf("\n");
    }
    return 0;
}
